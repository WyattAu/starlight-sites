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
    items = list(re.finditer(r'^(\d+)\. ', seg, flags=re.MULTILINE))
    if len(items) != len(levels):
        print(f"block {idx}: item count {len(items)} != levels {len(levels)} -- SKIP")
        continue
    def tag_repl(mm):
        n = int(mm.group(1))
        return f"{n}. ({levels[n-1]}) "
    seg = re.sub(r'^(\d+)\. ', tag_repl, seg, flags=re.MULTILINE)
    body_tail = seg.split('</div>')[-1]
    if 'The trap' not in body_tail and cfg.get('trap'):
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
