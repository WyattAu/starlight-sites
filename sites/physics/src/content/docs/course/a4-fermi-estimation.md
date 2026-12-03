---
title: "A4: Estimation - The Fermi Method"
description: "How to answer unanswerable-sounding questions to the right order of magnitude: Fermi's piano tuners, decomposition into measurable pieces, geometric-mean reasoning, and the art of being wrong by less than ten."
date: 2026-11-28T00:00:00+00:00
tags:
  - physics
  - course
  - stage-a
categories:
  - course
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"name": "Home", "url": "https://physics.wyattau.com"},
    {"name": "The Course", "url": "https://physics.wyattau.com/course"},
    {"name": "Stage A", "url": "https://physics.wyattau.com/course/"},
    {"name": "A4: The Fermi Method", "url": "https://physics.wyattau.com/course/a4-fermi-estimation/"}
  ]
}
</script>

**Recall prompts.** Before reading: What is a Fermi estimate? Why can
estimates built from several wild guesses land within a factor of a few
of the truth? What is the geometric mean of 1 and 10? Failure to answer
is the signal to read closely.

**The Defect.** Faced with a question like "how many piano tuners work
in Chicago?", the untrained mind answers "no idea, there is no way to
know." This treats the question as all-or-nothing: either you know the
answer or you know nothing. The trained mind decomposes: the answer is
a product of several factors, each individually guessable within a
factor of ten, and the *product* of such guesses is constrained far
more tightly than any one of them. Being wrong by a factor of ten in
every ingredient can still land the total within a factor of a few.
Enrico Fermi built this reflex into a generation of physicists at
Chicago, and the first atomic bomb's yield was famously estimated at
Trinity by dropping scraps of paper in the blast wave: ten kilotons,
against instruments reading about twenty, order-of-magnitude correct
from paper scraps.

**The One-Line Reveal.** Split the unanswerable question into factors
you can guess within a factor of ten, multiply, and the errors in
percentage terms average out: over- and under-guesses partially cancel,
and the answer lands within an order of magnitude, which is enough to
decide almost everything.

**History.** The method's name honours Enrico Fermi, whose Chicago
problems ("how many piano tuners in Chicago?") trained students to
estimate before they could calculate. The tradition's older relatives
are Greek: Archimedes' *Sand Reckoner* (third century BC) estimated the
number of sand grains needed to fill the universe, inventing a
positional number system large enough to write the answer. The method's
most consequential hours were 2 July 1945 at Trinity site, Fermi at
ten thousand yards dropping paper scraps before, during, and after the
shock wave's passage, pacing the displacement, and converting by
hand to yield. The report of that estimate sits in the Trinity archive
beside the instrument records: estimation and measurement, meeting at
ten kilotons.

## 1. The Method: Decompose, Bound, Multiply

A Fermi estimate has three moves:

1. **Decompose** the question into factors whose values you can bound:
   each factor from experience, a definition, or a single remembered
   datum.
2. **Bound** each factor within a factor of ten: not "unknown," but
   "between this and ten times this."
3. **Multiply**, keeping track only of powers of ten, and round the
   result honestly to one significant figure.

Why the third move works: if each factor carries an independent error
of a factor of ten, the product of four factors has expected error of
about $10^{\sqrt{4} \times \text{(spread)}}$, substantially better
than the naive product of the individual worst cases, because
over-estimates and under-estimates partially cancel, and in percentage
terms the small factors' errors barely register. A1's map-territory
rule applies: the estimate keeps the *scale structure* of the answer
and discards everything else, and for most decisions the scale is the
decision.

The canonical worked problem, in compressed form: piano tuners in
Chicago. Population $\sim 3 \times 10^6$; households $\sim 10^6$;
fraction owning pianos $\sim 1/10$, so $10^5$ pianos; tuning per year
$\sim 1$ each, so $10^5$ tunings per year; a tuner handles
$\sim 4\,\text{tunings/day} \times 250\,\text{days} \approx 10^3$
per year. Result: $\sim 100$ tuners. The Chicago directory, when
Fermi's students checked, listed a few dozen to a hundred: the estimate
survived contact with the telephone book.

## 2. Estimation as a Physical Instrument

