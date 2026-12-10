"""Gate tool candidate: KaTeX-error + backslash-integrity scan.

Source-level sweep over sites/*/src/content/docs for the corruption
classes the retrofit already hit (Stage A/B: 943 backslash corruptions;
multiple splice incidents):

  1. backslash-doubling corruption: `\\\\frac`-style commands (two
     backslashes before a letter) in prose or math, OUTSIDE code
     blocks. Legitimate LaTeX never starts a command with two
     backslashes; `\\` alone as a math row separator is exempt.
  2. unbalanced inline math: an odd count of unescaped `$` in a single
     paragraph (non-code) -- the unclosed-$ class that eats content.
  3. unbalanced environments: \\begin{X} without a matching \\end{X}
     in the same file (same-region pairing kept simple).

Run from repo root: python3 scripts/check-katex.py
Exit 0 = clean, 1 = findings (CI-ready).
"""
import re
import sys
from collections import Counter
from pathlib import Path

SITES = sorted(Path("sites").glob("*/src/content/docs"))
CODE_FENCE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
CORRUPT_BS = re.compile(r"\\\\[a-zA-Z]")
JSX_PROP_LINE = re.compile(r'(?:question|options|explanation|diagnoses|description)=\{?\[?"')

# Known LaTeX commands: a doubled-backslash run before one of these is
# corruption, not a matrix row separator (which is `\\` followed by cell
# content -- usually a single letter or digit).
KNOWN = set("""
begin end frac dfrac tfrac mu nu pi theta alpha beta gamma delta epsilon
varepsilon zeta eta kappa lambda sigma tau phi varphi chi psi omega
Gamma Delta Theta Lambda Sigma Phi Psi Omega sum prod int oint iint iiint
infty partial nabla times cdot div pm mp leq le geq ge neq ne approx equiv
sim simeq propto to rightarrow leftarrow Rightarrow Leftarrow
leftrightarrow Leftrightarrow mapsto longrightarrow in notin subset supset
subseteq supseteq cup cap emptyset varnothing forall exists neg land lor
sqrt text mathbb mathcal mathbf mathrm mathsf mathtt boldsymbol hat bar
tilde vec dot overline underline left right langle rangle binom pmatrix
bmatrix vmatrix cases aligned align gather array hline quad qquad
displaystyle operatorname mathop over under stackrel overrightarrow
overbrace underbrace angle perp parallel angle degree circ top bot vdots
ddots ldots cdots ell ell prime
""".split())
ENV_PAIR = re.compile(r"\\begin\{([a-zA-Z*]+)\}(.*?)\\end\{\1\}", re.DOTALL)
ENV_OPEN = re.compile(r"\\begin\{([a-zA-Z*]+)\}")


def strip_code(text: str) -> str:
    text = CODE_FENCE.sub("", text)
    return INLINE_CODE.sub("", text)


