---
title: "A1: What Physics Asks - Models, Not Truths"
description: "The opening chapter of the physics course: why every law of physics is a model with a domain of validity, how the modelling loop turns questions into predictions, and why Newton was not falsified but delimited."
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
    {"name": "A1: What Physics Asks", "url": "https://physics.wyattau.com/course/a1-models-not-truths/"}
  ]
}
</script>

**Recall prompts.** Before reading, answer from memory: What does it mean
to say a law of physics has a *domain of validity*? Give one example of a
physical model that is knowingly false but still used daily. What are the
four steps of the modelling loop? If you cannot answer these, read on:
that failure to recall is the signal to read carefully rather than skim.

**The Defect.** The popular picture of physics is the discovery of eternal
truths: laws inscribed into reality, each new theory closer to the final
word. This picture cannot survive contact with the discipline's actual
history. Newton's mechanics was not destroyed by Einstein; it was
*delimited*, shown to be the low-speed limit of something larger. Ohm's
law fails in semiconductors, Hooke's law fails past the elastic limit,
Hooke's law fails past the elastic limit, and the ideal gas law fails at
high pressure, yet engineers use all three every day. What physics
actually produces are **models**: precise, testable, corrigible
descriptions that carry their own boundary. The skill this course builds
is knowing the model, its domain, and the direction in which the domain
ends.

**The One-Line Reveal.** Every equation in this course ships with a domain
of validity, and the domain is part of the law: an equation used outside
its domain is not approximately right, it is meaningless.

**History.** Galileo's *Discourses on Two New Sciences* (1638) opened with
a deliberate idealisation, the frictionless inclined plane, a surface that
exists nowhere, in order to isolate what inclined motion *would* be without
friction. His contemporaries objected that no such plane exists; Galileo's
reply founded the method: the model isolates a cause so its consequences
can be measured against reality later. The philosophical anchor is more
recent: statistician George Box's 1978 aphorism, "all models are wrong,
some are useful," states the discipline's operating condition. Laplace's
1814 demon, a mind that knows every position and velocity and thus sees
all of past and future, remains the naive ideal this chapter retires:
quantum mechanics and chaos each removed a pillar of it within a century.

## 1. The Modelling Loop

Physics proceeds by a loop, run over and over at every scale of the
discipline:

1. **Observe** a phenomenon and pose it as a question with numbers in it.
2. **Model**: invent a precise description, most often mathematical,
   whose parts are defined sharply enough to be wrong.
3. **Predict**: work out what the model says for a situation not yet
   measured.
4. **Test**: measure, within stated uncertainty, and compare.
5. **Refine or discard**: keep the model inside its proven domain; extend,
   correct, or abandon it outside.

The loop's honesty lives in step 4's parenthetical: *within stated
uncertainty*. A prediction without an error bar cannot fail, so it cannot
test anything. Chapter A3 gives uncertainty its own machinery; here we
only insist on its existence.

What makes a model *good* is not truth but four operational virtues: it
**predicts** (produces numbers for new situations), it is **falsifiable**
(there exists a measurement that would break it), it states its **domain**
(the regime where it has survived testing), and it is **corrigible** (it
can be extended by adding effects rather than rewritten from scratch).
The ideal pendulum predicts a period of $T = 2\pi\sqrt{L/g}$ and is
falsifiable: hang a one-metre pendulum at five degrees and time it. The
measured value agrees to better than one part in a thousand *at that
amplitude*, and the model's domain boundary, small angles, is part of the
law.

## 2. Why Idealisation Is Not Cheating

The frictionless plane is not a sloppy description of a real plane: it is
a different object, defined to isolate one cause. Physics studies causes
by isolating them, the way a chemist isolates an element. The real plane
with friction is then studied by *adding* the friction model on top, and
the additivity of the models is a testable claim about nature.

The joke "assume a spherical cow" becomes precise here: a cow is
spherical enough when every length scale in the question dwarfs the
cow's deviations from sphericity. Estimating the power a cow radiates as
heat, a sphere of water of the same mass is an excellent model. Estimating
how a cow leaps over a fence, it is worthless. Model choice is a function
of the question, and saying so is a technical skill, chapter A4's whole
subject.

