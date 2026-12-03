#!/usr/bin/env python3
"""Build cv.pdf (2 pages). Figures come from stats.json and tools/papers.json.

    python3 tools/build_cv.py   (requires reportlab and the DejaVu fonts)
"""
import sys, json, pathlib, re, difflib
ROOT = pathlib.Path(__file__).resolve().parent.parent
STATS = json.loads((ROOT / 'stats.json').read_text(encoding='utf-8'))
PAPERS = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
N_PUBS = len([p for p in PAPERS if p['type'] != 'book'])


def cites_for(title):
    """Scholar citations of the site paper whose title best matches (CV titles are sometimes shortened)."""
    best = max(PAPERS, key=lambda p: difflib.SequenceMatcher(None, p['fields']['title'].lower(), title.lower()).ratio())
    return STATS['cites'].get(best['key'], 0)
from reportlab import rl_config
rl_config.invariant = 1   # reproducible PDFs: no timestamps, same bytes for the same content
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, KeepTogether, CondPageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

FD = '/usr/share/fonts/truetype/dejavu/'
for n, f in [('DV', 'DejaVuSans.ttf'), ('DV-B', 'DejaVuSans-Bold.ttf'),
             ('DV-I', 'DejaVuSans-Oblique.ttf'), ('DV-BI', 'DejaVuSans-BoldOblique.ttf')]:
    pdfmetrics.registerFont(TTFont(n, FD + f))
addMapping('DV', 0, 0, 'DV'); addMapping('DV', 1, 0, 'DV-B')
addMapping('DV', 0, 1, 'DV-I'); addMapping('DV', 1, 1, 'DV-BI')

RED = HexColor('#7a1f2b'); INK = HexColor('#111111'); GREY = HexColor('#666666')
LGREY = HexColor('#999999'); RULE = HexColor('#cccccc')

name = ParagraphStyle('name', fontName='DV-B', fontSize=20, leading=24, textColor=INK)
sub = ParagraphStyle('sub', fontName='DV', fontSize=8.8, leading=12, textColor=GREY)
links = ParagraphStyle('links', parent=sub, textColor=RED)
h = ParagraphStyle('h', fontName='DV-B', fontSize=9, leading=11, textColor=RED, spaceBefore=7, spaceAfter=2)
body = ParagraphStyle('body', fontName='DV', fontSize=8.6, leading=12.2, textColor=INK, alignment=TA_JUSTIFY)
small = ParagraphStyle('small', fontName='DV', fontSize=8, leading=11, textColor=INK)
bul = ParagraphStyle('bul', parent=small, leftIndent=10, firstLineIndent=0, spaceAfter=2.2)
foc = ParagraphStyle('foc', parent=small, spaceAfter=2.2)
etitle = ParagraphStyle('et', fontName='DV-B', fontSize=8.8, leading=11.5, textColor=INK)
emeta = ParagraphStyle('em', fontName='DV-I', fontSize=7.8, leading=10.5, textColor=GREY)
edate = ParagraphStyle('ed', fontName='DV', fontSize=7.8, leading=11.5, textColor=LGREY, alignment=TA_RIGHT)
note = ParagraphStyle('note', fontName='DV-I', fontSize=7.8, leading=11, textColor=GREY)

def A(url, text):
    return f'<a href="{url}" color="#7a1f2b">{text}</a>'

S = []
def section(title):
    S.append(CondPageBreak(70))
    S.append(Paragraph(title.upper(), h))
    S.append(HRFlowable(width='100%', thickness=0.6, color=RULE, spaceBefore=0, spaceAfter=4))

