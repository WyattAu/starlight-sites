---
title: "A3: Uncertainty - Every Measurement Is a Range"
description: "Why no measurement returns a number: random versus systematic error, significant figures as honesty, uncertainty propagation in quadrature, and the error bar as the load-bearing part of every physical claim."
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
    {"name": "A3: Uncertainty", "url": "https://physics.wyattau.com/course/a3-uncertainty/"}
  ]
}
</script>

**Recall prompts.** Before reading: What is the difference between
random and systematic error? Why do repeated measurements of the same
quantity still differ? What does the rule "add uncertainties in
quadrature" apply to? Failure to answer is the signal to read closely.

**The Defect.** Textbook problems feed you numbers like $g = 9.8$ and
ask for answers like $2.1$, exact to the last digit. Real measurement
never does this. Every measured quantity is a *range*: the lab reports
$g = 9.81 \pm 0.02\,\text{m/s}^2$, and that error bar is not an
apology appended to the number, it is half the information. A
measurement without an uncertainty cannot confirm or refute anything:
A1's modelling loop requires stated uncertainty at the test step, and
this chapter builds the machinery. The defect, stated plainly, is the
belief that a measurement returns a number. It returns a range, and the
range is where the physics lives.

**The One-Line Reveal.** An honest measurement has two numbers, a best
estimate and a width, and every rule in this chapter exists to keep that
width honest as it flows through a calculation.

**History.** The arithmetic of observation was built by astronomers who
lived on repeated measurements: Tycho Brahe's sixteen thousand
observations of stellar and planetary positions (1576-1597) carried
estimated instrument limits, and his assistant Kepler inherited both the
data and its scatter. The theory arrived from the same community: Gauss
developed the method of least squares around 1795 (publishing in 1809,
with Legendre publishing the idea first in 1805, the priority dispute of
the era), giving the bell curve its role as the law of the aggregate.
The nineteenth century turned error analysis into laboratory standard
practice; the modern rulebook is the International Organization for
Standardization's *Guide to the Expression of Uncertainty in
Measurement* (1993), which industrialised what Tycho did by eye and
conscience.

## 1. Random and Systematic: Two Different Animals

**Random error** scatters individual readings around the true value:
the ruler's edge judged to a hair's width each trial, the stopwatch
fired late by a different reflex each time. Random error has a sign that
varies trial to trial, so **repetition shrinks it**: average $N$
independent readings and the scatter of the average falls as
$1/\sqrt{N}$. Ten repetitions halve the scatter; one hundred cut it to
a tenth. The diminishing returns are why labs measure in tens, not
millions.

**Systematic error** shifts every reading the same way: the ruler was
calibrated at $20\,\text{°C}$ and used at $30\,\text{°C}$; the
stopwatch fires systematically late because its human starts on the
click and stops on the crossing. Repetition does nothing to it: a
thousand biased readings average to the same bias. Systematic error is
hunted by a different weapon: **calibration against an independent
standard**, and by measuring the same quantity by two different methods
that could not share the same bias.

The distinction decides what more data buys. A tight cluster of
measurements that all disagree with a reference value is a *precise but
wrong* measurement, systematic-dominated; a wide scatter centred on the
reference is *right on average*, random-dominated. Precision describes
the width of your distribution; accuracy describes its offset from
truth. A1's distinction, and now it has numbers attached.

## 2. Stating and Propagating Uncertainty

An uncertainty $\delta x$ is stated so that roughly two thirds of
repeated measurements land within $x \pm \delta x$ (one standard
deviation). Significant figures are the same idea in notation: writing
$g = 9.81\,\text{m/s}^2$ claims knowledge at the
$0.01\,\text{m/s}^2$ level, and writing $9.810$ claims more than any
school laboratory possesses. The digits you keep are a scientific claim.

When quantities flow through a formula, their uncertainties flow too,
and the rules keep the width honest:

- **Sums and differences add uncertainties directly:**
  $(a \pm \delta a) + (b \pm \delta b) = (a+b) \pm (\delta a + \delta b)$.
