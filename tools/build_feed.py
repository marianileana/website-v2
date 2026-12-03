#!/usr/bin/env python3
"""Build feed.xml: an Atom feed of the publications (newest first), linking to the paper pages.

    python3 tools/build_feed.py
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://marianileana.ro'


def main():
    papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
    stats = json.loads((ROOT / 'stats.json').read_text(encoding='utf-8'))
    absf = ROOT / 'abstracts.json'
    abstracts = json.loads(absf.read_text(encoding='utf-8')) if absf.exists() else {}
    esc = lambda s: html.escape(s, quote=True)
    papers = sorted(papers, key=lambda p: (p['fields'].get('year', '0'), p['key']), reverse=True)
    updated = stats['updated'] + 'T00:00:00Z'
    out = ['<?xml version="1.0" encoding="utf-8"?>',
           '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en">',
           '  <title>Marian Ileana · publications</title>',
           '  <subtitle>Distributed web systems, formal verification, ML-based anomaly detection</subtitle>',
           f'  <id>{SITE}/feed.xml</id>',
           f'  <link rel="self" type="application/atom+xml" href="{SITE}/feed.xml" />',
           f'  <link rel="alternate" type="text/html" href="{SITE}/#publications" />',
           f'  <updated>{updated}</updated>',
           '  <author><name>Marian Ileana</name><uri>https://marianileana.ro/</uri></author>',
           '  <icon>https://marianileana.ro/favicon/favicon-32x32.png</icon>']
    for p in papers:
        f = p['fields']
        year = f.get('year')
        date = f'{year}-01-01T00:00:00Z' if year else updated
        venue = f.get('journal') or f.get('booktitle') or f.get('howpublished') or f.get('publisher', '')
        authors = ', '.join(f'{g} {fa}' for fa, g in p['authors'])
        summary = f'{authors}. {venue}{", " + year if year else ""}.'
        if f.get('doi'):
            summary += f' DOI: {f["doi"]}'
        content = ''
        if p['key'] in abstracts:
            a = abstracts[p['key']]
            content = ('\n    <content type="html">' + esc(''.join(f'<p>{x}</p>' for x in a['paragraphs']) +
                       f'<p>© the authors · {a["license"]} · {a["source"]}</p>') + '</content>')
        out.append(f'''  <entry>
    <title>{esc(f["title"])}</title>
    <id>{SITE}/p/{p["key"]}/</id>
    <link rel="alternate" type="text/html" href="{SITE}/p/{p["key"]}/" />
    <published>{date}</published>
    <updated>{date}</updated>
    <category term="{esc(p["type"])}" />
    <summary>{esc(summary)}</summary>{content}
  </entry>''')
    out.append('</feed>')
    (ROOT / 'feed.xml').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(f'feed.xml: {len(papers)} entries')


if __name__ == '__main__':
    main()