## 3. Model Succession: Newton and Einstein

The most instructive event in physics is the replacement of Newtonian
mechanics by special relativity (1905) and general relativity (1915).
Naive history says Einstein proved Newton wrong. The actual relation is
a *domain handover*: for relative speeds $v$ far below $c$,
relativistic mechanics reduces to Newton's, with corrections of order
$(v/c)^2$. At $v = 30\,000\,\text{m/s}$, Earth's orbital speed, the
correction factor is one part in $10^8$: Newton's model does not fail,
it stops being the exact story at speeds where $(v/c)^2$ stops being
negligible, and special relativity takes over the ledger.

This is the pattern for every model succession in physics: the old model
survives as the limit of the new one inside a stated domain. It is why
physicists still teach Newton, why NASA still uses Newton for most of
trajectory work, and why "theory X was disproved" is almost never the
right sentence. The right sentence is "theory X's domain was measured."

**Ponder (attempt the boundary).** Newton's second law,
$\mathbf{F} = m\mathbf{a}$, is the most used equation in this course.
Attempt to list the regimes where it fails, and for each, name the theory
that takes over. Then attempt the harder question: what does this list do
to the sentence "Newton's laws are true"?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

It fails at speeds near $c$ (special relativity takes over), at sizes
near atomic scales (quantum mechanics), and near gravitationally extreme
fields (general relativity). The list does not make Newton's laws false;
it makes them a *limit*, the low-speed, macroscopic, weak-field domain of
a larger structure. "True" is the wrong adjective for a model: the right
adjectives are *tested* and *delimited*. The interesting residue: inside
its domain, the model is not approximately correct but exactly as correct
as its terms allow, which is why bridges stand.

</div>
</details>

**Ponder (attempt the map).** A map is not the territory: it is smaller,
flatter, and omits nearly everything. Attempt to say what a map must
preserve about the territory to still work, and then what a physics model
must preserve about nature by the same criterion.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A map works because it preserves the *structure of relations*: which
roads connect which towns, in what proportion, not the substance of the
roads. A model works by the same criterion: it preserves the relational
structure of the phenomenon, mass to acceleration, charge to field,
temperature to heat flow, while discarding substance. This is why
electrical circuits can be simulated by hydraulics and why the same
equation describes a pendulum and an LC circuit: same structure, same
model, different territory.

</div>
</details>

:::note[Quick check]

1. (E) State the modelling loop's five steps in order, and say which step
   carries the honesty of the whole enterprise.
2. (E) Give the four operational virtues of a good model.
3. (M) A model predicts a length as $4.0 \pm 0.1\,\text{cm}$ and measurement
   gives $4.5\,\text{cm}$. Decide whether the model is challenged, and
   what would have to happen repeatedly for the model to fail.
4. (M) Justify why the frictionless plane, an object that does not exist,
   counts as progress rather than evasion: name the cause it isolates and
   the measurement that tests the upgraded model.
5. (M) Decide, for two cases (heat-loss per cow; cow-jumping-over-fence),
   whether the spherical-cow model is acceptable, and state the criterion
   your decisions used.
6. (H) At Earth's orbital speed, the relativistic correction to Newton is
   about one part in $10^8$. Decide whether this fact makes Newton's
   mechanics true, false, or neither, and justify the adjective.
7. (M) Identify the two twentieth-century theories that each broke a
   pillar of Laplace's demon's claim, and state which pillar each broke.
8. (H) Rewrite the sentence "theory X was disproved" as the more
   informative version careful physics uses, and justify the replacement
   on three counts.

<details class="wn-spoiler">
<summary>Nudges (slots 6 and 8)</summary>
<div class="wn-spoiler-body">

Slot 6: the adjectives that apply are neither "true" nor "false"; ask
what a passing measurement actually grants a model.