- **Products, quotients, and powers add *relative* uncertainties in
  quadrature:**
  $\frac{\delta f}{|f|} = \sqrt{\left(\frac{\delta a}{a}\right)^2 + \left(\frac{\delta b}{b}\right)^2}$,
  and for $f = a^n$ the relative uncertainty is $|n|\,\delta a/|a|$.
- The quadrature (square, add, square-root) rule is the honest
  generalisation of "worst case" for *independent* errors: it says
  that independent random errors partially cancel rather than all
  lining up against you.

Worked once, concretely: $f = a^2$ with
$a = 2.00 \pm 0.03$. The relative uncertainty is
$2 \times 0.03/2.00 = 3\%$, so $f = 4.00 \pm 0.12$. The power rule
doubled the relative width, because the error in $a$ enters twice, once
in each factor. Powers amplify; that is why Chapter A1's model ladder
warns about small denominators.

**Ponder (attempt the trap of averaging).** A student measures $g$ ten
times and reports the average with uncertainty
$\text{scatter}/\sqrt{10}$, a beautifully tight bar. Attempt the
attack: what has this procedure ignored, and what experiment would
expose the oversight?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The $1/\sqrt{N}$ shrink applies to *random* error only. Any systematic
offset, a stopwatch fired late, a length measured to the wrong end of
the bob, survives averaging untouched: the tight bar is precise and
wrong. The exposing experiment: measure $g$ a second way, for instance
by a free-fall timer instead of a pendulum, and watch the two tight
bars fail to overlap. Disagreement between independent methods is the
systematic error's confession, which is why calibration is not optional.

</div>
</details>

**Ponder (attempt the division rule).** You measure a speed as
$v = d/t$ with $d = 10.0 \pm 0.1\,\text{m}$ and
$t = 2.0 \pm 0.1\,\text{s}$. Attempt the propagated uncertainty
yourself before reading, and decide whether the distance or the timing
dominates the answer's width.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Relative uncertainties: $\delta d/d = 1\%$ and $\delta t/t = 5\%$.
Quadrature gives
$\delta v/v = \sqrt{(0.01)^2 + (0.05)^2} \approx 5.1\%$, so
$v = 5.0 \pm 0.25\,\text{m/s}$, call it $5.0 \pm 0.3$. The timing
dominates: its $5\%$ dwarfs the distance's $1\%$, and under quadrature
the smaller term is a rounding correction. The practical lesson is the
design rule: spend your effort on the quantity with the largest relative
uncertainty, because that is where the width lives.

</div>
</details>

:::note[Quick check]

1. (E) State the difference between random and systematic error, and the
   remedy for each.
2. (E) A reading of $L = 21.6\,\text{cm}$ is recorded to the millimetre.
   State the honest uncertainty and explain what the last digit claims.
3. (M) Compute $f = a \cdot b$ with $a = 3.0 \pm 0.1$ and
   $b = 4.00 \pm 0.04$: give $f$ with its propagated width.
4. (M) Why does repeating a measurement 100 times reduce the random scatter
   of the average by only a factor of ten, and what does repetition do
   to a systematic offset?
5. (M) Trap: "the laboratory's value of $g$ is $9.81\,\text{m/s}^2$
   exactly, since it is printed in the textbook." Decide what the
   printed value actually is, and what uncertainty hides in the print.
6. (M) A measured $g = 9.70 \pm 0.03$ from a pendulum disagrees with the
   accepted $9.81 \pm 0.01$. Decide what kind of error this is evidence
   of, and name the two suspects in a pendulum measurement.
7. (H) Apply the power rule: $V = a^3$ with $a = 1.00 \pm 0.01$. Give $V$
   and its width, and state which rule you used and why the factor of
   three appears.
8. (H) Synthesise with A1: the modelling loop's test step compares prediction
   to measurement. Decide what a prediction without an error bar fails
   to do, and what two numbers every honest comparison needs.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Random error scatters with varying sign and shrinks as
