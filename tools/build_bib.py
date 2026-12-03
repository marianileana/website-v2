#!/usr/bin/env python3
"""Build publications.bib from index.html (+ Crossref metadata) and tag each
<article class="pub"> with a data-key that matches its BibTeX entry.

Usage:  python3 tools/build_bib.py          (needs network access to api.crossref.org)

Crossref metadata is used for every DOI except Zenodo ones; known errors in the
Crossref records are corrected in OVERRIDES. Entries without a DOI are built
from the data on the page plus MANUAL.
"""
import json, re, sys, unicodedata, urllib.request, urllib.error, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / 'index.html'
OUT = ROOT / 'publications.bib'

FULL = {  # "Surname I" as written on the page -> (family, given)
    'Ileana M': ('Ileana', 'Marian'), 'Petrov P': ('Petrov', 'Pavel'), 'Milev V': ('Milev', 'Vassil'),
    'Popescu DA': ('Popescu', 'Doru Anastasiu'), 'Bold N': ('Bold', 'Nicolae'),
    'Marian CV': ('Marian', 'Constantin Viorel'), 'Oproiu MI': ('Oproiu', 'Maria Ioana'),
    'Popgeorgiev A': ('Popgeorgiev', 'Angel'), 'Sârghi E': ('Sârghi', 'Elena'),
    'Sfăt R': ('Sfăt', 'Răzvan'), 'Cacovean D': ('Cacovean', 'Dan'), 'Miroiu M': ('Miroiu', 'Maria'),
}

# Corrections to Crossref records (keyed by lower-case DOI)
OVERRIDES = {
    '10.54664/onga8321': {'authors_from_page': True},            # Crossref lists wrong authors
    '10.17559/tv-20250218002392': {'authors_from_page': True, 'title_from_page': True,
                                   'pages': '1932--1940', 'journal': 'Tehnički vjesnik'},
    '10.59295/spd2024n.102': {'authors_from_page': True},       # Crossref has given/family swapped
    '10.59277/rrst-ee.2025.2.20': {'journal': 'Revue Roumaine des Sciences Techniques, Série Électrotechnique et Énergétique'},
    '10.24193/subbi.2026.05': {'title_from_page': True},        # Crossref title has "Iot"
    '10.24818/issn14531305/27.4.2023.06': {'number': '4'},
    '10.24818/issn14531305/24.2.2020.04': {'number': '2'},
    '10.47743/jss-2024-70-2-4': {'journal': 'Analele Științifice ale Universității „Alexandru Ioan Cuza” din Iași. '
                                            'Științe Juridice'},
}

# Entries without a usable DOI record, matched by a title fragment
MANUAL = {
    'arhitecturi web distribuite': dict(type='book', publisher='Editura PIM', address='Iași',
                                        isbn='978-630-385-023-8', language='romanian'),
    'observability and orchestration': dict(type='misc', howpublished='Zenodo preprint',
                                            doi='10.5281/zenodo.22097012'),
    'formal verification of circuit-breaker': dict(type='article', journal='Mathematical and Software Engineering',
                                                   volume='12', number='1-2', pages='13--21',
                                                   issn='2367-7449', doi='10.5281/zenodo.22016737',
                                                   url='https://varepsilon.com/index.php/mse/article/view/82'),
    'virtual reality-based e-learning': dict(type='article', journal='U.P.B. Scientific Bulletin, Series C',
                                             volume='87', number='2', issn='2286-3540',
                                             url='https://www.scientificbulletin.upb.ro/static/pdfs/rezae5_175341.pdf'),
    'protection of personal data': dict(type='article',
                                        journal='The Annals of "Dunărea de Jos" University of Galați. Legal Sciences',
                                        volume='7', number='1', pages='275--286'),
    'mobile game application': dict(type='inproceedings', booktitle='Proceedings of University of Ruse',
                                    volume='63', number='3.2',
                                    url='https://conf.uni-ruse.bg/bg/docs/cp24/3.2/3.2-1.pdf'),
    'dynamic load balancing': dict(type='inproceedings', booktitle='Proceedings of University of Ruse',
                                   volume='62', number='3.2', pages='9--14',
                                   url='https://conf.uni-ruse.bg/bg/docs/cp23/3.2/3.2-2.pdf'),
    'security and privacy of distributed web systems': dict(type='misc', howpublished='SSRN preprint 5510942',
                                                            url='https://ssrn.com/abstract=5510942'),
}

