#!/usr/bin/env python3
"""Build the list of publications as PDF, in Romanian (lista-lucrari.pdf) and English
(publications.pdf), from tools/papers.json (written by build_bib.py).

    python3 tools/build_publist.py        (requires reportlab and the DejaVu fonts)
"""
import datetime, json, pathlib, re
from reportlab import rl_config
rl_config.invariant = 1   # reproducible PDFs: no timestamps, same bytes for the same content
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

ROOT = pathlib.Path(__file__).resolve().parent.parent
FD = '/usr/share/fonts/truetype/dejavu/'
for n, f in [('DV', 'DejaVuSans.ttf'), ('DV-B', 'DejaVuSans-Bold.ttf'), ('DV-I', 'DejaVuSans-Oblique.ttf'),
             ('DV-BI', 'DejaVuSans-BoldOblique.ttf')]:
    pdfmetrics.registerFont(TTFont(n, FD + f))
addMapping('DV', 0, 0, 'DV'); addMapping('DV', 1, 0, 'DV-B'); addMapping('DV', 0, 1, 'DV-I'); addMapping('DV', 1, 1, 'DV-BI')

RED, INK, GREY, RULE = HexColor('#7a1f2b'), HexColor('#111111'), HexColor('#666666'), HexColor('#cccccc')
ST = {
    'name': ParagraphStyle('name', fontName='DV-B', fontSize=17, leading=21, textColor=INK),
    'title': ParagraphStyle('title', fontName='DV-B', fontSize=11, leading=15, textColor=RED, spaceBefore=2),
    'sub': ParagraphStyle('sub', fontName='DV', fontSize=8.4, leading=11.5, textColor=GREY),
    'h': ParagraphStyle('h', fontName='DV-B', fontSize=9.5, leading=12, textColor=RED, spaceBefore=10, spaceAfter=3),
    'item': ParagraphStyle('item', fontName='DV', fontSize=8.4, leading=11.6, textColor=INK, leftIndent=18,
                           firstLineIndent=-18, spaceAfter=4.5),
    'note': ParagraphStyle('note', fontName='DV-I', fontSize=7.6, leading=10, textColor=GREY),
}

TXT = {
    'ro': dict(file='lista-lucrari.pdf', title='Lista lucrărilor științifice',
               role='Cercetător în informatică · doctorat susținut public la 14.09.2026, calificativ Excelent '
                    '(confirmarea titlului de către CNATDCU în curs)',
               aff='Școala Doctorală Interdisciplinară, Universitatea Națională de Știință și Tehnologie POLITEHNICA '
                   'București, Centrul Universitar Pitești',
               summary='{n} lucrări · {c} citări și h-index {h} în Google Scholar · ORCID 0009-0008-9624-2202',
               groups=[('book', 'Cărți'), ('journal', 'Articole în reviste'), ('chapter', 'Capitole în volume'),
                       ('conference', 'Lucrări publicate în volumele conferințelor'), ('preprint', 'Preprinturi')],
               cites='citări', best='premiul Best Paper', indexed='indexare', footer='Generat din datele de pe '
               'marianileana.ro. Citări conform Google Scholar la {d}; numărul lor se poate modifica.'),
    'en': dict(file='publications.pdf', title='List of publications',
               role='Computer Science researcher · PhD defended 14.09.2026, rated Excellent '
                    '(title confirmation by CNATDCU pending)',
               aff='Interdisciplinary Doctoral School, National University of Science and Technology POLITEHNICA '
                   'Bucharest, Pitești University Center',
               summary='{n} publications · {c} citations, h-index {h} on Google Scholar · ORCID 0009-0008-9624-2202',
               groups=[('book', 'Books'), ('journal', 'Journal articles'), ('chapter', 'Book chapters'),
                       ('conference', 'Conference papers'), ('preprint', 'Preprints')],
               cites='citations', best='Best Paper award', indexed='indexed', footer='Generated from the data on '
               'marianileana.ro. Citation counts from Google Scholar as of {d}; they may change.'),
}
IDX = {'IEEE': 'IEEE Xplore', 'ACM': 'ACM Digital Library', 'Springer': 'Springer'}
STATS = json.loads((ROOT / 'stats.json').read_text(encoding='utf-8'))
H_INDEX = STATS['h_index']


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def initials(given):
    return ''.join(p[0] + '.' for p in re.split(r'[\s-]+', given) if p)


