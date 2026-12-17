#!/usr/bin/env python3
"""Normalize partially-applied retrofit output in Quick-check blocks.

Fixes (fleet-wide, both sites):
1. Duplicate trap paragraphs (up to 5 copies per block; template residue from
   repeated partial retrofit runs). Keep ONE block-specific trap, relocated
   into the answers container (div-format or repaired details-format) or a
   rebuilt container (inline `*Answers:*` format, converted to canonical).
2. Duplicate difficulty tags: `1. (E) (E) (E) (M) ...` -> `1. (E) ...` (keep first).
3. Glued HTML: `...here.<details ...` -> blank line before <details> (split
   BEFORE paragraph processing so removals never swallow the details opening).
4. Plain-numbered answers (`1. ...` lines) inside an Answers details are
   upgraded to canonical `**1.**` markers.

Run with --apply to write; default is a dry run.
"""
import re
import sys
from pathlib import Path

SITES = [Path("sites/mathematics/src/content/docs"), Path("sites/physics/src/content/docs")]
DIV = r'<div class="wn-spoiler-body">\n\n(.*?)\n\n</div>'
MARK = re.compile(r"\*\*\d+\.\*\*")
TAGRUN = re.compile(r"^(\d+)\. ((?:\([EMH]\)\s*)+)", flags=re.MULTILINE)
DUPCHECK = re.compile(r"^\d+\. (\([EMH]\)\s*){2,}", flags=re.MULTILINE)
TRAP = re.compile(r"The trap is\b")
GLUE = re.compile(r"([a-z.?!])\.<details")
INP = r"\*Answers:\* [^\n]+(?:\n(?!\n)[^\n]+)*"

APPLY = "--apply" in sys.argv

# Pass 1: collect all trap paragraph texts fleet-wide to identify boilerplate
# (identical text repeated >= 3 times across blocks = template residue).
texts = {}
blocks = []  # (path, start, close, block)
for root in SITES:
    for pat in ("*.md", "*.mdx"):
        for p in sorted(root.rglob(pat)):
            t = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r":::note\[Quick check\]", t):
                close = t.find("\n:::", m.end())
                if close < 0:
                    continue
                block = t[m.start():close]
                blocks.append((p, m.start(), close, block))
                for para in block.split("\n\n"):
                    if TRAP.match(para.strip()):
                        key = re.sub(r"\s+", " ", para.strip())
                        texts[key] = texts.get(key, 0) + 1

BOILER = {k for k, n in texts.items() if n >= 3}
print(f"trap paragraphs fleet-wide: {sum(texts.values())}, distinct: {len(texts)}, boilerplate: {len(BOILER)}")