SMALL = {'a', 'an', 'and', 'as', 'at', 'by', 'for', 'in', 'of', 'on', 'or', 'the', 'to', 'via', 'with', 'into', 'through'}


def titlecase(s):
    def cap(w):
        m = re.search(r'[^\W\d_]', w)          # first letter, even after „ ( etc.
        return w[:m.start()] + w[m.start()].upper() + w[m.start() + 1:] if m else w
    words = s.lower().split(' ')
    return ' '.join(w if (i and w in SMALL) else cap(w) for i, w in enumerate(words))


CEDILLA = str.maketrans('şţŞŢ', 'șțȘȚ')   # Romanian: comma-below, never cedilla


def fix_case(s):
    return titlecase(s) if s.isupper() else s


def ascii_slug(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())


CACHE = pathlib.Path(__file__).resolve().parent / '.crossref-cache'


def crossref(doi):
    """Crossref record for a DOI, cached in tools/.crossref-cache (polite to the API)."""
    import time
    CACHE.mkdir(exist_ok=True)
    f = CACHE / (doi.replace('/', '_') + '.json')
    if f.exists():
        return json.loads(f.read_text())['message']
    req = urllib.request.Request('https://api.crossref.org/works/' + doi,
                                 headers={'User-Agent': 'marianileana.ro bib builder (mailto:contact@marianileana.ro)'})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            f.write_bytes(data)
            return json.loads(data)['message']
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))


def text(html):
    return re.sub(r'\s+', ' ', re.sub(r'<.*?>', '', html)).strip()


def page_authors(a):
    out = []
    for n in text(re.search(r'class="pub-authors">(.*?)</div>', a, re.S).group(1)).split(','):
        n = n.strip()
        if n in FULL:
            out.append(FULL[n])
        else:  # "Surname AB" -> family, initials
            fam, _, ini = n.rpartition(' ')
            out.append((fam, ' '.join(c + '.' for c in ini)))
    return out


def canonical(fam, giv):
    """Fix names Crossref splits wrongly (e.g. 'Viorel Marian, Constantin') using the known co-author list."""
    toks = sorted(ascii_slug(t) for t in (fam + ' ' + giv).split())
    for f, g in FULL.values():
        if sorted(ascii_slug(t) for t in (f + ' ' + g).split()) == toks:
            return (f, g)
    return (fam, giv)


def norm_authors(lst):
    return [canonical(fix_case(f), fix_case(g)) for f, g in lst]


def fmt_authors(lst):
    lst = norm_authors(lst)
    return ' and '.join(f'{fix_case(f)}, {fix_case(g)}' if g else fix_case(f) for f, g in lst)