Slot 8: the replacement should say where the theory works, where it
fails, and which theory takes over.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Observe, model, predict, test, refine or discard. The honesty
lives in *test*: the comparison with stated uncertainty is where the
model can fail, and a thing that cannot fail cannot teach. **2.**
Predictive, falsifiable, domain-stated, corrigible: it predicts new
numbers, it can be broken by some measurement, it states where it has
survived, and it can be extended by adding effects. **3.** A single
$0.5\,\text{cm}$ gap against a stated $\pm 0.1\,\text{cm}$ bar
challenges but does not fail the model: repeated gaps of that size,
outside the stated uncertainty, across independent measurements, is what
failure looks like. One trial is noise until it becomes a pattern.
**4.** The frictionless plane isolates one cause, gravity's effect on
incline motion, so its consequences can be computed and later measured
against real planes with the friction model added on top: isolation is
how causes are studied, in physics as in chemistry. **5.** When every
length scale in the question is large compared with the cow's deviations
from sphericity: heat-loss per cow, yes; cow-jumping-over-fence, no.
**6.** Neither; the tempting moves are the two wrong adjectives. The one-part-in-$10^8$ agreement makes Newton's mechanics
a *tested, delimited model*, the low-speed limit of relativity: the
adjectives that apply are tested and delimited, and the domain, not
truth, is what physics tracks. **7.** Quantum mechanics broke
determinacy of measurement outcomes, and chaos theory broke long-horizon
predictability from finite-precision data: perfect knowledge of position
and velocity is also no longer the right description of nature at small
scales. **8.** "Theory X's domain of validity was measured." It is more
informative because it states where the theory still works, where it
fails, and which theory takes over, three facts the word "disproved"
throws away.

</div>
</details>

:::

## Worked Example: The Pendulum's Model Ladder

**Problem.** A pendulum of length $L = 1.000\,\text{m}$ swings at small
amplitude. Its period by the ideal model is
$T = 2\pi\sqrt{L/g} = 2.006\,\text{s}$ with $g = 9.81\,\text{m/s}^2$.
The measured period at $5^\circ$ amplitude is $2.0065\,\text{s}$, and at
$45^\circ$ it is $2.153\,\text{s}$. Decide whether the ideal model fails,
and what the model ladder's next rung is.

**Solution.** At $5^\circ$ the measured deviation is
$0.0005\,\text{s}$ in $2.006\,\text{s}$, about one part in four
thousand: the ideal model holds inside its small-angle domain, and the
residual is the *next* effect (finite amplitude). The large-amplitude
correction is
$T = T_0\left[1 + \tfrac{1}{16}\theta_0^2 + \cdots\right]$ with
$\theta_0$ in radians: $\theta_0 = 45^\circ = 0.785\,\text{rad}$
predicts $T = T_0(1 + 0.0385) = 2.083\,\text{s}$, close to the measured
$2.153\,\text{s}$, with the remaining $3\%$ carried by the next terms
and by air drag. The ladder holds: each rung names its domain, and the
residuals point to the next rung. $\blacksquare$

## Common Pitfalls

- **Reading laws as truths.** "The law of gravity" carries a domain;
  writing the law without its domain commits the map-territory confusion
  this chapter exists to prevent.
- **Using an equation outside its domain and calling the answer
  approximately right.** Outside the domain an equation is not
  approximately right; it answers a question the theory was never
  built to ask.
- **Treating idealisations as dishonest.** The idealisation is the
  isolation of a cause. The dishonesty would be forgetting to add the
  neglected effects back when the question changes.
- **Confusing precision with correctness.** A model can output twelve
  decimal places and still answer the wrong question; precision is a
  property of the calculation, correctness a property of the domain.

## Cross-References

- **[A2: Units, Dimensions, and Dimensional Analysis](/course/a2-units-and-dimensions/)**:
  the next chapter turns the modelling loop's "precise" requirement into
  an actual tool.
- **[A3: Uncertainty](/course/a3-uncertainty/)**: the machinery behind
  "within stated uncertainty".
- **[The Course Map](/hub/)**: where this chapter sits in Stage A.
- **[Before You Begin](/before-you-begin/)**: the mathematics this course
  assumes.
