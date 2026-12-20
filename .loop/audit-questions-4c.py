"""Audit every shipped QC ladder against question standard v1.2.0.

Mechanical checks (per file with a Quick check block):
  items      - ladder length (target 8)
  recall     - items opened by a recall-only stem (rule 1: max 2)
  whichq     - items opened by "Which ..." (self-answerable proxy)
  trap       - answers name a wrong path / flawed step (rule 4)
  echo       - 10-gram answer overlap with the page body (rule 5)
  bare       - answers shorter than 60 chars (rule 7)
  hint       - a Hint/Nudge spoiler layer exists (rule 9)
  tags       - (E)/(M)/(H) difficulty marks present (rule 10)
  prov       - provenance line present (rule 11, heuristic)

v1.2 changes from the v1.1 audit:
  - answers are captured in full (the old first-line regex
    undercounted bare answers on multi-line arguments)
  - difficulty tags are mandatory (rule 10), hints mandatory on the
    two hardest slots (rule 9): both are compliance gates now
  - provenance is reported as a heuristic count (rule 11)

Judgment checks (depth, concreteness, slope, remark) remain manual:
run docs/standards/questions/review-checklist.md on retrofits.

Run from repo root: python3 .loop/audit-questions-4c.py
"""
import re
from pathlib import Path

SITES = [Path("sites/mathematics/src/content/docs"), Path("sites/physics/src/content/docs"), Path("sites/programming/src/content/docs")]
RECALL = re.compile(r"^(?:\([EMH]\)\s*)?(?:State|Name|Give|List|Write)\b|^(?:\([EMH]\)\s*)?What (?:is|are)\b|^(?:\([EMH]\)\s*)?Which\b")
TRAP = re.compile(
    r"\b(?:trap|wrong\s+path|flawed|tempting|fallacy|instead\s+of|does\s+not\s+commute"
    r"|the\s+error|mistake|paradox|naive|order\s+of\s+limits)\b"
)
PROV = re.compile(r"\b(?:after [A-Z][a-z]+|adapted from|Putnam \d{4}|Krotov-style|qual\b)")
MARK = re.compile(r"\*\*\d+\.\*\*")


def norm(s):
    s = re.sub(r"\$[^$]*\$", " MATH ", s)
    return re.sub(r"[^a-z0-9 ]+", " ", s.lower())


def shingles(text, n=10):
    w = norm(text).split()
    return set(tuple(w[i:i + n]) for i in range(len(w) - n + 1))


rows = []
for root in SITES:
    for pat in ("*.md", "*.mdx"):
        for p in sorted(root.rglob(pat)):
            t = p.read_text(encoding="utf-8", errors="ignore")
            # v1.3: audit EVERY Quick check block in the file, not just
            # the first -- multi-section files carry several ladders.
            block_spans = []
            for m in re.finditer(r":::note\[Quick check\]", t):
                close = t.find("\n:::", m.end())
                if close < 0:
                    continue
                block_spans.append((m.start(), close))
            for bi, (idx, close) in enumerate(block_spans):
                block = t[idx:close]
                tag = f"{p}:{bi + 1}"
                body = t[:idx] + t[close:]
                body_sh = shingles(body)
                qs = re.findall(r"^\d+\. (.+)$", block, flags=re.MULTILINE)
                # v1.2 ladders may carry multiple spoiler bodies (nudge layer
                # before the answers layer): collect across all of them, and
                # take the item-marked bodies as the answers.
                bodies = re.findall(r'<div class="wn-spoiler-body">\n\n(.*?)\n\n</div>', block, flags=re.DOTALL)
                # v1.3.1: only marker-carrying bodies are answer layers;
                # nudges divs (no item markers) are hint-layer noise, never
                # answers. Fall back to details, then inline *Answers:*.
                cand_divs = [b for b in bodies if MARK.search(b)]
                cand_det = cand_inline = []
                if not cand_divs:
                    cand_det = [b for b in re.findall(
                        r'<details class="wn-spoiler">\n<summary>Answers</summary>\n(.*?)\n</details>',
                        block, flags=re.DOTALL) if MARK.search(b)]
                if not cand_divs and not cand_det:
                    cand_inline = [b for b in re.findall(
                        r'\*Answers:\* (.+?)(?=\n\n|\Z)', block, flags=re.DOTALL) if MARK.search(b)]
                bodies = cand_divs or cand_det or cand_inline
                answers = []
                for b in bodies:
                    parts = re.split(r"\*\*\d+\.\*\*", b)
                    segs = [s.strip() for s in parts[1:] if s.strip()]
                    if segs:
                        answers.extend(segs)
                recall = sum(1 for q in qs if RECALL.match(q))
                trap = any(TRAP.search(a) for a in answers)
                echo = sum(1 for a in answers if shingles(a) & body_sh and len(shingles(a) & body_sh) > 1)
                bare = sum(1 for a in answers if len(a) < 60)
                hint = "Hint" in block or "Nudge" in block
                tags = bool(re.search(r"\((?:E|M|H)\)", block))
                prov = any(PROV.search(a) for a in answers)
                rows.append((str(tag), len(qs), recall, trap, echo, bare, hint, tags, prov))

total = len(rows)
over = [r for r in rows if r[2] > 2]
no_trap = [r for r in rows if not r[3]]
echo_files = [r for r in rows if r[4] > 0]
hinted = [r for r in rows if r[6]]
tagged = [r for r in rows if r[7]]
prov = [r for r in rows if r[8]]
echo_hits = sum(r[4] for r in rows)
bare_hits = sum(r[5] for r in rows)

print(f"ladders audited: {total} (target 8 items each)")
print(f"rule1 recall-stem overuse (>2): {len(over)} ladders ({100*len(over)//max(total,1)}%)")
print(f"rule4 trap present: {total - len(no_trap)} ladders ({100*(total-len(no_trap))//max(total,1)}%)")
print(f"rule5 echo answers: {echo_hits} items across {len(echo_files)} ladders")
print(f"rule7 bare answers: {bare_hits} items")
print(f"rule9 hint/nudge layer present: {len(hinted)} ladders ({100*len(hinted)//max(total,1)}%)  [v1.2: mandatory]")
print(f"rule10 difficulty tags present: {len(tagged)} ladders ({100*len(tagged)//max(total,1)}%)  [v1.2: mandatory]")
print(f"rule11 provenance present: {len(prov)} ladders (heuristic)")
print()
print("v1.2 compliance gates (tags + hint + trap):")
full = [r for r in rows if r[7] and r[6] and r[3]]
print(f"  fully compliant ladders: {len(full)} of {total}")
print()
print("worst offenders (recall*2 + echo*3 + no-trap*2 + bare + no-hint + no-tags):")
def score(r):
    return r[2] * 2 + r[4] * 3 + (0 if r[3] else 2) + r[5] + (0 if r[6] else 1) + (0 if r[7] else 1)
for r in sorted(rows, key=score, reverse=True)[:20]:
    print(f"  s{score(r):3} recall={r[2]} echo={r[4]} bare={r[5]} trap={'y' if r[3] else 'n'} hint={'y' if r[6] else 'n'} tags={'y' if r[7] else 'n'} {r[0]}")

# v1.4: the QC compliance gate is BLOCKING -- CI fails unless every ladder
# carries the v1.2 mandatory layers (tags + hint + trap) AND the quality
# residuals stay at zero (echo / bare / recall-stem overuse).
import sys
ok = (total > 0 and len(full) == total
      and echo_hits == 0 and bare_hits == 0 and len(over) == 0)
sys.exit(0 if ok else 1)
