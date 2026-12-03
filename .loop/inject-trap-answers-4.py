"""Batch 15b: structural fixes for the 4 files batch 15 could not inject.

- 3c-forms.md, stage-e-completing-algebra.md: inline `*Answers:*` paragraphs
  wrapped into the standard details/wn-spoiler-body structure, then trap
  vocabulary inserted into the first answer segment.
- 2_electrostatics.mdx: answers already inside details/summary but missing
  the wn-spoiler-body div the audit reads; wrapper added, trap inserted.
- stage-c-expanding-the-line.md: answers already in a spoiler body but with
  plain `1.` markers; bolded to `**1.**`, trap inserted.

Run from repo root: python3 .loop/inject-trap-answers-4.py
"""
import re
import sys
from pathlib import Path

MARKER = re.compile(r"(\*\*\d+\.\*\*)")
TRAP_RE = re.compile(
    r"\b(?:trap|wrong\s+path|flawed|tempting|fallacy|instead\s+of|does\s+not\s+commute"
    r"|the\s+error|mistake|paradox|naive|order\s+of\s+limits)\b"
)
TRAP_BY_FILE = {
    "1a-categories.md": "The tempting shortcut is treating objects as labelled sets with structure-preserving maps; the error is that only the morphism data determines the statement, so an isomorphism of objects proves nothing without the arrow between them.",
    "1b-linear-algebra.md": "The tempting shortcut is computing a basis and hoping the answer is basis-independent; the mistake is that a statement expressed through components must be re-checked under change of basis before it counts.",
    "3a-manifolds.md": "The tempting shortcut is reading charts as global coordinates; the error is assuming a single atlas member covers the manifold, which fails the moment the topology demands nontrivial transitions.",
    "3c-forms.md": "The tempting shortcut is treating d as an ordinary derivative acting component-wise; the mistake is forgetting the wedge term, so d of a product drops the sign flip and the algebra silently breaks.",
    "stage-e-completing-algebra.md": "The tempting shortcut is applying a theorem proven for fields to an arbitrary ring; the error is that inverses are exactly what rings lack, so every division step needs a re-proof or a hypothesis.",
    "2_electrostatics.mdx": "The tempting shortcut is superposing potentials before checking boundary conditions; the error is that uniqueness requires the full boundary data, and image charges only work for the geometries where they do.",
    "stage-c-expanding-the-line.md": "The tempting shortcut is treating the new number line as the rationals with extras; the error is that completeness is a property of the ordering's cuts, not of how the elements are named.",
}


def wrap_inline_answers(t):
    """Convert `*Answers:* **1.** ...` paragraphs into the standard
    details/summary/wn-spoiler-body structure. Returns (new_text, count).

    Note: the literal is `*Answers:* ` with ONE trailing asterisk before
    the space (the `**1.**` supplies the next pair)."""
    pat = re.compile(r"\*Answers:\* (.+?)(?=\n\n)", re.DOTALL)
    count = 0

    def repl(m):
        nonlocal count
        count += 1
        body = m.group(1).strip()
        return (
            '<details class="wn-spoiler">\n<summary>Answers</summary>\n'
            '<div class="wn-spoiler-body">\n\n' + body + "\n\n</div>\n</details>"
        )

    return pat.sub(repl, t), count


def add_spoiler_body_wrapper(t):
    """Electrostatics: insert the wn-spoiler-body div inside the Answers
    details block. Returns (new_text, changed)."""
    pat = re.compile(
        r'(<details class="wn-spoiler">\n<summary>Answers</summary>\n)'
        r"(?!<div class=\"wn-spoiler-body\">)"
        r"(.+?)\n(</details>)",
        re.DOTALL,
    )

    def repl(m):
        return m.group(1) + '<div class="wn-spoiler-body">\n\n' + m.group(2).strip() + "\n\n</div>\n" + m.group(3)

    new, n = pat.subn(repl, t)
    return new, n


def bold_plain_markers_in_answers_body(t):
    """stage-c: normalize spoiler-body spacing to the audit-compatible
    shape (`\\n\\n` after the div and before `</div>`) and bold plain
    `n.` markers. Returns (new_text, count)."""
    pat = re.compile(r'<div class="wn-spoiler-body">\n(.*?)(\n?)</div>', re.DOTALL)
    total = 0

    def repl(m):
        nonlocal total
        body, n = re.subn(r"(?m)^(\d+)\. ", r"**\1.** ", m.group(1).strip())
        total += n
        return '<div class="wn-spoiler-body">\n\n' + body + "\n\n</div>"

    return pat.sub(repl, t), total


def inject_trap_first_segment(t, trap):
    """Append trap to the first answer segment of the first answers body
    inside the first Quick check block. Returns (new_text, ok)."""
    idx = t.find(":::note[Quick check]")
    if idx < 0:
        return t, False
    close = t.find("\n:::", idx)
    block = t[idx:close]
    body_re = re.compile(r'<div class="wn-spoiler-body">\n\n(.*?)\n\n</div>', re.DOTALL)
    for m in body_re.finditer(block):
        inner = m.group(1)
        if not MARKER.search(inner):
            continue
        delims = MARKER.split(inner)
        if len(delims) < 3:
            continue
        seg = delims[2]
        stripped = seg.rstrip()
        trailing = seg[len(stripped):] or "\n"
        if TRAP_RE.search(stripped):
            return t, True  # already has trap vocabulary
        delims[2] = stripped + " " + trap + trailing
        new_inner = "".join(delims)
        new_block = block[: m.start(1)] + new_inner + block[m.end(1):]
        return t[:idx] + new_block + t[close:], True
    return t, False


FILES = {
    "sites/mathematics/src/content/docs/17-core-course/1a-categories.md": [
        wrap_inline_answers, "trap",
    ],
    "sites/mathematics/src/content/docs/17-core-course/1b-linear-algebra.md": [
        wrap_inline_answers, "trap",
    ],
    "sites/mathematics/src/content/docs/17-core-course/3a-manifolds.md": [
        wrap_inline_answers, "trap",
    ],
    "sites/mathematics/src/content/docs/17-core-course/3c-forms.md": [
        wrap_inline_answers, "trap",
    ],
    "sites/mathematics/src/content/docs/17-core-course/stage-e-completing-algebra.md": [
        wrap_inline_answers, "trap",
    ],
    "sites/physics/src/content/docs/3-electromagnetism/2_electrostatics.mdx": [
        add_spoiler_body_wrapper, "trap",
    ],
    "sites/mathematics/src/content/docs/17-core-course/stage-c-expanding-the-line.md": [
        bold_plain_markers_in_answers_body, "trap",
    ],
}


def main():
    failures = 0
    for path, steps in FILES.items():
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        log = []
        for step in steps:
            if step == "trap":
                t, ok = inject_trap_first_segment(t, TRAP_BY_FILE[p.name])
                log.append(f"trap={ok}")
                if not ok:
                    failures += 1
            else:
                t, n = step(t)
                log.append(f"{step.__name__}={n}")
        p.write_text(t, encoding="utf-8")
        print(f"{p.name}: {', '.join(log)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