$1/\sqrt{N}$ under repetition; systematic error shifts every reading
identically and is immune to repetition, hunted by calibration and
independent methods. The tempting shortcut is averaging the two extreme readings and reporting the mean alone; the mistake is that the spread is data too, and an unquoted uncertainty makes the measurement unusable. **2.** $L = 21.6 \pm 0.05\,\text{cm}$: reading
to the millimetre means the endpoints of the object were each judged to
about half a division, and the final digit claims millimetre knowledge,
nothing finer. **3.** $f = 12.0$ with relative uncertainty
$\sqrt{(0.033)^2 + (0.01)^2} \approx 3.5\%$: $f = 12.0 \pm 0.4$.
**4.** Independent random errors partially cancel in the average, and
$1/\sqrt{100} = 1/10$: the square-root wall of diminishing returns.
Systematic offsets survive every repetition unchanged, which is why the
hundredth measurement is no more honest than the first. **5.** The
printed value is a best estimate with a width, here
$\pm 0.01\,\text{m/s}^2$ at best, and it varies with latitude and
altitude ($9.78$ at the equator, $9.83$ at the poles): the print hides
the bar, and the bar is real. **6.** The bars do not overlap by more
than three widths: evidence of systematic error. The two suspects in a
pendulum: the amplitude correction (large angles lengthen the period,
which depresses the derived $g$) and the length measurement (measuring
to the bob's face rather than its centre). **7.** $V = 1.00 \pm
0.03\,\text{m}^3$ via the power rule: $\delta V/V = 3 \times 0.01/1.00
= 3\%$. The factor of three appears because $a$ enters the formula
three times, each occurrence contributing its own relative error.
**8.** A prediction without an error bar cannot fail, so it cannot test
anything: it is a claim, not a comparison. Every honest comparison needs
the prediction's bar and the measurement's bar, and the conclusion
lives in whether the bars overlap, not whether the central values
match.

</div>
</details>

:::

## Worked Example: Deriving $g$ from a Pendulum, With Its Width

**Problem.** A pendulum of length $L = 1.000 \pm 0.002\,\text{m}$
has measured period $T = 2.01 \pm 0.02\,\text{s}$. From
$g = 4\pi^2 L/T^2$, compute $g$ with its propagated uncertainty, and
identify which measurement to improve first.

**Solution.** Central value:
$g = 4\pi^2 \times 1.000/(2.01)^2 = 9.76\,\text{m/s}^2$. Relative
uncertainties: $\delta L/L = 0.2\%$;
$\delta T/T = 1.0\%$ enters twice, giving $2\%$. Quadrature:
$\delta g/g = \sqrt{(0.2)^2 + (2.0)^2}\,\% \approx 2\%$, so
$g = 9.8 \pm 0.2\,\text{m/s}^2$. The timing dominates utterly: the
length is already five times better than it needs to be. Halving the
period uncertainty halves the answer's width; improving the length
further improves nothing. $\blacksquare$

## Common Pitfalls

- **Reporting a point instead of a range.** A measurement stated without
  an uncertainty is a claim without a warranty: the bar is part of the
  datum.
- **Killing systematic error with repetition.** Averaging shrinks random
  scatter only; a biased instrument biases every average, forever.
- **Adding uncertainties linearly for independent products.** Worst-case
  addition overstates the width; independent errors combine in
  quadrature, and the difference matters when several small errors team
  up.
- **False precision in the write-up.** Carrying eight digits from the
  calculator into the final answer claims knowledge the setup never
  had: round the answer to match the widest input's honesty.

## Cross-References

- **[A1: What Physics Asks](/course/a1-models-not-truths/)**: the test
  step whose honesty this chapter supplies.
- **[A2: Units and Dimensions](/course/a2-units-and-dimensions/)**: the
  type system every number carries before it carries a bar.
- **[A4: The Fermi Method](/course/a4-fermi-estimation/)**: estimation
  works in orders of magnitude, uncertainty's coarsest honest form.
- **[The Course Map](/hub/)**: Stage A's place in the dependency order.