def findings_for(path: Path) -> list[str]:
    out = []
    raw = path.read_text(encoding="utf-8", errors="ignore")
    text = strip_code(raw)
    rel = str(path)

    # protected spans: LaTeX environments -- `\\x` inside `\begin{...}`
    # is a row separator (pmatrix et al), not a doubled command.
    env_spans = [(m.start(), m.end()) for m in ENV_PAIR.finditer(text)]
    for m in re.finditer(r"\\begin\{([a-zA-Z*]+)\}", text):
        end_m = re.search(r"\\end\{" + re.escape(m.group(1)) + r"\}", text[m.start():])
        if end_m:
            env_spans.append((m.start(), m.start() + end_m.end()))
    env_spans.sort()

    def is_protected(pos: int) -> bool:
        for s, e in env_spans:
            if s <= pos < e:
                return True
        return False

    def line_of(pos: int) -> int:
        return text.count("\n", 0, pos) + 1

    def line_snippet(pos: int, mlen: int) -> str:
        line_start = text.rfind("\n", 0, pos) + 1
        line_end = text.find("\n", pos)
        if line_end == -1:
            line_end = len(text)
        line = text[line_start:line_end]
        col = pos - line_start
        return f"...{line[max(0, col - 30):col + mlen + 20][-55:]!r}"

    # (classes 1-3 are HARD: they fail the gate. 4-5 are SOFT: report-only.)
    # 1a. backslash-doubling corruption, counted by backslash-run length.
    # Context rules:
    #   JSX prop lines: the generator escapes each real backslash as two,
    #     so a run of exactly 2 is CORRECT; 3 (broken escape), 4
    #     (double-escaped fixture), or more is corrupt.
    #   Environments: `\\x` inside \begin{...}...\end{...} is a row
    #     separator -- never flagged.
    #   Plain markdown/math: a run of 2 or more before a KNOWN command is
    #     corrupt; a run of 2 before a single letter is a row separator
    #     (`a\\b`) and is skipped; unknown multi-letter runs are flagged
    #     for manual review.
    for m in re.finditer(r"(\\+)([a-zA-Z]+)", text):
        bs_run = len(m.group(1))
        cmd = m.group(2)
        if is_protected(m.start()):
            continue
        line_start = text.rfind("\n", 0, m.start()) + 1
        nl = text.find("\n", m.start())
        line = text[line_start:(nl if nl != -1 else len(text))]
        in_jsx = bool(JSX_PROP_LINE.search(line))
        bad = False
        kind = ""
        if in_jsx:
            # backtick template literals legitimately carry single-bs
            # escapes (\n, \t, \`, \', \") -- only runs != 1 are suspect
            if bs_run == 1:
                bad = False
            elif bs_run != 2:
                bad, kind = True, f"backslash-run {bs_run} inside JSX prop (expect 1 in template literals, 2 in quoted strings)"
        elif bs_run >= 2:
            if cmd in KNOWN:
                bad, kind = True, "corrupt double-backslash command"
            elif bs_run >= 3:
                bad, kind = True, f"unknown command after {bs_run} backslashes"
            # bs_run == 2 with a non-KNOWN (often single-letter) word:
            # row separator, skipped
        if bad:
            out.append(("hard", f"{rel}:{line_of(m.start())} {kind}: {m.group(0)[-24:]!r} {line_snippet(m.start(), len(m.group(0)))}"))

    # 1b. spacing-command class (`\\,` `\\;` `\\:` `\\!`) -- a doubled run
    # before punctuation outside environments; inside JSX only runs > 2.
    for m in re.finditer(r"(\\+)([,;:!])", text):
        bs_run = len(m.group(1))
        if is_protected(m.start()):
            continue
        line_start = text.rfind("\n", 0, m.start()) + 1
        nl = text.find("\n", m.start())
        line = text[line_start:(nl if nl != -1 else len(text))]
        in_jsx = bool(JSX_PROP_LINE.search(line))
        if in_jsx:
            continue  # template-literal escapes (\n, \`, \') handled in 1a
        bad = bs_run >= 2
        if bad:
            out.append(("hard", f"{rel}:{line_of(m.start())} double-backslash spacing command: {m.group(0)[-24:]!r} {line_snippet(m.start(), len(m.group(0)))}"))

    # 2. unbalanced $ per paragraph. Block-level div tags are paragraph
    #    breaks (a div-wrapped table followed by prose is NOT one
    #    paragraph). An odd total count is only a finding when the
    #    leftover dollar looks like an unclosed MATH opener (followed by
    #    a letter, backslash, or paren). Currency ($100), shell
    #    positionals ($1), and `${x}` expansions read as digit/brace/
    #    slash followers and are skipped.
    mathy = re.sub(r"</?div[^>]*>", "\n\n", text)
    for para in re.split(r"\n\s*\n", mathy):
        dollars = para.count("$") - para.count("\\$")
        if dollars % 2 == 1 and re.search(r"\$(?=[A-Za-z\\(])", para):
            head = " ".join(para.split())[:80]
            out.append(("hard", f"{rel}: unbalanced $ ({dollars}) in paragraph: {head!r}"))

    # 3. unbalanced environments
    opened = Counter(ENV_OPEN.findall(text))
    for env, n in opened.items():
        m = len(re.findall(r"\\end\{" + re.escape(env) + r"\}", text))
        if n != m:
            out.append(("hard", f"{rel}: \\begin{{{env}}} x{n} vs \\end{{{env}}} x{m}"))

    # 4. \left without \right (and vice versa) inside math delimiters --
    #    HARD since 2026-12-10 (repair campaign cleared the backlog).
    for para in re.split(r"\n\s*\n", text):
        segs = re.findall(r"\$[^$]+\$", para)
        for seg in segs:
            nl = len(re.findall(r"\\left(?![a-zA-Z])", seg))
            nr = len(re.findall(r"\\right(?![a-zA-Z])", seg))
            if nl != nr:
                out.append(("hard", f"{rel}: \\left x{nl} vs \\right x{nr} in: {' '.join(seg.split())[:70]!r}"))

    # 5. escaped-brace math corruption: `\{` used as a grouping brace in
    #    math after ^/_ -- HARD since 2026-12-10 (campaign cleared).
    for para in re.split(r"\n\s*\n", text):
        if para.count("$") % 2 == 1:
            continue
        for m in re.finditer(r"[\^_]\\\{", para):
            out.append(("hard", f"{rel}: literal-brace grouping after ^/_ : {para[max(0, m.start()-25):m.start()+30]!r}"))
            break
    return out

    # 3. unbalanced environments
    opened = Counter(ENV_OPEN.findall(text))
    closed_pairs = len(ENV_PAIR.findall(text))
    for env, n in opened.items():
        m = len(re.findall(r"\\end\{" + re.escape(env) + r"\}", text))
        if n != m:
            out.append(("hard", f"{rel}: \\begin{{{env}}} x{n} vs \\end{{{env}}} x{m}"))
    if closed_pairs == 0 and not opened:
        pass
    return out


def main() -> int:
    files_scanned = 0
    hard: list[str] = []
    soft: list[str] = []
    for root in SITES:
        for pat in ("*.md", "*.mdx"):
            for p in sorted(root.rglob(pat)):
                files_scanned += 1
                for sev, msg in findings_for(p):
                    (hard if sev == "hard" else soft).append(msg)
    for f in hard:
        print(f)
    print(f"\nscanned {files_scanned} files, hard findings: {len(hard)}, soft (report-only worklist): {len(soft)}")
    for f in soft:
        print(f"[soft] {f}")
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
