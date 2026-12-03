#!/usr/bin/env python3
"""Add a publication to the site from its DOI, then rebuild everything.

    python3 tools/add_paper.py 10.1109/XXXX.2026.1234567 --idx IEEE
    python3 tools/add_paper.py 10.3390/app16010001 --idx "WoS Q2" --pdf https://www.mdpi.com/...
    python3 tools/add_paper.py <DOI> --dry-run        # only print the HTML that would be inserted

--idx   indexing badge: IEEE | ACM | Springer | "WoS Q1".."WoS Q4" | "Scopus Q1".."Scopus Q4" (optional)
--pdf   link to the full text (optional; the DOI link is always added)
--type  journal | conference | chapter | preprint (default: from Crossref)

Metadata comes from Crossref. Check the inserted entry in index.html afterwards (title case,
venue wording) and run tools/build_all.sh again if you edit it.
"""
import argparse, html, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import build_bib  # noqa: E402  (crossref(), canonical names, Romanian diacritics)

TYPES = {'journal-article': 'journal', 'proceedings-article': 'conference', 'book-chapter': 'chapter',
         'posted-content': 'preprint', 'book': 'book'}
BADGES = {
    'IEEE': ('idx-pub', 'Published by IEEE, indexed in IEEE Xplore'),
    'ACM': ('idx-pub', 'Published by ACM, indexed in the ACM Digital Library'),
    'Springer': ('idx-pub', 'Published by Springer (LNCS / LNNS / CCIS series)'),
}
for q in '1234':
    BADGES[f'WoS Q{q}'] = (f'idx-q{q}', f'Web of Science / JCR quartile {q}')
    BADGES[f'Scopus Q{q}'] = ('idx-scopus', f'Scopus quartile {q}')


def initials(given):
    return ''.join(p[0] for p in re.split(r'[\s.-]+', given) if p)


def article_html(doi, cr, typ, idx, pdf):
    esc = lambda s: html.escape(s, quote=False)
    title = build_bib.fix_case(cr['title'][0]).translate(build_bib.CEDILLA)
    year = str(cr['issued']['date-parts'][0][0])
    authors = []
    for a in cr.get('author', []):
        fam, giv = build_bib.canonical(build_bib.fix_case(a.get('family', '')), build_bib.fix_case(a.get('given', '')))
        name = esc(f'{fam} {initials(giv)}'.translate(build_bib.CEDILLA)).strip()
        authors.append(f'<span class="me">{name}</span>' if (fam, giv) == ('Ileana', 'Marian') else name)
    if not any('class="me"' in a for a in authors):
        sys.exit('add_paper: Marian Ileana is not among the Crossref authors of this DOI - check the DOI.')
    cont = build_bib.fix_case((cr.get('container-title') or [''])[0]).translate(build_bib.CEDILLA)
    pages = (cr.get('page') or '').replace('-', '–')
    if typ == 'journal':
        venue = cont + (f' {cr["volume"]}' if cr.get('volume') else '') + (f'({cr["issue"]})' if cr.get('issue') else '') + \
                (f' {pages}' if pages else '') + (f' · {cr["publisher"].split()[0]}' if cr.get('publisher') else '')
    elif typ == 'chapter':
        venue = f'In: {cont}' + (f', pp. {pages}' if pages else '')
    else:
        venue = cont + (f' · pp. {pages}' if pages else '')
    badge = ''
    if idx:
        if idx not in BADGES:
            sys.exit(f'add_paper: unknown --idx "{idx}". Use one of: {", ".join(BADGES)}')
        cls, tip = BADGES[idx]
        badge = f' <span class="pub-idx {cls}" title="{tip}">{idx}</span>'
    links = ''
    if pdf:
        links += f'            <a href="{html.escape(pdf)}" target="_blank" rel="noopener">open --pdf</a>\n'
    links += f'            <a href="https://doi.org/{doi}" target="_blank" rel="noopener">open --doi</a>\n'
    idx_attr = f' data-idx="{idx}"' if idx else ''
    return year, f'''      <article class="pub"{idx_attr} data-type="{typ}" data-year="{year}" data-cites="0">
        <div class="pub-year">[{year}]</div>
        <div>
          <div class="pub-title">{esc(title)}</div>
          <div class="pub-authors">{", ".join(authors)}</div>
          <div class="pub-venue">{esc(venue)}{badge}</div>
          <div class="pub-links">
{links}          </div>
        </div>
      </article>

'''


def insert(page, year, block):
    marker = f'      <!-- ═══ {year} ═══ -->\n\n'
    if marker in page:
        return page.replace(marker, marker + block, 1)
    later = [int(y) for y in re.findall(r'<!-- ═══ (\d+) ═══ -->', page) if int(y) < int(year)]
    if not later:
        sys.exit('add_paper: could not find where to insert the year group')
    anchor = f'      <!-- ═══ {max(later)} ═══ -->'
    return page.replace(anchor, marker + block + anchor, 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('doi')
    ap.add_argument('--idx', default='')
    ap.add_argument('--pdf', default='')
    ap.add_argument('--type', choices=['journal', 'conference', 'chapter', 'preprint'])
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--no-build', action='store_true', help='insert only, do not run build_all.sh')
    a = ap.parse_args()
    doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', a.doi.strip())
    page_path = ROOT / 'index.html'
    page = page_path.read_text(encoding='utf-8')
    if doi.lower() in page.lower():
        sys.exit(f'add_paper: {doi} is already on the site.')
    cr = build_bib.crossref(doi)
    typ = a.type or TYPES.get(cr.get('type'), 'conference')
    year, block = article_html(doi, cr, typ, a.idx, a.pdf)
    if a.dry_run:
        print(block)
        return
    page_path.write_text(insert(page, year, block), encoding='utf-8')
    print(f'add_paper: inserted {doi} ({typ}, {year}) into index.html')
    if not a.no_build:
        subprocess.run(['bash', str(ROOT / 'tools' / 'build_all.sh')], check=True)
        papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
        key = next(p['key'] for p in papers if p['fields'].get('doi', '').lower() == doi.lower())
        stats_path = ROOT / 'stats.json'
        stats = json.loads(stats_path.read_text(encoding='utf-8'))
        stats['cites'].setdefault(key, 0)
        stats_path.write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding='utf-8')
        print(f'add_paper: done - key {key}, page https://marianileana.ro/p/{key}/')


if __name__ == '__main__':
    main()