def entry(n, p, t):
    f = p['fields']
    auth = ', '.join(('<b>%s</b>' if (fa, g) == ('Ileana', 'Marian') else '%s') % esc(f'{fa} {initials(g)}')
                     for fa, g in p['authors'])
    venue = f.get('journal') or f.get('booktitle') or f.get('howpublished') or ''
    bits = []
    if venue: bits.append(f'<i>{esc(venue)}</i>')
    vol = f.get('volume', '')
    if vol: bits.append(vol + (f'({f["number"]})' if f.get('number') else ''))
    if f.get('pages'): bits.append(('pp. ' if '--' in f['pages'] else 'art. ') + f['pages'].replace('--', '-'))
    if p['type'] == 'book':
        bits = [esc(f.get('publisher', '')) + (', ' + esc(f['address']) if f.get('address') else '')]
        if f.get('isbn'): bits.append('ISBN ' + f['isbn'])
    elif f.get('publisher') and p['type'] in ('conference', 'chapter'):
        bits.append(esc(f['publisher']))
    if f.get('year'): bits.append(f['year'])
    s = f'{n}. {auth}{"" if auth.endswith(".") or auth.endswith(".</b>") else "."} {esc(f["title"])}. ' + ', '.join(b for b in bits if b) + '.'
    extra = []
    if f.get('doi'):
        extra.append(f'DOI: <a href="https://doi.org/{f["doi"]}" color="#7a1f2b">{esc(f["doi"])}</a>')
    elif f.get('url'):
        extra.append(f'<a href="{esc(f["url"])}" color="#7a1f2b">{esc(f["url"])}</a>')
    if p['idx']: extra.append(f'{t["indexed"]}: {IDX.get(p["idx"], p["idx"])}')
    if p['cites']: extra.append(f'{p["cites"]} {t["cites"]}')
    if p['best_paper']: extra.append(f'<b>★ {t["best"]}</b>')
    if extra: s += ' <font color="#555555">' + ' · '.join(extra) + '</font>'
    return Paragraph(s, ST['item'])


def build(lang, papers):
    t = TXT[lang]
    S = [Paragraph('Marian Ileana', ST['name']), Paragraph(t['title'], ST['title']),
         Paragraph(t['role'], ST['sub']), Paragraph(t['aff'], ST['sub']),
         Paragraph(t['summary'].format(n=len(papers), c=sum(p['cites'] for p in papers), h=H_INDEX), ST['sub']),
         Paragraph('contact@marianileana.ro · <a href="https://marianileana.ro/" color="#7a1f2b">marianileana.ro</a>', ST['sub']),
         Spacer(1, 5), HRFlowable(width='100%', thickness=1.1, color=RED, spaceAfter=2)]
    n = 0
    for typ, label in t['groups']:
        group = [p for p in papers if p['type'] == typ]
        if not group:
            continue
        group.sort(key=lambda p: (p['fields'].get('year', '0'), p['cites']), reverse=True)
        head = [Paragraph(f'{label.upper()} ({len(group)})', ST['h']),
                HRFlowable(width='100%', thickness=0.5, color=RULE, spaceAfter=4)]
        for i, p in enumerate(group):
            n += 1
            e = entry(n, p, t)
            S.append(KeepTogether(head + [e]) if i == 0 else e)
    S += [Spacer(1, 8), HRFlowable(width='100%', thickness=0.5, color=RULE, spaceAfter=4),
          Paragraph(t['footer'].format(d=datetime.date.fromisoformat(STATS['updated']).strftime('%d.%m.%Y')), ST['note'])]

    def footer(canv, doc):
        canv.setFont('DV', 7); canv.setFillColor(GREY)
        canv.drawRightString(A4[0] - 45, 22, f'{doc.page}')
        canv.drawString(45, 22, f'Marian Ileana · {t["title"]}')
    doc = SimpleDocTemplate(str(ROOT / t['file']), pagesize=A4, leftMargin=45, rightMargin=45, topMargin=38,
                            bottomMargin=40, title=f'Marian Ileana - {t["title"]}', author='Marian Ileana')
    doc.build(S, onFirstPage=footer, onLaterPages=footer)
    return t['file'], n


def main():
    papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
    for lang in ('ro', 'en'):
        f, n = build(lang, papers)
        print(f'{f}: {n} entries')


if __name__ == '__main__':
    main()
