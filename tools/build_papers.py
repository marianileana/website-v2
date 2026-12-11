#!/usr/bin/env python3
"""Build one page per publication (p/<key>/index.html) and abstracts.json.

Each page carries Highwire Press citation_* meta tags (read by Google Scholar),
schema.org ScholarlyArticle data, the BibTeX entry and, when the licence allows
republication (Creative Commons, per Crossref/Zenodo), the abstract.

Run after tools/build_bib.py (which writes tools/papers.json):
    python3 tools/build_papers.py
"""
import html, json, pathlib, re, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / 'tools' / '.crossref-cache'
SITE = 'https://marianileana.ro'
ME = ('Ileana', 'Marian')

LICENSES = {
    'by/4.0': ('CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'),
    'by-nc-nd/4.0': ('CC BY-NC-ND 4.0', 'https://creativecommons.org/licenses/by-nc-nd/4.0/'),
    'cc-by-4.0': ('CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'),
}


def clean_abstract(raw):
    raw = re.sub(r'<jats:title>.*?</jats:title>', '', raw, flags=re.S)
    raw = re.sub(r'</(?:jats:)?p>|<br\s*/?>', '\n\n', raw)
    txt = html.unescape(re.sub(r'<[^>]+>', '', raw))
    paras = [re.sub(r'\s+', ' ', p).strip() for p in txt.split('\n\n')]
    paras = [p for p in paras if p and p.lower() not in ('abstract', 'abstract:')]
    if paras and paras[0].lower().startswith('abstract'):
        paras[0] = re.sub(r'^abstract[:.\s]*', '', paras[0], flags=re.I)
    return paras


def abstract_for(paper):
    """(paragraphs, licence name, licence url, source) or None when not republishable."""
    doi = paper['fields'].get('doi', '').lower()
    if not doi:
        return None
    if doi.startswith('10.5281/zenodo.'):
        f = CACHE / f'zenodo_{doi.split(".")[-1]}.json'
        if not f.exists():
            return None
        m = json.loads(f.read_text())['metadata']
        lic = LICENSES.get(m.get('license', {}).get('id', ''))
        if lic and m.get('description'):
            return clean_abstract(m['description']), lic[0], lic[1], 'Zenodo'
        return None
    f = CACHE / (doi.replace('/', '_') + '.json')
    if not f.exists():
        f = next((g for g in CACHE.glob('*.json') if g.stem.lower() == doi.replace('/', '_')), None)
        if not f:
            return None
    m = json.loads(f.read_text())['message']
    if not m.get('abstract'):
        return None
    for l in m.get('license', []):
        mm = re.search(r'creativecommons\.org/licenses/([a-z-]+/\d\.\d)', l['URL'])
        if mm and mm.group(1) in LICENSES:
            name, url = LICENSES[mm.group(1)]
            return clean_abstract(m['abstract']), name, url, m.get('publisher', 'publisher')
    return None


UI = {
    'en': dict(pubs='publications', abstract='abstract', authors='the authors', source='source', cite='cite --bib',
               copied='copied ✓', back='← back to the publication list', home='/', nd='n.d.',
               brief='in brief', simple='simple', classic='classic', scite='Copy the citation (BibTeX)',
               saria='switch between the simple and the classic layout',
               types={'journal': 'journal', 'conference': 'conference', 'chapter': 'chapter', 'book': 'book',
                      'preprint': 'preprint'}),
    'ro': dict(pubs='publicații', abstract='rezumat', authors='autorii', source='sursa', cite='citează --bib',
               copied='copiat ✓', back='← înapoi la lista de publicații', home='/ro/', nd='f.a.',
               brief='pe scurt', simple='simplu', classic='clasic', scite='Copiază citarea (BibTeX)',
               saria='comută între aspectul simplu și cel clasic',
               types={'journal': 'articol în revistă', 'conference': 'conferință', 'chapter': 'capitol',
                      'book': 'carte', 'preprint': 'preprint'}),
}


PLAIN = json.loads((ROOT / 'tools' / 'plain_summaries.json').read_text(encoding='utf-8'))


def esc(s):
    return html.escape(s, quote=True)


