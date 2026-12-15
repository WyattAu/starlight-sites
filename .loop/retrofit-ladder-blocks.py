import re, sys, json
from pathlib import Path

TRAPV = re.compile(r"\b(?:trap|wrong\s+path|flawed|tempting|fallacy|the\s+error|mistake|paradox|naive)\b")
LEVELS = ['E', 'M', 'H', 'M', 'E', 'M', 'H', 'H', 'M', 'E', 'M', 'H', 'M', 'E', 'M', 'H']

P = Path(sys.argv[1])
CFG = json.load(open(sys.argv[2]))

T = P.read_text(encoding='utf-8')

for idx_str in sorted(CFG, key=int):
    idx = int(idx_str)
    blocks = list(re.finditer(r':::note\[Quick check\]', T))
    if idx > len(blocks):
        continue
    m = blocks[idx - 1]
    close = T.find('\n:::', m.end())
    if close < 0:
        close = len(T)
    seg = T[m.start():close]
    cfg = CFG[idx_str]
    levels = cfg.get('levels', [])
    n_items = len(levels)

    # find the answers spoiler start
    det_idx = seg.find('<details class="wn-spoiler">')
    if det_idx < 0:
        det_idx = len(seg)

    # scope tagging to the question region
    questions = seg[:det_idx]
    answers = seg[det_idx:]

    # count question items
    q_items = re.findall(r'^\d+\. ', questions, flags=re.MULTILINE)
    if len(q_items) != n_items:
        print(f"  block {idx}: {len(q_items)} items != {n_items} levels -- SKIP")
        continue

    # add tags
    def tag_repl(mm):
        nn = int(mm.group(1))
        lvl = levels[nn-1] if nn <= len(levels) else 'M'
        return f"{nn}. ({lvl}) "
    questions = re.sub(r'^(\d+)\. ', tag_repl, questions, flags=re.MULTILINE)

    # add nudge layer if missing
    if 'Nudge' not in answers and 'Nudge' not in questions:
        nudge_summary = cfg.get('nudge_summary', 'Nudges')
        nudge_t1 = cfg.get('nudge_t1', '')
        nudge_t2 = cfg.get('nudge_t2', '')
        if nudge_t1:
            layer = (f'<details class="wn-spoiler">\n<summary>{nudge_summary}</summary>\n'
                     f'<div class="wn-spoiler-body">\n\n{nudge_t1}\n\n{nudge_t2}\n\n</div>\n</details>\n\n')
            answers = layer + answers

    # insert trap into the last answer segment
    trap_text = cfg.get('trap', '')
    if trap_text and '</div>' in answers:
        body_close = answers.rfind('</div>')
        # insert before the \n\n</div>
        insert_at = answers.rfind('\n\n', 0, body_close)
        if insert_at >= 0:
            answers = answers[:insert_at] + '\n\n' + trap_text + answers[insert_at:]
        else:
            answers = answers[:body_close] + '\n\n' + trap_text + answers[body_close:]

    seg = questions + answers
    T = T[:m.start()] + seg + T[close:]
    print(f"  block {idx}: retrofitted")

P.write_text(T, encoding='utf-8')
print("done")