def entry(title, date, meta_lines):
    rows = [[Paragraph(title, etitle), Paragraph(date, edate)]]
    for m in meta_lines:
        rows.append([Paragraph(m, emeta), ''])
    t = Table(rows, colWidths=[390, 115])
    st = [('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 3),
          ('RIGHTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 0),
          ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]
    for i in range(1, len(rows)):
        st.append(('SPAN', (0, i), (1, i)))
    t.setStyle(TableStyle(st))
    S.append(KeepTogether([t, Spacer(1, 3)]))

# ── header ──
S.append(Paragraph('Marian Ileana', name))
S.append(Paragraph('PhD in Computer Science (defended September 2026) · POLITEHNICA Bucharest, Pitesti University Center', sub))
S.append(Paragraph('contact@marianileana.ro  ·  Pitesti, Romania  ·  ORCID 0009-0008-9624-2202  ·  Web of Science JEF-6095-2023', sub))
S.append(Paragraph(' · '.join([
    A('https://scholar.google.com/citations?user=I0XrhWkAAAAJ', 'Scholar'),
    A('https://www.researchgate.net/profile/Marian-Ileana', 'ResearchGate'),
    A('https://www.linkedin.com/in/marianileana/', 'LinkedIn'),
    A('https://sciprofiles.com/profile/4105199', 'SciProfiles'),
    A('https://www.scopus.com/authid/detail.uri?authorId=58882460300', 'Scopus'),
    A('https://dblp.org/search?q=Marian+Ileana', 'DBLP'),
    A('https://github.com/marianileana', 'GitHub'),
    A('https://marianileana.ro/', 'marianileana.ro')]), links))
S.append(Spacer(1, 4))
S.append(HRFlowable(width='100%', thickness=1.2, color=RED, spaceAfter=2))

section('Profile')
S.append(Paragraph(
    'Computer science researcher with a PhD defended in September 2026 (rating: Excellent), '
    f'{N_PUBS} publications (<b>h-index {STATS["h_index"]}</b>, {STATS["citations"]} citations on Google Scholar) and an academic monograph. '
    'I work on distributed systems that are too complex to test by hand: the tools I build learn how a '
    'healthy system behaves, then flag the failures that written tests never think to look for. Applied '
    'domains include healthcare informatics, IoT, CRM, and education technology.', body))

section('Research focus')
for b, t in [('Distributed web systems.', 'microservices, container orchestration, coordination patterns'),
             ('ML-based anomaly detection.', 'automated testing, system monitoring, pattern recognition'),
             ('Applied informatics.', 'IoT, CRM platforms, medical informatics (HL7 FHIR), education tech'),
             ('Formal methods.', 'finite state machines, timed automata, model checking')]:
    S.append(Paragraph(f'<font color="#7a1f2b">▸</font> <b>{b}</b> {t}', foc))

section('Education')
entry('Ph.D. Computer Science', '2020 - 2026', [
    'POLITEHNICA Bucharest · Pitesti University Center · Interdisciplinary Doctoral School',
    'Thesis: Distributed web systems: specification, verification and validation',
    'Public defense 14.09.2026 · rating Excellent · title confirmation pending (CNATDCU)'])
entry('M.Sc. Databases &amp; Web Technologies', '2018 - 2020',
      ['Faculty of Mathematics and Computer Science · University of Bucharest'])
entry('M.Sc. Economic Informatics', '2018 - 2020',
      ['Faculty of Cybernetics, Statistics and Economic Informatics · ASE Bucharest'])
entry('B.Sc. Computer Science', '2014 - 2017',
      ['Faculty of Mathematics and Computer Science · University of Bucharest'])

section('International research stays')
entry('Visiting Doctoral Researcher · Erasmus+', 'May - Jun 2023', [
    '„Angel Kanchev" University of Ruse, Bulgaria · Faculty of Electrical, Electronic and Automatic '
    'Engineering. Talk: Testing Specified Program System by Finite State Machines'])
entry('Visiting Doctoral Researcher · Erasmus+', 'Nov - Dec 2022', [
    'LORIA · Université de Lorraine / Inria, Nancy, France. Formal analysis of system specifications '
    'via FSM and timed automata'])

section(f'Selected publications (10 of {N_PUBS})')
pubs = [
    ('Ileana M, Milev V, Petrov P.', 'Formal verification of circuit-breaker fleets under two downstream overload semantics.', '<i>Mathematical and Software Engineering</i>, 12(1-2), pp. 13-21, 2026.'),
    ('Ileana M, Petrov P, Milev V.', 'AI-enabled secure and scalable distributed web architecture for medical informatics.', '<i>Applied Sciences</i>, 15(19) 10710. MDPI, 2025.'),
    ('Ileana M, Petrov P, Milev V.', 'Secure integration of sensor networks and distributed web systems for electronic health records and custom CRM.', '<i>Sensors</i>, 25(16) 5102. MDPI, 2025.'),
    ('Ileana M, Petrov P, Milev V.', 'Optimizing customer experience by exploiting real-time data generated by IoT and leveraging distributed web systems in CRM systems.', '<i>IoT</i>, 6(2) art. 24. MDPI, 2025.'),
    ('Ileana M, Oproiu MI, Marian CV.', 'Using Docker Swarm to improve performance in distributed web systems.', '<i>Proc. DAS 2024</i>, IEEE, pp. 1-6.'),
    ('Ileana M.', 'Optimizing performance of distributed web systems.', '<i>Informatica Economică</i>, 27(4), pp. 78-87, 2023.'),
    ('Ileana M.', 'Energy efficiency optimization in distributed web systems.', '<i>Proc. ISAS 2023</i>, IEEE, pp. 1-5.'),
    ('Popescu DA, Ileana M, Bold N.', 'Advanced security in distributed web systems using genetic algorithm-based techniques.', '<i>Tehnički Vjesnik</i>, 32(5), pp. 1932-1940, 2025.'),
    ('Ileana M.', 'Elevating medical efficiency and personalized care through the integration of AI and distributed web systems.', '<i>LNCS</i> 14799, pp. 3-11, Springer, 2024.'),
    ('Ileana M, Petrov P, Milev V.', 'Intelligent intrusion detection in IoT with explainable AI and distributed web systems.', '<i>Proc. Cyber-AI 2025</i>, IEEE, pp. 124-127.'),
]
for a, t, v in pubs:
    c = cites_for(t)
    S.append(Paragraph(f'• <b>{a}</b> {t} {v}' + (f' ({c} citations)' if c >= 10 else ''), bul))
S.append(Paragraph('Full list and citations: ' + A('https://scholar.google.com/citations?user=I0XrhWkAAAAJ', 'scholar.google.com')
                   + ' · ORCID ' + A('https://orcid.org/0009-0008-9624-2202', '0009-0008-9624-2202'), note))

section('Books')
S.append(Paragraph('• <b>Ileana M.</b> <i>Arhitecturi Web Distribuite: Fundamente, Securitate și Tehnologii Emergente</i> '
                   '(Distributed Web Architectures: Foundations, Security and Emerging Technologies). Editura PIM, Iași, 2026. '
                   'ISBN 978-630-385-023-8.', bul))

section('Awards')
entry('Crystal Award “Best Paper”', 'Jun 2025', ["CompSysTech'25 · Educational Aspects of IT Systems section. Keynote talk: Gamification of Student Assessment via RFID, Smart Simulators, and Blockchain"])
entry('Crystal Award “Best Paper”', 'Jun 2024', ["CompSysTech'24 · Network &amp; Information Security section. Keynote talk: Blockchain for Validation and Certification of Competencies in Education"])
entry('Crystal Award “Best Paper”', 'Oct 2023', ["62nd Scientific Conference RU&amp;SU'23 · University of Ruse. A Dynamic Load Balancing Algorithm for Distributed Web Systems"])
entry('1st place (team)', 'Jun 2021', ['UNbreakable Romania 2021 · national cybersecurity competition (Bit Sentinel, Orange, ANSSI)'])

section('Peer review')
S.append(Paragraph('Certificates of Excellence in Reviewing from: <i>Asian Journal of Education and Social Studies</i> (2024, 2025) · '
                   '<i>Asian Journal of Research in Computer Science</i>, SCIENCEDOMAIN International (2025) · '
                   '<i>Journal of Scientific Research and Reports</i> (2025) · Book Publisher International (2024, 2025).', small))

section('Technical skills')
for b, t in [('Languages.', 'Java, Python, Kotlin, PHP, Objective-C, C/C++, SQL'),
             ('Distributed systems.', 'Docker, Docker Swarm, microservices, edge computing, load balancing'),
             ('ML &amp; data.', 'Random Forest, SVM, anomaly detection, time-series analysis'),
             ('Web &amp; mobile.', 'Django, Node.js, REST APIs, Android (Java/Kotlin), iOS (Objective-C)'),
             ('Databases.', 'PostgreSQL, MySQL, SQLite, NoSQL'),
             ('Formal methods &amp; tools.', 'MATLAB, Z3, finite state machines, timed automata, model checking'),
             ('Bibliometric &amp; research tools.', 'Web of Science, InCites, Scopus, Mendeley, LaTeX')]:
    S.append(Paragraph(f'<b>{b}</b> {t}', foc))

section('Languages')
S.append(Paragraph('<b>Romanian</b>: native  ·  <b>English</b>: C1 (reading, listening, speaking) / B2 (writing)  ·  <b>French</b>: A1', small))

section('Teaching, service &amp; selected experience')
S.append(Paragraph('<b>Teaching.</b> Delivered the course <i>Testing Specified Program System by FSM</i> to Erasmus+ students from '
                   'France, Georgia, Jordan, Kyrgyzstan, Romania, Turkey, Vietnam (University of Ruse, 2023). Completed '
                   'Postgraduate Pedagogical Module Levels I &amp; II (University of Pitesti, 2021-2022).', foc))
S.append(Paragraph('<b>Industry.</b> Full-Stack Developer (Intern), Romanian Parliament, Chamber of Deputies (Oct-Dec 2026). '
                   'PHP Developer (Intern) at Government of Romania, MAI/DSU and Romanian Parliament, Chamber of Deputies '
                   '(Apr-Sep 2022). Earlier: Java/Android developer at Roweb, Dräxlmaier Group, Cetelem (2016-2017).', foc))
S.append(Spacer(1, 4))
S.append(HRFlowable(width='100%', thickness=0.6, color=RULE, spaceAfter=4))
S.append(Paragraph('Full Europass CV (including all publications, workshops, awards, civic engagement) available on request.', note))

doc = SimpleDocTemplate(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / 'cv.pdf'), pagesize=A4, leftMargin=45, rightMargin=45, topMargin=36, bottomMargin=34,
                        title='Marian Ileana - CV', author='Marian Ileana')
doc.build(S)
