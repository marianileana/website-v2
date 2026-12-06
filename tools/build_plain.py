#!/usr/bin/env python3
"""Insert the plain-language summaries (tools/plain_summaries.json) into index.html.

Each publication gets <p class="simple-only s-sum"> with an English and a Romanian span;
the simple view shows the span that matches the page language. Idempotent: existing
summaries are replaced. Run before build_ro.py (build_all.sh does this)."""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / 'tools' / 'plain_summaries.json').read_text(encoding='utf-8'))
idx = ROOT / 'index.html'
s = idx.read_text(encoding='utf-8')
s = re.sub(r'\n {10}<p class="simple-only s-sum">.*?</p>', '', s)

done, missing = 0, []
def add(m):
    global done
    art = m.group(0)
    key = re.search(r'data-key="([^"]+)"', art).group(1)
    if key not in S:
        missing.append(key); return art
    e, r = html.escape(S[key]['en']), html.escape(S[key]['ro'])
    block = (f'\n          <p class="simple-only s-sum"><span class="s-en" lang="en">{e}</span>'
             f'<span class="s-ro" lang="ro">{r}</span></p>')
    done += 1
    return re.sub(r'(<div class="pub-venue">.*?</div>)', lambda v: v.group(1) + block, art, count=1, flags=re.S)

s = re.sub(r'<article class="pub".*?</article>', add, s, flags=re.S)
idx.write_text(s, encoding='utf-8')
print(f'plain summaries: {done} inserted' + (f'; missing: {", ".join(missing)}' if missing else ''))
