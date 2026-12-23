# Contract: Book-Parity Audit

Version 2 (2026-12-20). Verified across six books: Taylor, Griffiths E&M,
Griffiths QM, Schroeder, Rudin ch 9-11, plus the Spivak mapping.

## Task shape

Map a textbook against the estate's corpus: chapter tables with topic-mapped
problem ranges, our-ladder references, coverage markers, per-chapter coverage
lines, TOTAL, Gaps table, Recommended next ladders. Mapping only -- no content
authoring.

## Structure

Copy the sibling conventions exactly: `docs/comparisons/griffiths-qm-mapping.md`
uses ✓/⚠/✗/🔄 markers; `docs/comparisons/taylor-mechanics-mapping.md` uses
yes/partial/gap/divergent text markers. Either convention works; match the
nearest sibling. Rows are topic-mapped with `~` prefixes when problem
endpoints are unverified, with an explicit honesty note.

## The corpus grounding

Grep `^## ` headings and `Quick check` blocks across the track's chapters to
ground every mapping -- do NOT edit site content. Cite chapter file + section
for each ✓.

## Coverage conventions

- ✓ = laddered at comparable rigor (cite chapter file + section)
- ⚠ = partial (state the precise missing piece -- worth more than inflated ✓s)
- ✗ = no coverage
- 🔄 = deliberate divergence (e.g., a Lebesgue-first treatment superseding
  Riemann-Stieltjes; the chaos chapter leading with the logistic map)

## The honesty rules

Never verify problem numbers from memory -- mark them topic-mapped with the
honesty note, or verify against a physical/digital copy. ⚠/✗ rows with
specific gap descriptions are worth more than inflated ✓s. The audit's value
is the gap register it produces.

## Deliverables

Chapter tables, per-chapter coverage lines, TOTAL (full/partial/uncovered/
divergent), Gaps table (where ladders belong + effort S/M/L), Recommended
next ladders (prioritised).

## Style and verification

No em-dashes (U+2014) -- use "--"; wrap ~90 chars; the marker set only.
Em-dash grep 0 on the new file. Report ≤15 lines.