def og_image(p, path):
    """1200x630 social preview in the site's terminal style."""
    from PIL import Image, ImageDraw, ImageFont
    M = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
    B = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
    font = lambda size, bold=False: ImageFont.truetype(B if bold else M, size)
    G, FG, DIM, FAINT, AM = '#4ade80', '#e8e6df', '#a8a299', '#4a4640', '#fbbf24'
    W, H, X = 1200, 630, 70
    im = Image.new('RGB', (W, H), '#0a0a09')
    d = ImageDraw.Draw(im)
    f = p['fields']
    d.text((X, 50), '$ cat publications.bib | grep ' + p['key'][:28], font=font(22), fill=DIM)
    d.line((X, 96, W - X, 96), fill=FAINT, width=1)
    meta = f'[{f.get("year", "n.d.")}]  {p["type"]}' + ('  ★ best paper' if p.get('best_paper') else '')
    d.text((X, 124), meta, font=font(24), fill=AM)

    def wrap(text, fnt, width, max_lines):
        words, lines, cur = text.split(), [], ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=fnt) <= width: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
        if len(lines) > max_lines:
            lines = lines[:max_lines]; lines[-1] = lines[-1].rstrip(' ,.:;') + '…'
        return lines
    size = 50
    while True:
        tf = font(size, True)
        lines = wrap(f['title'], tf, W - 2 * X, 4)
        if size <= 34 or (len(lines) <= 3 and not lines[-1].endswith('…')): break
        size -= 4
    y = 176
    for ln in lines:
        d.text((X, y), ln, font=tf, fill=FG); y += int(size * 1.28)
    authors = ', '.join(f'{fa} {"".join(x[0] for x in g.split())}' for fa, g in p['authors'])
    y += 14
    d.text((X, y), wrap(authors, font(24), W - 2 * X, 1)[0], font=font(24), fill=G)
    venue = f.get('journal') or f.get('booktitle') or f.get('howpublished') or f.get('publisher', '')
    d.text((X, y + 40), wrap(venue, font(21), W - 2 * X, 1)[0], font=font(21), fill=DIM)
    d.line((X, H - 92, W - X, H - 92), fill=FAINT, width=1)
    d.text((X, H - 68), 'Marian Ileana', font=font(24, True), fill=FG)
    site = 'marianileana.ro'
    d.text((W - X - d.textlength(site, font=font(24)), H - 68), site, font=font(24), fill=AM)
    im.quantize(colors=64, method=Image.Quantize.MEDIANCUT).save(path, optimize=True)


