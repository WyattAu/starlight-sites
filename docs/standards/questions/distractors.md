# Distractor Quality Standard (practice questions) v1.0

Scope: every multiple-choice question in `fixtures/practice/*.json`
and every page generated from them. This standard governs the WRONG
options (distractors) and their per-distractor diagnoses. The QC
question standard (`standard.md`) governs ladder questions; this file
governs practice MCQs. Status: normative for new content; existing
fixtures are being migrated to it by the conversion campaign.

## Rule 1 -- every distractor encodes a named fault

A distractor must be the answer a real student would produce by making
a specific, nameable mistake: forgetting to square an order, reading a
confidence level as a probability, applying the parallel formula to a
series circuit. If you cannot say what fault produces the option, the
option is filler -- replace it with one you can name.

## Rule 2 -- diagnoses state the fault and the correction

Each wrong option carries a diagnosis (the `diagnoses` array, aligned
with `options`, `null` at the correct index) that:
- names the fault ("you counted each order once...", "that is a Type
  II error..."),
- states why the option fails,
- where useful, points at the discriminating check.

Forbidden: "This is incorrect", "Try again", restating the question,
or a diagnosis identical to the explanation. A diagnosis that cannot
be distinguished from the explanation is a defect.

## Rule 3 -- plausible but not equiprobable

A distractor must survive a careless glance (same units, same
magnitude, same notation family as the correct answer) but must fail
careful reasoning. Two disqualifiers:
- Joke/bob options ("None of the above", "Cannot be determined" when
  the data fully determine it) are allowed only when the question is
  genuinely underdetermined.
- A distractor that is also true (but less precise than the keyed
  answer) is a defect -- either sharpen the key or falsify the
  distractor.

## Rule 4 -- no accidental keys

A distractor must not be defensibly correct. Common causes: two
options both satisfying the stated conditions, an answer correct under
a reading the stem did not exclude, or a numeric distractor equal to
the key after rounding. Check by attempting to justify each wrong
option; if you can build a serious justification, fix the stem or the
option.

## Rule 5 -- numeric distractors come from the fault, not the rng

For computational questions, generate distractors by executing the
named faults (wrong formula, dropped factor, unit slip, order-of-
magnitude slip). Distance from the key should track how deep the fault
is: the most tempting distractor is the one produced by the most
common fault.

## Rule 6 -- distractors are parallel in form

All options share grammatical form, unit, and notation family. Mixed
forms ("6", "about 6 metres", "6 m/s if A is doubled") leak the key by
style.

## Rule 7 -- option order has no positional bias

The keyed answer's position across a fixture should be roughly uniform
over A/B/C/D (flag any fixture where one letter exceeds 40%). Within a
question, do not always put the longest, most qualified option last.

## Rule 8 -- diagnosis is not a second explanation

The explanation (shown for correct answers and as fallback) argues the
key. The diagnosis (shown for a wrong pick) addresses the picked
fault. Both are required content; they are different content.

## Anti-patterns

1. **Padding options** -- adding "All of the above" to reach four.
2. **Negative stems without negation markers** -- "Which is NOT..."
   with a key that reads like the others; allowed only with the NOT
   capitalised.
3. **Conjoined distractors** -- an option that is half-true ("correct
   value, wrong units") reads as a trick; separate the faults.
4. **Diagnosis-free conversions** -- converting a page to fixture
   format without authoring diagnoses; conversion and diagnosis
   authoring ship together.
5. **Uniform key position** -- C-heavy fixtures train position guessers.

## Validation

`scripts/generate-practice-mdx.js` mechanically enforces: diagnoses
aligned with options, non-empty strings at wrong indexes, `null` only
at the correct index. Judgment rules (this file) are checked by the
review checklist pass.
