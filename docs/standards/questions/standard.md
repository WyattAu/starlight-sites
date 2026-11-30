# The question standard

version: 1.2.0 (2026-11-30)
status: normative
history: extracted from pedagogy 4c (2026-11-20); generalised beyond
Kaczor-Nowak with patterns.md (1.1.0); upgraded from the 100-book
corpus comparison in problem-books.md (1.2.0)

## Scope

Applies to: quick-check (QC) ladders, problem-set pages,
worked-example problem blocks, and practice-test items.
Does not apply to ponder questions (4a owns those), though a ladder
item that asks the reader to construct something may borrow 4a's
spirit.

## Why this standard exists

The ladders authored through 2026-11-19 were retrieval quizzes, not
problems. Benchmark: the problem-book tradition (Kaczor-Nowak,
Polya-Szego, Irodov, Morin). Seven defects were diagnosed, named,
and banned as the anti-patterns at the end of this file. Every rule
below kills one or more of them.

As of 1.2.0 the benchmark is no longer four books but one hundred:
problem-books.md compares the corpus of famous problem sets across
mathematics, physics, and statistics on the dimensions this standard
governs (difficulty marking, hint architecture, answer style, trap
culture, ladder structure). Each rule amendment in 1.2.0 cites the
corpus rows that motivated it.

## Rules

1. **Deliverable verbs.** Every problem demands a product: prove,
   show, derive, compute, find all, decide, bound, classify,
   construct. "State / Name / What is" appears in at most two of the
   eight slots (warm-up), and never when the question sentence
   contains the head of the answer.
2. **A concrete object in every statement.** An instance with
   numbers, a named system, or a parameterised family to classify.
   No bare "the susceptibility" without a system to compute it for.
   Where Irodov's economy is reachable, strip the givens to the
   minimum that determines the answer.
3. **Depth of at least two steps.** The solution chains at least two
   nontrivial moves. If one sentence of the section settles the item,
   it is not a problem.
4. **The trap.** At least one item baits a misconception (the page's
   common pitfall or the literature's classic one), and its answer
   names exactly where the tempting move fails. When the trap fires,
   the answer opens by naming the wrong path before the correction.
5. **Self-contained statement, transformed answer.** All data and
   notation live in the statement; earlier ladder items may be cited
   by number; no answer may echo a verbatim sentence of the section:
   the solver must transform, not locate.
6. **Ladder, not list.** Items are ordered by technique with a
   difficulty slope; later items may build on earlier ones; the final
   item pays off the discovery ladder by proving or computing the
   section's headline result in the guided case.
7. **Answers are arguments.** One to four sentences. The first
   sentence names the key idea; the mechanics follow; the result
   closes. Exact form first, decimal in parentheses. A bare number,
   or a number without its route, is rejected.
8. **Verification hook.** Where the result has a checkable edge, the
   answer includes it. The hook taxonomy (corpus: Krotov's
   estimate-first, Nahin's independent computation, Concrete
   Mathematics's full answers): an order-of-magnitude estimate, a
   dimension check, a limiting case, an equality case, a known exact
   value, or an independent computation. Numeric answers owe an
   estimate before the algebra: the algebra serves the estimate.

9. **Graduated hints.** Assistance is staged, never bundled. Problem
   sets stage three levels: the nudge (one sentence naming the crux
   abstractly), the route (the plan, no mechanics), the full
   solution. QC ladders stage at least a nudge in a spoiler before
   the answer on the trap slot and the hardest slot. A hard item with
   no nudge is the hintless cliff (anti-pattern 9). Corpus: Polya-
   Szego's split sections, Yaglom's three-level hints, Kalda's
   families, Halmos's Socratic prompts.
10. **Difficulty marking with a rubric.** Every QC ladder item and
   every problem-set item carries a tag after its number: (E) one
   technique, under five minutes from the section's material; (M) two
   techniques, or one technique beyond the section's worked examples;
   (H) an inversion whose resolution is the point, or three or more
   techniques. The slope is real: at least one (H) per problem set,
   the ladder's final item (M) or (H). Corpus: Morin's stars,
   Concrete Mathematics's numeric heat rating, Japan Physics
   Olympiad's tiers.
11. **Provenance line.** A problem adapted from a known source cites
   it ("after Irodov 12.4", "Putnam 1985 A-1"); original problems may
   carry a tradition tag ("Krotov-style", "Caltech qual"). Corpus:
   olympiad volumes and the exam-source series attribute everything.
12. **The closing remark.** On problem-set solutions, the answer ends
   with one sentence naming where the method generalises: which other
   problems it unlocks, or which assumption, relaxed, breaks it.
   Corpus: the remark convention of 200 Puzzling Physics Problems,
   Tao's worked solutions, Mathematical Miniatures.

## The default template (eight slots)

1. warm-up application on a concrete instance
2. a computation with data
3. a two-step derivation
4. a parameter or classification question
5. the trap
6. a guided proof of the headline claim
7. a boundary or limiting case
8. a synthesis item: a cross-section relation checked, or the next
   section's question raised

Slots may merge (six-item ladders are acceptable) provided every
rule holds. Problem-set pages additionally carry at least one
**phenomenon ladder**: one multi-part problem, (a) through (f) or
more, that builds a whole phenomenon step by step (Morin's format).

## Difficulty marking

Governed by rule 10: (E), (M), (H) tags are mandatory in QC ladders
and problem sets, with the rubric above. The v1.1 "optional" stance
is retired: the corpus's banks that grew unmarked became unnavigable,
and the audit's tag rate (9% at v1.1) was the measurable symptom.

## Anti-patterns (named, banned)

1. **Echo question** - the stem contains the head noun of the answer.
2. **Self-answerable stem** - reading the stem alone reveals the
   answer's shape.
3. **Cloud problem** - no concrete object; "the system" could be
   anything.
4. **One-liner** - one section sentence settles the item.
5. **Flat list** - no technique slope; items interchangeable.
6. **Echo answer** - the answer quotes the section verbatim.
7. **Assert solution** - the solution states the result without the
   route (the disease of the current problem-set pages).
8. **Bare number** - an answer that is a number with no route and no
   check.
9. **Hintless cliff** - a hard item with no nudge layer: the reader
   who needs one rung finds none, and the ladder is climbed only by
   its author.

## Governance

- Edit this file to change a rule. Bump the version: rules change =
  major, new pattern adopted = minor, wording = patch. Log the change
  in the changelog.
- Any rule change that invalidates shipped ladders creates a retrofit
  entry in `.loop/qc-rediscovery-standard.md`.
- Proposed tooling (not built): a `lint-questions` script that greps
  for echo-question stems ("State the", "What is the") and flags
  answers that are bare numbers. The review checklist is its
  manual form.

## Changelog

- 1.2.0 (2026-11-30): upgraded from the 100-book corpus in
  problem-books.md. New rules 9 (graduated hints, three stages),
  10 (difficulty marking with rubric, now mandatory), 11 (provenance
  line), 12 (the closing remark). Rule 8's hook taxonomy widened with
  the estimate and independent computation. New anti-pattern 9
  (hintless cliff). Difficulty section rewritten; governance notes
  the live audit script.
- 1.1.0 (2026-11-20): generalised beyond Kaczor-Nowak; adopted
  patterns from the full source set in patterns.md (two-stage
  disclosure, phenomenon ladders, diagnostic distractors, exact-form
  answers); added difficulty marking, anti-pattern list, governance.
- 1.0.0 (2026-11-20): initial extraction from pedagogy 4c.
