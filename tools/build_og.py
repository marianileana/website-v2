#!/usr/bin/env python3
"""Build og-image.png (1200x630 social preview of the home page) from stats.json.

    python3 tools/build_og.py   (requires Pillow and the DejaVu fonts)
"""
import json, pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
M = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
B = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
G, FG, DIM, FAINT, AM = '#4ade80', '#e8e6df', '#8a857d', '#4a4640', '#fbbf24'


def main():
    stats = json.loads((ROOT / 'stats.json').read_text(encoding='utf-8'))
    papers = json.loads((ROOT / 'tools' / 'papers.json').read_text(encoding='utf-8'))
    n = len([p for p in papers if p['type'] != 'book'])
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), '#0a0a09')
    d = ImageDraw.Draw(im)
    f = lambda size, bold=False: ImageFont.truetype(B if bold else M, size)
    x = 70
    for t, c in [('marian', G), ('@', FAINT), ('ileana', AM), (':', FAINT), ('~/site', DIM), ('$', FAINT)]:
        d.text((x, 52), t, font=f(24), fill=c)
        x += d.textlength(t, font=f(24))
    d.line((70, 108, W - 70, 108), fill=FAINT, width=1)
    d.text((70, 150), '> whoami', font=f(26), fill=DIM)
    d.text((70, 195), 'marian.ileana', font=f(92, True), fill=FG)
    cx = 70 + d.textlength('marian.ileana', font=f(92, True)) + 14
    d.rectangle((cx, 215, cx + 44, 295), fill=G)
    d.text((70, 335), '> /role', font=f(26), fill=DIM)
    d.text((100, 378), 'computer science researcher · phd 2026', font=f(30), fill=FG)
    d.text((100, 420), 'politehnica bucharest · pitesti university center', font=f(26), fill=DIM)
    y = 495
    d.line((70, y - 18, W - 70, y - 18), fill=FAINT, width=1)
    x = 70
    for k, v in [('PUBLICATIONS', n), ('CITATIONS', stats['citations']), ('H-INDEX', stats['h_index'])]:
        d.text((x, y), k, font=f(20), fill=DIM)
        d.text((x, y + 30), str(v), font=f(44, True), fill=G)
        x += 300
    site = 'marianileana.ro'
    d.text((W - 70 - d.textlength(site, font=f(26)), y + 44), site, font=f(26), fill=AM)
    im.save(ROOT / 'og-image.png', optimize=True)
    print(f'og-image.png: {n} publications, {stats["citations"]} citations, h-index {stats["h_index"]}')


if __name__ == '__main__':
    main()
