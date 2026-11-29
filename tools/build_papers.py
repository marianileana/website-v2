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


def esc(s):
    return html.escape(s, quote=True)


def page(p, abstract):
    f, key = p['fields'], p['key']
    url = f'{SITE}/p/{key}/'
    title = f['title']
    authors_txt = ', '.join(f'{g} {fa}' for fa, g in p['authors'])
    venue = f.get('journal') or f.get('booktitle') or f.get('howpublished') or f.get('publisher', '')
    year = f.get('year', '')
    desc = (' '.join(abstract[0])[:150].rsplit(' ', 1)[0] + '…') if abstract else \
        f'{title}. {authors_txt}. {venue}{", " + year if year else ""}.'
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
    meta_html = '\n'.join(f'<meta name="{k}" content="{esc(v)}" />' for k, v in meta)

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
    abs_html = ''
    if abstract:
        paras, lic, lic_url, src = abstract
        abs_html = ('<section class="pp-abs"><h2>abstract</h2>' + ''.join(f'<p>{esc(x)}</p>' for x in paras) +
                    f'<p class="pp-lic">© the authors · <a href="{lic_url}" target="_blank" rel="noopener license">{lic}</a>'
                    f' · source: {esc(src)}</p></section>')

    return f'''<!DOCTYPE html>
<!-- Generated by tools/build_papers.py - do not edit by hand. -->
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(title)} | Marian ILEANA</title>
<meta name="description" content="{esc(desc)}" />
<link rel="canonical" href="{url}" />
<meta name="theme-color" content="#0a0a09" media="(prefers-color-scheme: dark)" />
<meta name="theme-color" content="#f5f2ea" media="(prefers-color-scheme: light)" />
<meta property="og:type" content="article" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE}/og-image.png" />
<meta name="twitter:card" content="summary_large_image" />
{meta_html}
<link rel="icon" type="image/png" sizes="32x32" href="/favicon/favicon-32x32.png" />
<link rel="preload" href="/fonts/jetbrains-mono-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="/styles.css" />
<script>try{{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="paper-page">
<main class="container pp">
  <p class="pp-crumb"><a href="/">marianileana.ro</a> <span>/</span> <a href="/#publications">publications</a> <span>/</span> {esc(key)}</p>
  <p class="pp-meta"><span class="pp-year">[{esc(year or "n.d.")}]</span> <span class="pp-type">{esc(p["type"])}</span></p>
  <h1>{esc(title)}</h1>
  <p class="pp-authors">{authors_html}</p>
  <p class="pp-venue">▸ {p["venue_html"]}</p>
  <div class="pub-links pp-links">{links_html}<button type="button" class="cite-btn" id="copyBib">cite --bib</button></div>
  {abs_html}
  <section class="pp-bib"><h2>bibtex</h2><pre id="bib">{esc(p["bibtex"])}</pre></section>
  <p class="pp-back"><a href="/#{esc(key)}">← back to the publication list</a></p>
</main>
<script>
document.getElementById('copyBib').addEventListener('click', async e => {{
  const b = e.currentTarget, t = document.getElementById('bib').textContent;
  try {{ await navigator.clipboard.writeText(t); b.textContent = 'copied ✓'; setTimeout(() => b.textContent = 'cite --bib', 1800); }}
  catch (_) {{ const r = document.createRange(); r.selectNodeContents(document.getElementById('bib')); const s = getSelection(); s.removeAllRanges(); s.addRange(r); }}
}});
</script>
</body>
</html>
'''


def main():
    papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
    out = ROOT / 'p'
    if out.exists():
        shutil.rmtree(out)
    abstracts = {}
    for p in papers:
        ab = abstract_for(p)
        if ab:
            abstracts[p['key']] = {'paragraphs': ab[0], 'license': ab[1], 'license_url': ab[2], 'source': ab[3]}
        d = out / p['key']
        d.mkdir(parents=True)
        (d / 'index.html').write_text(page(p, ab), encoding='utf-8')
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