The method is not a party trick: it is how physics is done *before* the
equipment arrives, and how you notice that a result is broken. Three
uses:

- **Sanity checking**: any calculation whose answer fails an order-of-
  magnitude sense check has an error somewhere, whatever the arithmetic
  says. The derived orbital period of a geostationary satellite should
  be *about a day*: if your algebra says an hour, re-derive before you
  believe.
- **Feasibility**: is the project's energy budget megajoules or
  terajoules? The difference decides funding, not decimal places.
- **Back-of-envelope physics**: Fermi's paper scraps at Trinity, or the
  estimate that a human body of $70\,\text{kg}$ contains roughly
  $7 \times 10^{27}$ atoms ($70\,\text{kg}/(12\,\text{amu}
  \times 1.66 \times 10^{-27}\,\text{kg}) \approx 3.5 \times
  10^{27}$ carbons and companions), a number every biologist can use
  and no one can measure directly.

**Ponder (attempt the decomposition).** "How many breaths does a human
take in a lifetime?" Attempt the estimate yourself: decompose into
factors, bound each within a factor of ten, and carry only powers of
ten. Then decide what your answer's honest uncertainty is.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Breathing rate $\sim 15/\text{minute}$ at rest; minutes per day
$\sim 1.4 \times 10^3$; days per year $\sim 365$; lifespan
$\sim 80$ years. Product: $15 \times 1.4 \times 10^3 \times 365
\times 80 \approx 6 \times 10^8$: about a billion breaths, honestly
"a few $\times 10^8$" since sleep breathing is slower and exercise
faster. The answer's honest form is one significant figure: the
question decides nothing that needs the second digit, and claiming one
would be the false precision of Chapter A3.

</div>
</details>

**Ponder (attempt the audit).** Your Fermi answer for a factory's
energy use is $10^8\,\text{kWh/year}$ and the plant's own figure is
$3 \times 10^7\,\text{kWh/year}$. Attempt the audit: is this
agreement or failure, and which single factor was most likely
over-guessed?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

This is agreement: the two figures share an order of magnitude, and a
factor of three in a one-significant-figure estimate is inside the
method's tolerance. The audit question is which factor carried the
slack: in this plant, the utilisation guess, "running flat out all year"
against the reality of idle shifts and weekends. The correction habit:
check which factor a factor-of-three revision would fix, and remember
it next time. Estimates improve by audited factors, not by luck.

</div>
</details>

:::note[Quick check]

1. (E) State the three moves of a Fermi estimate, and the honesty rule for
   the final answer's digits.
2. (E) Why can four factors, each guessed within a factor of ten, produce a
   product within a factor of a few of the truth?
3. (M) Estimate the number of piano tuners in your own city from its
   population, writing every factor and its bound.
4. (M) Estimate the number of atoms in a $70\,\text{kg}$ human, and state
   which single remembered datum the estimate leans on hardest.
5. (M) Trap: "a Fermi estimate is a guess, so it is worthless next to a
   measurement." Decide what the estimate provides that a single
   measurement of one factor does not, and when the estimate beats a
   bad measurement.
6. (M) Your satellite-period algebra says 1 hour; the sense check says
   about a day. Decide the priority: re-derive, re-measure, or re-check
   the input list, and why the sense check outranks the arithmetic.
7. (H) Fermi's Trinity estimate from paper scraps gave ten kilotons against
   an instrument reading near twenty. Decide what this pair of numbers
   demonstrates about the method, and what it does not.
8. (H) Synthesise with A2 and A3: dimensional analysis constrains the
   form, uncertainty constrains the width. Decide what the Fermi method
   adds when you have neither a formula nor an instrument.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Decompose into guessable factors, bound each within a factor of
