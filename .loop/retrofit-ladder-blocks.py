import re
from pathlib import Path

import sys
import json
P = Path(sys.argv[1])
CFG = json.load(open(sys.argv[2]))


for idx in sorted(CFG, key=int):
    T = P.read_text(encoding='utf-8')
    blocks = list(re.finditer(r':::note\[Quick check\]', T))
    idx = int(idx)
    if idx > len(blocks):
        print(f"block {idx}: out of range"); break
    m = blocks[idx - 1]
    close = T.find('\n:::', m.end())
    start, end = m.start(), close
    seg = T[start:end]
    cfg = CFG[str(idx)]
    levels = cfg['levels']
    anchor0 = seg.find('<details class="wn-spoiler">')
    head0, tail0 = (seg[:anchor0], seg[anchor0:]) if anchor0 >= 0 else (seg, "")
    items = list(re.finditer(r'^(\d+)\. ', head0, flags=re.MULTILINE))
    if len(items) != len(levels):
        print(f"block {idx}: item count {len(items)} != levels {len(levels)} -- SKIP")
        continue
    def tag_repl(mm):
        n = int(mm.group(1))
        return f"{n}. ({levels[n-1]}) "
    # scope tagging to the question list (before the answers spoiler):
    # answer lines inside the spoiler are also numbered and must not
    # consume a level or receive a tag
    anchor = seg.find('<details class="wn-spoiler">')
    head, tail = (seg[:anchor], seg[anchor:]) if anchor >= 0 else (seg, "")
    head = re.sub(r'^(\d+)\. ', tag_repl, head, flags=re.MULTILINE)
    seg = head + tail
    body_tail = seg.split('</div>')[-1]
    answers_text = ' '.join(
        s.strip() for s in re.split(r'\*\*\d+\.\*\*', seg)[:1] +
        [s.strip() for m2 in re.finditer(r'<div class="wn-spoiler-body">\n\n(.*?)\n\n</div>', seg, flags=re.DOTALL)
         for s in re.split(r'\*\*\d+\.\*\*', m2.group(1))]
    )
    if not TRAPV.search(answers_text) and cfg.get('trap'):
        body_close = seg.rfind('</div>')
        seg = seg[:body_close] + '\n\n' + cfg['trap'] + '\n\n' + seg[body_close:]
    anchor = seg.find('<details class="wn-spoiler">')
    summary, t1, t2 = cfg['nudges']
    layer = (f'<details class="wn-spoiler">\n<summary>{summary}</summary>\n'
             f'<div class="wn-spoiler-body">\n\n{t1}\n\n{t2}\n\n</div>\n</details>\n\n')
    if anchor >= 0:
        seg = seg[:anchor] + layer + seg[anchor:]
    for old, new in cfg['recalls']:
        if old in seg:
            seg = seg.replace(old, new, 1)
    P.write_text(T[:start] + seg + T[end:], encoding='utf-8')
    print(f"block {idx}: retrofitted")