def page(p, abstract, lang='en'):
    u = UI[lang]
    f, key = p['fields'], p['key']
    url_en, url_ro = f'{SITE}/p/{key}/', f'{SITE}/ro/p/{key}/'
    url = url_ro if lang == 'ro' else url_en
    title = f['title']
    authors_txt = ', '.join(f'{g} {fa}' for fa, g in p['authors'])
    venue = f.get('journal') or f.get('booktitle') or f.get('howpublished') or f.get('publisher', '')
    year = f.get('year', '')
    plain = PLAIN.get(key, {}).get(lang)
    if abstract:
        desc = ' '.join(abstract[0])
    elif plain:
        desc = plain
    else:
        desc = f'{title}. {authors_txt}. {venue}{", " + year if year else ""}.'
    if len(desc) > 158:  # keep meta descriptions short enough for search snippets
        desc = desc[:155].rsplit(' ', 1)[0].rstrip(',;:.') + '…'
    pages = f.get('pages', '')
    first, _, last = pages.partition('--')

    meta = [('citation_title', title)]
    meta += [('citation_author', f'{fa}, {g}') for fa, g in p['authors']]
    if year: meta.append(('citation_publication_date', year))
    if p['bibtype'] == 'article' and f.get('journal'): meta.append(('citation_journal_title', f['journal']))
    elif p['bibtype'] in ('inproceedings',) and f.get('booktitle'): meta.append(('citation_conference_title', f['booktitle']))
    elif p['bibtype'] == 'incollection' and f.get('booktitle'): meta.append(('citation_inbook_title', f['booktitle']))
    for k, mk in [('volume', 'citation_volume'), ('number', 'citation_issue'), ('publisher', 'citation_publisher'),
                  ('isbn', 'citation_isbn'), ('issn', 'citation_issn'), ('doi', 'citation_doi')]:
        if f.get(k): meta.append((mk, f[k]))
    if first: meta.append(('citation_firstpage', first))
    if last: meta.append(('citation_lastpage', last))
    meta.append(('citation_abstract_html_url', url))
    meta.append(('citation_language', 'ro' if f.get('language') == 'romanian' else 'en'))
    # citation_* only on the English (canonical) page, so Google Scholar sees each paper once
    meta_html = '\n'.join(f'<meta name="{k}" content="{esc(v)}" />' for k, v in meta) if lang == 'en' else ''

    ld = {'@context': 'https://schema.org', '@type': 'Book' if p['bibtype'] == 'book' else 'ScholarlyArticle',
          'name': title, 'headline': title[:110], 'url': url,
          'author': [{'@type': 'Person', 'name': f'{g} {fa}', **({'url': SITE + '/'} if (fa, g) == ME else {})}
                     for fa, g in p['authors']]}
    if year: ld['datePublished'] = year
    if f.get('doi'): ld['sameAs'] = f'https://doi.org/{f["doi"]}'
    if venue: ld['isPartOf'] = venue
    if abstract: ld['abstract'] = ' '.join(abstract[0])

    authors_html = ', '.join(f'<strong>{esc(g)} {esc(fa)}</strong>' if (fa, g) == ME else f'{esc(g)} {esc(fa)}'
                             for fa, g in p['authors'])
    links = list(p['links'])
    if f.get('doi') and not any('doi.org' in u for u, _ in links):
        links.append((f'https://doi.org/{f["doi"]}', 'open --doi'))
    links_html = ''.join(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a>' for u, t in links)
    brief = PLAIN.get(key, {}).get(lang)
    brief_html = f'<section class="pp-brief"><h2>{u["brief"]}</h2><p>{esc(brief)}</p></section>' if brief else ''
    abs_html = ''
    if abstract:
        paras, lic, lic_url, src = abstract
        abs_html = (f'<section class="pp-abs"><h2>{u["abstract"]}</h2>' + ''.join(f'<p>{esc(x)}</p>' for x in paras) +
                    f'<p class="pp-lic">© {u["authors"]} · <a href="{lic_url}" target="_blank" rel="noopener license">{lic}</a>'
                    f' · {u["source"]}: {esc(src)}</p></section>')

    return f'''<!DOCTYPE html>
<!-- Generated by tools/build_papers.py - do not edit by hand. -->
<html lang="{lang}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(title)} | Marian ILEANA</title>
<meta name="description" content="{esc(desc)}" />
<link rel="canonical" href="{url}" />
<link rel="alternate" hreflang="en" href="{url_en}" />
<link rel="alternate" hreflang="ro" href="{url_ro}" />
<link rel="alternate" hreflang="x-default" href="{url_en}" />
<meta name="theme-color" content="#0a0a09" media="(prefers-color-scheme: dark)" />
<meta name="theme-color" content="#f5f2ea" media="(prefers-color-scheme: light)" />
<meta property="og:type" content="article" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{url_en}og.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{url_en}og.png" />
{meta_html}
<link rel="icon" type="image/png" sizes="32x32" href="/favicon/favicon-32x32.png" />
<link rel="preload" href="/fonts/jetbrains-mono-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="/styles.css" />
<script>try{{if(/[?&](simplu|simple)\\b/.test(location.search)||localStorage.getItem('view')==='simple')document.documentElement.classList.add('simple');}}catch(e){{}}</script>
<script>try{{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="paper-page">
<main class="container pp">
  <p class="pp-crumb"><a href="{u['home']}">marianileana.ro</a> <span>/</span> <a href="{u['home']}#publications">{u['pubs']}</a> <span>/</span> {esc(key)}
    <span class="pp-lang">{'<a href="/p/' + key + '/" hreflang="en" lang="en">EN</a> / <b>RO</b>' if lang == 'ro' else '<b>EN</b> / <a href="/ro/p/' + key + '/" hreflang="ro" lang="ro">RO</a>'}</span>
    <button type="button" class="view-toggle" id="viewToggle" aria-pressed="false" aria-label="{u['saria']}" title="{u['saria']}"><span class="v-simple">{u['simple']}</span><span class="v-classic">{u['classic']}</span></button></p>
  <p class="pp-meta"><span class="pp-year">[{esc(year or u['nd'])}]</span> <span class="pp-type">{esc(u['types'].get(p["type"], p["type"]))}</span></p>
  <h1>{esc(title)}</h1>
  <p class="pp-authors">{authors_html}</p>
  <p class="pp-venue"><span class="pp-arrow">▸ </span>{p["venue_html"]}</p>
  <div class="pub-links pp-links">{links_html}<button type="button" class="cite-btn" id="copyBib">{u['cite']}</button></div>
  {brief_html}
  {abs_html}
  <section class="pp-bib"><h2>bibtex</h2><pre id="bib">{esc(p["bibtex"])}</pre></section>
  <p class="pp-back"><a href="{u['home']}#{esc(key)}">{u['back']}</a></p>
</main>
<script>
document.getElementById('copyBib').addEventListener('click', async e => {{
  const b = e.currentTarget, t = document.getElementById('bib').textContent;
  try {{ await navigator.clipboard.writeText(t); b.textContent = '{u['copied']}'; setTimeout(() => b.textContent = '{u['cite']}', 1800); }}
  catch (_) {{ const r = document.createRange(); r.selectNodeContents(document.getElementById('bib')); const s = getSelection(); s.removeAllRanges(); s.addRange(r); }}
}});
(function () {{
  const root = document.documentElement, yr = document.querySelector('.pp-year'), cb = document.getElementById('copyBib');
  const yTerm = yr.textContent, yPlain = yTerm.replace(/^\[|\]$/g, '');
  function apply(simple, persist) {{
    root.classList.toggle('simple', simple);
    document.getElementById('viewToggle').setAttribute('aria-pressed', simple ? 'true' : 'false');
    yr.textContent = simple ? yPlain : yTerm;
    cb.textContent = simple ? '{u['scite']}' : '{u['cite']}';
    if (persist) {{ try {{ localStorage.setItem('view', simple ? 'simple' : 'classic'); }} catch (e) {{}} }}
  }}
  apply(root.classList.contains('simple'), false);
  document.getElementById('viewToggle').addEventListener('click', () => apply(!root.classList.contains('simple'), true));
}})();
</script>
</body>
</html>
'''


def main():
    papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
    out, out_ro = ROOT / 'p', ROOT / 'ro' / 'p'
    for o in (out, out_ro):
        if o.exists():
            shutil.rmtree(o)
    abstracts = {}
    for p in papers:
        ab = abstract_for(p)
        if ab:
            abstracts[p['key']] = {'paragraphs': ab[0], 'license': ab[1], 'license_url': ab[2], 'source': ab[3]}
        d = out / p['key']
        d.mkdir(parents=True)
        (d / 'index.html').write_text(page(p, ab), encoding='utf-8')
        (out_ro / p['key']).mkdir(parents=True)
        (out_ro / p['key'] / 'index.html').write_text(page(p, ab, 'ro'), encoding='utf-8')
        og_image(p, d / 'og.png')
    (ROOT / 'abstracts.json').write_text(json.dumps(abstracts, ensure_ascii=False, indent=1), encoding='utf-8')

    # main list: titles link to the paper page; mark papers that have an abstract
    idx = ROOT / 'index.html'
    h = idx.read_text(encoding='utf-8')
    def fix(m):
        a = m.group(0)
        key = re.search(r'data-key="([^"]+)"', a).group(1)
        a = re.sub(r' data-abs="1"', '', a)
        if key in abstracts:
            a = a.replace(f'data-key="{key}"', f'data-key="{key}" data-abs="1"', 1)
        a = re.sub(r'<div class="pub-title"><a class="pub-title-link" href="[^"]*">(.*?)</a></div>', r'<div class="pub-title">\1</div>', a, flags=re.S)
        a = re.sub(r'<div class="pub-title">(.*?)</div>', lambda t: f'<div class="pub-title"><a class="pub-title-link" href="/p/{key}/">{t.group(1)}</a></div>', a, count=1, flags=re.S)
        return a
    h = re.sub(r'<article class="pub".*?</article>', fix, h, flags=re.S)
    idx.write_text(h, encoding='utf-8')
    print(f'{len(papers)} pages in p/, {len(abstracts)} abstracts: {", ".join(abstracts)}')


if __name__ == '__main__':
    main()