def main():
    html = HTML.read_text(encoding='utf-8')
    entries, keys, papers = [], set(), []

    def build(m):
        a = m.group(0)
        title_page = text(re.sub(r'<span class="pub-tr">.*?</span>', '',
                                 re.search(r'class="pub-title">(.*?)</div>', a, re.S).group(1)))
        year = re.search(r'data-year="(\d+)"', a).group(1)
        dois = [d for d in re.findall(r'href="https?://(?:dx\.)?doi\.org/([^"]+)"', a) if 'zenodo' not in d]
        f = {}
        manual = next((v for k, v in MANUAL.items() if k in title_page.lower()), None)
        if dois and not manual:
            doi = dois[0].lower()
            cr = crossref(dois[0])
            ov = OVERRIDES.get(doi, {})
            etype = {'journal-article': 'article', 'proceedings-article': 'inproceedings',
                     'book-chapter': 'incollection'}.get(cr.get('type'), 'misc')
            f['title'] = title_page if ov.get('title_from_page') or not cr.get('title') else fix_case(cr['title'][0])
            auth = page_authors(a) if ov.get('authors_from_page') or not cr.get('author') else \
                [(x.get('family', ''), x.get('given', '')) for x in cr['author']]
            f['author'] = fmt_authors(auth)
            alist = norm_authors(auth)
            cont = (cr.get('container-title') or [''])[0]
            f['journal' if etype == 'article' else 'booktitle'] = ov.get('journal') or fix_case(cont)
            for src, dst in [('volume', 'volume'), ('issue', 'number')]:
                if cr.get(src):
                    f[dst] = cr[src].replace('/', '-') if dst == 'number' else cr[src]
            if ov.get('number'):
                f['number'] = ov['number']
            pages = ov.get('pages') or cr.get('page', '')
            if pages:
                f['pages'] = re.sub(r'\s*(?:--|[-–])\s*', '--', pages)
            if cr.get('publisher'):
                f['publisher'] = cr['publisher'].replace('&quot;', '"')
            if etype == 'incollection' and cr.get('ISBN'):
                f['isbn'] = cr['ISBN'][0]
            f['year'] = str(cr['issued']['date-parts'][0][0])  # publication year, as the publisher records it
            f['doi'] = doi
        elif manual:
            etype = manual['type']
            f['title'] = title_page
            f['author'] = fmt_authors(page_authors(a))
            alist = norm_authors(page_authors(a))
            for k, v in manual.items():
                if k != 'type':
                    f[k] = v
            if year != '0':
                f['year'] = year
        else:
            print('!! no data for', title_page, file=sys.stderr)
            return a
        first = re.split(r',| and ', f['author'])[0]
        word = next((w for w in re.findall(r'[A-Za-zăâîșțĂÂÎȘȚ\-]+', f['title']) if w.lower() not in SMALL), 'x')
        key = base = f'{ascii_slug(first)}{f.get("year", "nd")}{ascii_slug(word)}'
        i = 1
        while key in keys:
            i += 1
            key = f'{base}{i}'
        keys.add(key)
        f = {k: v.translate(CEDILLA) if isinstance(v, str) else v for k, v in f.items()}
        alist = [(fa.translate(CEDILLA), g.translate(CEDILLA)) for fa, g in alist]
        order = ['author', 'title', 'journal', 'booktitle', 'howpublished', 'volume', 'number', 'pages',
                 'year', 'publisher', 'address', 'isbn', 'issn', 'language', 'doi', 'url']
        body = ',\n'.join(f'  {k} = {{{{{f[k]}}}}}' if k == 'title' else f'  {k} = {{{f[k]}}}'
                          for k in order if f.get(k))
        entries.append(f'@{etype}{{{key},\n{body}\n}}')
        attr = lambda n: (re.search(rf' data-{n}="([^"]*)"', a.split('>', 1)[0]) or [None, ''])[1]
        papers.append({'key': key, 'bibtype': etype, 'type': re.search(r'data-type="(\w+)"', a).group(1),
                       'idx': attr('idx'), 'cites': int(attr('cites') or 0), 'year_site': attr('year'),
                       'best_paper': 'best paper' in a.lower(),
                       'fields': f, 'authors': alist, 'bibtex': entries[-1],
                       'venue_html': re.search(r'class="pub-venue">(.*?)</div>', a, re.S).group(1).strip(),
                       'links': re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>',
                                           (re.search(r'class="pub-links">(.*?)</div>', a, re.S) or [None, ''])[1]
                                           if re.search(r'class="pub-links">', a) else '')})
        a = re.sub(r'^<article class="pub"(?: id="[^"]*")?(?: data-key="[^"]*")?', '<article class="pub"', a)
        return a.replace('<article class="pub"', f'<article class="pub" id="{key}" data-key="{key}"', 1)

    html = re.sub(r'<article class="pub".*?</article>', build, html, flags=re.S)
    OUT.write_text('% Publications of Marian Ileana - https://marianileana.ro/\n'
                   '% Generated by tools/build_bib.py from Crossref metadata and the site data.\n\n'
                   + '\n\n'.join(entries) + '\n', encoding='utf-8')
    HTML.write_text(html, encoding='utf-8')
    (ROOT / 'tools' / 'papers.json').write_text(json.dumps(papers, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(entries)} entries -> {OUT.name}')


if __name__ == '__main__':
    main()
