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

    # 1. backslash-doubling corruption (per line for actionable output).
    # Context matters: inside JSX prop strings (`question={"..."}"`) the
    # generator's jsString escapes every backslash, so `\\x` is the
    # CORRECT encoding there -- only `\\\\x` (4 literal) is corrupt.
    # Everywhere else (markdown prose/math), `\\x` is already corrupt.
    for i, line in enumerate(text.split("\n"), 1):
        in_jsx_prop = bool(re.search(r'(?:question|options|explanation|diagnoses|description)=\{?\[?"', line))
        pat = re.compile(r"\\\\\\\\[a-zA-Z]") if in_jsx_prop else CORRUPT_BS
        for m in pat.finditer(line):
            out.append(f"{rel}:{i} corrupt double-backslash command: {m.group(0)[-20:]!r} ...{line[max(0, m.start()-30):m.end()+20][-55:]!r}")

    # 2. unbalanced $ per paragraph
    for para in re.split(r"\n\s*\n", text):
        dollars = para.count("$") - para.count("\\$")
        if dollars % 2 == 1:
            head = " ".join(para.split())[:80]
            out.append(f"{rel}: unbalanced $ ({dollars}) in paragraph: {head!r}")

    # 3. unbalanced environments
    opened = Counter(ENV_OPEN.findall(text))
    closed_pairs = len(ENV_PAIR.findall(text))
    for env, n in opened.items():
        m = len(re.findall(r"\\end\{" + re.escape(env) + r"\}", text))
        if n != m:
            out.append(f"{rel}: \\begin{{{env}}} x{n} vs \\end{{{env}}} x{m}")
    if closed_pairs == 0 and not opened:
        pass
    return out


def main() -> int:
    files_scanned = 0
    findings: list[str] = []
    for root in SITES:
        for pat in ("*.md", "*.mdx"):
            for p in sorted(root.rglob(pat)):
                files_scanned += 1
                findings.extend(findings_for(p))
    for f in findings:
        print(f)
    print(f"\nscanned {files_scanned} files, findings: {len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