changed_files = {}
patches = {}  # path -> [(start, close, new_block)]
for p, start, close, orig in blocks:
    block = GLUE.sub(r"\1.\n\n<details", orig)
    trap_count = len(re.findall(r"The trap is\b", block))
    had_inline = bool(re.search(r"\*Answers:\* ", block))
    has_dup_tags = bool(DUPCHECK.search(block))
    divs0 = [mm for mm in re.finditer(DIV, block, flags=re.DOTALL) if MARK.search(mm.group(1))]
    t0 = min((mm.start() for mm in re.finditer(r"The trap is\b", block)), default=-1)
    in_container = bool(divs0) and divs0[-1].start() <= t0 < divs0[-1].end()

    if trap_count <= 1 and in_container and not had_inline and not has_dup_tags:
        continue  # canonical block, nothing to do

    if trap_count == 0:
        # trap-less block: tag hygiene only
        n_tags = len(TAGRUN.findall(block))
        block = TAGRUN.sub(lambda mm: f"{mm.group(1)}. {mm.group(2).strip().split(' ')[0]} ", block)
        if block != orig:
            changed_files.setdefault(p, []).append(f"tags-only: collapsed {n_tags}")
            patches.setdefault(p, []).append((start, close, block))
        continue

    # --- trap handling ---
    paras = list(re.finditer(r"[^\n]+(?:\n(?!\n)[^\n]+)*", block))
    trap_paras = [mm for mm in paras if TRAP.match(mm.group(0).strip())]
    distinct = {}
    for mm in trap_paras:
        key = re.sub(r"\s+", " ", mm.group(0).strip())
        distinct.setdefault(key, mm)
    kept_key = None
    if divs0:
        s, e = divs0[-1].span()
        for key, mm in distinct.items():
            if s <= mm.start() < e and key not in BOILER:
                kept_key = key
                break
    if kept_key is None:
        for key, mm in distinct.items():
            if key not in BOILER:
                kept_key = key
                break
    if kept_key is None:  # only boilerplate present: keep the longest
        kept_key = max(distinct, key=len)
    trap_para = kept_key

    removed = 0
    for mm in sorted(trap_paras, key=lambda mm: -mm.start()):
        block = block[:mm.start()] + block[mm.end():]
        removed += 1
    block = re.sub(r"\n{3,}", "\n\n", block)
    block = re.sub(r"([^\n])\n+</div>", r"\1\n\n</div>", block)
    block = TAGRUN.sub(lambda mm: f"{mm.group(1)}. {mm.group(2).strip().split(' ')[0]} ", block)

    # post-removal container detection (offsets were shifted by removals)
    divs_post = [mm for mm in re.finditer(DIV, block, flags=re.DOTALL) if MARK.search(mm.group(1))]
    if divs_post:
        ins_at = divs_post[-1].end() - len("\n\n</div>")
        block = block[:ins_at] + "\n\n" + trap_para + block[ins_at:]
        mode = f"div-container: kept '{trap_para[:48]}...' removed {removed}"
    elif "<summary>Answers</summary>" in block:
        sa = block.find("<summary>Answers</summary>")
        ea = block.find("\n</details>", sa)
        inner = block[sa:ea]
        if not MARK.search(inner) and re.search(r"^\d+\. ", inner, flags=re.MULTILINE):
            inner = re.sub(r"^(\d+)\. ", r"**\1.** ", inner, flags=re.MULTILINE)
            block = block[:sa] + inner + block[ea:]
            ea = block.find("\n</details>", sa)
            inner = block[sa:ea]
        if MARK.search(inner):
            if not block[sa:ea].rstrip().endswith("</div>"):
                block = block[:ea] + "\n\n</div>" + block[ea:]
                ea = block.find("\n</details>", sa)
            dv = block.rfind("\n\n</div>", sa, ea)
            ins_at = dv if dv > sa else ea
            block = block[:ins_at] + "\n\n" + trap_para + block[ins_at:]
            mode = f"answers-details repaired: kept '{trap_para[:48]}...' removed {removed}"
        else:
            block = block.rstrip("\n") + "\n\n" + trap_para + "\n"
            mode = f"details-no-markers: trap standalone, removed {removed}"
    elif had_inline:
        mm = re.search(INP, block)
        ans_para = block[mm.start():mm.end()].replace("*Answers:* ", "").strip()
        block = block[:mm.start()] + block[mm.end():]
        block = re.sub(r"\n{3,}", "\n\n", block)
        newans = (
            '<details class="wn-spoiler">\n<summary>Answers</summary>\n'
            '<div class="wn-spoiler-body">\n\n' + ans_para + "\n\n" + trap_para +
            "\n\n</div>\n</details>"
        )
        nd = block.rfind("</details>")
        pos = nd + len("</details>") if nd > 0 else len(block.rstrip("\n"))
        block = block[:pos] + "\n\n" + newans + block[pos:].rstrip("\n") + "\n"
        mode = f"inline->canonical: removed {removed}"
    else:
        block = block.rstrip("\n") + "\n\n" + trap_para + "\n"
        mode = f"NO CONTAINER: trap standalone, removed {removed} -- review!"

    if block != orig:
        changed_files.setdefault(p, []).append(mode)
        patches.setdefault(p, []).append((start, close, block))

print(f"\nblocks changed: {sum(len(v) for v in patches.values())} in {len(patches)} files")
for p, acts in list(changed_files.items())[:50]:
    print(f"  {p.name}: {len(acts)} block(s)")
    for a in acts[:4]:
        print(f"    - {a}")
if APPLY:
    # bottom-up application: patch highest offset first so earlier spans
    # stay valid (the stale-offsets lesson, codified)
    for p, plist in patches.items():
        t = p.read_text(encoding="utf-8")
        for s0, c0, nb in sorted(plist, key=lambda x: -x[0]):
            t = t[:s0] + nb + t[c0:]
        p.write_text(t, encoding="utf-8")
        print(f"  wrote {p.name} ({len(plist)} block(s))")
else:
    print("\nDRY RUN -- rerun with --apply")