ten, multiply keeping powers of ten. The honesty rule: one significant
figure, because the second digit is noise on guesses this coarse. The tempting shortcut is chasing a precise constant instead of bounding the order of magnitude; the error is that Fermi estimates work by exponent arithmetic, and false precision hides the dominant uncertainty.
**2.** In percentage terms the factors' errors partially cancel:
over-guesses and under-guesses average out, and the expected total
error grows with the square root of the number of factors, not with
their number. **3.** Worked chain: population $\to$ households
$\to$ fraction with pianos $\to$ tunings per piano per year $\to$
tunings per tuner per day $\to$ working days. Any city lands between
ten and a few hundred: the decomposition, not the city, sets the
answer's scale. **4.** About $3 \times 10^{27}$ to $7 \times
10^{27}$ atoms, via $70\,\text{kg} \div$ a typical atomic mass of a
few $\times 10^{-26}\,\text{kg}$. The load-bearing datum is the
amu: $1.66 \times 10^{-27}\,\text{kg}$, the one number worth
memorising for estimates. **5.** The estimate provides the *scale* of
the total, which no measurement of one factor supplies: it audits the
whole chain and catches broken inputs. It beats a bad measurement when
the measurement is systematically off, for instance a scale reading in
the wrong units, and the estimate's order agrees with physics rather
than with the mislabelled number. **6.** Re-check the input list
first: a geostationary satellite's period is one day by definition
(one revolution per Earth's rotation), so an hour signals a wrong
altitude, a wrong formula, or a dropped factor of 24. The sense check
outranks arithmetic because it compares against an independent
structural fact, and arithmetic faithfully reproduces whatever input
you fed it. **7.** It demonstrates order-of-magnitude competence:
paper scraps and pacing reached the right decade of kilotons, enough
for the decision at hand. It does not demonstrate precision, and the
factor of two matters at engineering level: the method scopes
problems, instruments finish them. **8.** The Fermi method adds the
scale when neither formula nor instrument exists: dimensional analysis
says what form an answer may take, uncertainty says how wide a
measured answer is, and estimation says how big an unmeasured answer
should be. Together they are the three legs of doing physics before
the laboratory opens.

</div>
</details>

:::

## Worked Example: The Solar Constant From Scratch

**Problem.** Estimate how much solar power crosses each square metre
at Earth's orbit, from two memorised facts: the Sun's surface
temperature $T \approx 5800\,\text{K}$ and Earth-Sun distance
$R = 1.5 \times 10^{11}\,\text{m}$. (You may use the Stefan-Boltzmann
constant $\sigma \approx 5.7 \times 10^{-8}$ and the Sun's radius
$\sim 7 \times 10^8\,\text{m}$.)

**Solution.** The Sun's surface radiates
$P/\text{area} = \sigma T^4 \approx 5.7 \times 10^{-8} \times
(5800)^4 \approx 6.4 \times 10^7\,\text{W/m}^2$. At distance $R$
this spreads over a sphere of area $4\pi R^2$, while it is emitted
from $4\pi r_\text{sun}^2$: the dilution factor is
$(r_\text{sun}/R)^2 = (7 \times 10^8/1.5 \times 10^{11})^2
\approx 2.2 \times 10^{-5}$. Hence the solar constant
$\approx 6.4 \times 10^7 \times 2.2 \times 10^{-5} \approx
1.4 \times 10^3\,\text{W/m}^2$. The accepted value is $1361$:
the estimate lands within a few percent, from two memorised lengths
and one constant. $\blacksquare$

## Common Pitfalls

- **Estimating in one leap.** "Chicago tuners: maybe a thousand" skips
  the decomposition, and a single guess carries a single unexamined
  factor-of-ten error with nothing to cancel it.
- **Keeping two digits in the answer.** $6.2 \times 10^8$ breaths
  claims knowledge the method never had; $6 \times 10^8$, or honestly
  "a few hundred million," is the same claim with its true resolution.
- **Never auditing the factors.** An estimate that disagrees with a
  later measurement by a factor of three is a lesson about one factor,
  and the lesson is free only if you take it.
- **Confusing an order of magnitude with the answer.** Fermi estimates
  decide between designs and expose broken calculations; they do not
  certify tolerances. The instrument finishes what the envelope began.

## Cross-References

- **[A2: Units and Dimensions](/course/a2-units-and-dimensions/)**: the
  dimensional bookkeeping estimates lean on.
- **[A3: Uncertainty](/course/a3-uncertainty/)**: the formal theory of
  the error bars estimates approximate by powers of ten.
- **[A5: Vectors and Coordinate Freedom](/course/a5-vectors-and-coordinate-freedom/)**:
  the last chapter of Stage A.
- **[The Course Map](/hub/)**: Stage A's place in the dependency order.
