# Contract: Physics/Mathematics Chapter Authoring

Version 3 (2026-12-20). Verified across 15+ chapter sections in the E&M, QM,
thermal, mechanics, and performance tracks.

## Task shape

Extend an EXISTING host chapter with a new section (~900-2,600 words
depending on the brief) + 1-2 QC ladders. Match the host's section patterns,
heading style, and conventions exactly. Append or slot naturally without
renumbering existing sections. Never create files unless the brief says so.

## The estate-citation clause

When the brief says "estate-citation contract": every chapter carries an
"In this estate" section citing REAL code from
`~/dev/src/github.com/WyattAu/<repo>/` -- read the actual sources before
citing, cite repo + file + the pattern (2-3 per chapter), never invent code
that isn't there.

## QC ladder format (the blocking audit enforces six rules)

The ladders follow the canonical shape. The variant depends on the file:

- **.md files**: `:::note[Quick check]` asides with `<details
  class="wn-spoiler">` + `<div class="wn-spoiler-body">` wrappers for both
  the Nudges and the Answers layers.
- **.mdx files**: NO raw divs inside the aside -- the Nudges and Answers
  `<details class="wn-spoiler">` blocks sit INSIDE the aside with their
  content DIRECTLY after the `<summary>` line. Reference
  `sites/physics/src/content/docs/1-classical-mechanics/6_central-force-problems.mdx`
  §6.7/6.8 for the exact working shape.

Both variants: 8 items, ONE tag (E)/(M)/(H) each, answers ≥60 chars as
`**N.**` markers, ≤2 recall stems (State/Name/Give/List/Write/What is/Which)
per ladder, no ≥10-word phrase reuse from the body, block-specific trap
sentence as the FINAL paragraph inside the Answers container.

## The six blocking rules (gate v1.4)

1. Tags present (one per item)
2. Hint/Nudge layer present
3. Trap present (trap vocabulary: trap, mistake, flawed, tempting, fallacy,
   instead of, naive, the error)
4. Echo zero (no ≥10-word phrase reused from the chapter body in answers)
5. Bare zero (every answer segment ≥60 chars)
6. Recall-stem overuse zero (≤2 recall stems per ladder)

## The hard bans

- No em-dashes (U+2014) -- use "--"
- No raw divs/spans inside ::: asides in .mdx files
- No raw `{` outside $...$ math in .mdx files
- Math in $...$ KaTeX; wrap lines ~90 chars

## Verification before reporting

```
python3 .loop/audit-questions-4c.py        # exit 0; your files clean
python3 scripts/check-katex.py             # 0 hard findings
node scripts/lint-asides.js                # 0 violations
node --max-old-space-size=1024 scripts/fix-display-math.mjs --check  # 0
em-dash grep on your files                 # 0
```

Failures in OTHER agents' files are not yours; yours must be clean.

## Reporting

≤15 lines: files, word counts, ladder counts, verification results for your
files, the mapping rows covered (for the centralized update), anything
needing review. No transcripts. Never commit or push.
