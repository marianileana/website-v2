#!/usr/bin/env python3
"""Write every number shown on the site from one place.

Inputs:  stats.json        - Google Scholar figures (citations, h-index, i10, per year, per paper)
         tools/papers.json - written by build_bib.py (publication count, co-authors)
Updates: index.html, script.js (EN/RO strings), tools/build_ro.py (RO social description)

To refresh after a Scholar check: edit stats.json, then run tools/build_all.sh.
"""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
ME = ['Ileana', 'Marian']


def load():
    stats = json.loads((ROOT / 'stats.json').read_text(encoding='utf-8'))
    papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
    n_pubs = len([p for p in papers if p['type'] != 'book'])        # Scholar counts papers, not the monograph
    co = Counter(tuple(a) for p in papers for a in p['authors'] if a != ME)
    vt = sum(1 for p in papers if ['Petrov', 'Pavel'] in p['authors'] or ['Milev', 'Vassil'] in p['authors'])
    return stats, papers, n_pubs, co, vt


def sub(text, pattern, repl, label, count=0, flags=0):
    new, n = re.subn(pattern, repl, text, count=count, flags=flags)
    if n == 0:
        sys.exit(f'sync_stats: pattern for "{label}" not found - the page changed, update tools/sync_stats.py')
    return new


def main():
    s, papers, n, co, vt = load()
    c, h, i10 = s['citations'], s['h_index'], s['i10_index']
    n_co = len(co)

    # ---------- index.html ----------
    p = ROOT / 'index.html'
    t = p.read_text(encoding='utf-8')
    t = sub(t, r'with \d+ publications, \d+ citations and h-index \d+', f'with {n} publications, {c} citations and h-index {h}', 'og:description')
    t = sub(t, r'(anomaly detection, )\d+ publications, \d+ citations, h-index \d+', rf'\g<1>{n} publications, {c} citations, h-index {h}', 'twitter:description')
    t = sub(t, r'(data-i18n="hero.meta.pubs">PUBLICATIONS</span><span class="v"><span class="accent">)\d+', rf'\g<1>{n}', 'hero pubs')
    t = sub(t, r'(data-i18n="hero.meta.cites">CITATIONS</span><span class="v"><span class="accent">)\d+(</span> · h-index <span class="accent">)\d+(</span> · i10 <span class="accent">)\d+',
            rf'\g<1>{c}\g<2>{h}\g<3>{i10}', 'hero cites')
    t = sub(t, r'(data-i18n="pub.meta">)\d+ papers · h\d+ · \d+ cit\.', rf'\g<1>{n} papers · h{h} · {c} cit.', 'pub.meta')
    t = sub(t, r'(data-i18n="cy.src">)\(google scholar · \d+ total\)', rf'\g<1>(google scholar · {c} total)', 'cy.src')
    t = sub(t, r'(data-i18n="coll.meta">)\d+ co-authors · \d+ papers', rf'\g<1>{n_co} co-authors · {n} papers', 'coll.meta')
    t = sub(t, r'(\(Petrov &(?:amp;)? Milev\) spans )\d+ of \d+ papers', rf'\g<1>{vt} of {n} papers', 'coll.note')

    # citations-per-year chart
    years = sorted(s['by_year'])
    mx = max(s['by_year'].values()) or 1
    rows = ''
    for y in years:
        v = s['by_year'][y]
        note = ' <span class="cy-note" data-i18n="cy.todate">so far</span>' if y == years[-1] else ''
        rows += (f'        <li><span class="cy-y">{y}</span><span class="cy-bar"><span style="width:{max(0.8, v / mx * 100):.1f}%">'
                 f'</span></span><span class="cy-v">{v}{note}</span></li>\n')
    t = sub(t, r'(<ul class="cy-list">\n).*?(      </ul>)', lambda m: m.group(1) + rows + m.group(2), 'chart', flags=re.S)

    # per-paper citations
    def paper(m):
        a = m.group(0)
        key = re.search(r'data-key="([^"]+)"', a).group(1)
        cv = s['cites'].get(key, 0)
        a = re.sub(r'data-cites="\d+"', f'data-cites="{cv}"', a, count=1)
        yr = re.search(r'<div class="pub-year">\[(.*?)\]', a).group(1)
        span = f' <span class="pub-cites">▸{cv} <span data-i18n="cit">cit.</span></span>' if cv else ''
        return re.sub(r'<div class="pub-year">.*?</div>', f'<div class="pub-year">[{yr}]{span}</div>', a, count=1)
    t = re.sub(r'<article class="pub".*?</article>', paper, t, flags=re.S)

    # collaborator counts and bars
    def coll(m):
        a = m.group(0)
        name = re.search(r'<span class="coll-name">([^<]+)</span>', a).group(1).strip()
        match = [k for k in co if f'{k[1]} {k[0]}' == name]
        if not match:
            return a
        cnt = co[match[0]]
        a = re.sub(r'(<span class="cnum">)\d+', rf'\g<1>{cnt}', a)
        return re.sub(r'(coll-bar-fill[^>]*style="width:\s*)[\d.]+%', rf'\g<1>{cnt / max(co.values()) * 100:.0f}%', a)
    t = re.sub(r'<div class="coll-row.*?<span class="coll-count">.*?</span></span>', coll, t, flags=re.S)
    p.write_text(t, encoding='utf-8')

    # ---------- script.js (EN + RO strings) ----------
    p = ROOT / 'script.js'
    j = p.read_text(encoding='utf-8')
    j = sub(j, r"'pub.meta': '\d+ papers · h\d+ · \d+ cit\.'", f"'pub.meta': '{n} papers · h{h} · {c} cit.'", 'js pub.meta en')
    j = sub(j, r"'pub.meta': '\d+ lucrări · h\d+ · \d+ cit\.'", f"'pub.meta': '{n} lucrări · h{h} · {c} cit.'", 'js pub.meta ro')
    j = sub(j, r"'cy.src': '\(google scholar · \d+ total\)'", f"'cy.src': '(google scholar · {c} total)'", 'js cy en')
    j = sub(j, r"'cy.src': '\(google scholar · \d+ în total\)'", f"'cy.src': '(google scholar · {c} în total)'", 'js cy ro')
    j = sub(j, r"'coll.meta': '\d+ co-authors · \d+ papers'", f"'coll.meta': '{n_co} co-authors · {n} papers'", 'js coll en')
    j = sub(j, r"'coll.meta': '\d+ coautori · \d+ de lucrări'", f"'coll.meta': '{n_co} coautori · {n} de lucrări'", 'js coll ro')
    j = sub(j, r"(spans )\d+ of \d+ papers\.'", rf"\g<1>{vt} of {n} papers.'", 'js note en')
    j = sub(j, r"(cuprinde )\d+ din \d+ de lucrări\.'", rf"\g<1>{vt} din {n} de lucrări.'", 'js note ro')
    p.write_text(j, encoding='utf-8')

    # ---------- RO social description ----------
    p = ROOT / 'tools' / 'build_ro.py'
    b = p.read_text(encoding='utf-8')
    b = sub(b, r'\d+ de publicații, \d+ de citări, h-index \d+', f'{n} de publicații, {c} de citări, h-index {h}', 'ro og')
    p.write_text(b, encoding='utf-8')

    print(f'sync_stats: {n} publications, {c} citations, h-index {h}, i10 {i10}, {n_co} co-authors, '
          f'{vt} papers with Petrov/Milev, Scholar data of {s["updated"]}')


if __name__ == '__main__':
    main()
