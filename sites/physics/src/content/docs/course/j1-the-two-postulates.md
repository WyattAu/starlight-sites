---
title: "J1: The Two Postulates and What They Cost"
description: "The 1905 paper from a patent clerk with no aether and no citations: the relativity principle, the constancy of light speed, the relativity of simultaneity that follows from them, and the Michelson-Morley null that physics spent eighteen years explaining."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-j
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
    {"name": "Stage J", "url": "https://physics.wyattau.com/course/"},
    {"name": "J1: The Two Postulates", "url": "https://physics.wyattau.com/course/j1-the-two-postulates/"}
  ]
}
</script>

**Recall prompts.** Before reading: are two events simultaneous for
everyone? What is the speed of light for a passenger chasing a light
beam? What did the Michelson-Morley experiment fail to find? Failure
to answer is the signal to read closely.

**The Defect.** Special relativity is introduced as a list of
paradoxes, twins and shrinking rulers, with the two postulates
mentioned once and the derivation never run. Running it is the whole
point: from (1) the laws of physics are identical in all inertial
frames and (2) light's speed is the same in all inertial frames,
follows the relativity of *simultaneity*, which is the price of the
second postulate and the root of every effect that follows. The
historical defect: the aether's failure (Michelson-Morley 1887) was
patched for eighteen years with ad-hoc contraction before Einstein
removed the cause, and the removal cost physics the notion that
"simultaneous" is a fact of nature.

**The One-Line Reveal.** Hold both postulates and "at the same time"
becomes frame-dependent: two flashes that strike a moving train's
ends together for one observer strike separately for another, and no
experiment inside a closed laboratory can say who is really moving.

**History.** The aether, light's assumed medium, faced its crisis
in Michelson and Morley's 1887 interferometer: Earth's motion
through the aether should change light's round-trip times by parts
per hundred million, and the fringes did not shift. FitzGerald
(1889) and Lorentz (1892) proposed that motion through the aether
*contracts* matter along its motion, ad hoc but numerically exact;
Lorentz's 1904 transformations made the mathematics complete, and
Poincaré named the principle and nearly read its meaning. The paper
that reorganized everything came from outside physics entirely:
Albert Einstein, a 26-year-old technical expert third class at the
Bern patent office, published "Zur Elektrodynamik bewegter Körper"
in 1905 with no aether, no Michelson citation, no academic
affiliation, and no references beyond a nod to friends. Hermann
Minkowski, Einstein's old Zurich professor, recast the result in
1908 as geometry: "space by itself and time by itself are doomed to
fade away into mere shadows, and only a kind of union of the two
will preserve an independent reality."

## 1. The Postulates, and the Cost

**Postulate 1.** The laws of physics are the same in every inertial
frame: no experiment inside a closed lab reveals absolute motion
(Galileo's ship, extended to electromagnetism).

**Postulate 2.** Light travels at $c$ in every inertial frame,
regardless of the source's or observer's motion: no adding of
speeds, no medium to define rest.

Postulate 2 is the audacity: Galilean velocity addition says a
passenger chasing a light beam gains on it, and the postulate
refuses. The cost is immediate. Consider Einstein's train: two
lightning strikes hit the train's front and rear; the observer on
the embankment, equidistant when the strikes land, sees them
simultaneously. The train's midpoint observer *moves toward the
front flash's light and away from the rear's*, so the front flash
arrives first, and the train observer concludes: front strike first.
Both are right: simultaneity is not a fact about the events but
about the frame, and the relativity of simultaneity is the price
the postulates exact.

## 2. The Lorentz Transformations

The transformations that respect both postulates (Lorentz 1904,
Einstein 1905, derived independently) replace Galileo's
$x' = x - vt$:

$$
x' = \gamma(x - vt), \qquad t' = \gamma\left(t - \frac{vx}{c^2}\right),
\qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}
$$

The $t$-mixing term is the relativity of simultaneity in equation
form: whether two distant events share a $t'$ depends on their
separation $x$. At everyday speeds $\gamma \approx 1$ and Newton
returns exactly; the transforms' low-speed limit is Galileo's, which
is why three centuries of mechanics never noticed. Minkowski's
reading: the transformations are *rotations* in a four-dimensional
spacetime with metric $c^2t^2 - x^2$, and the invariant quantity is
the spacetime interval, not the time or the length separately.

**Ponder (attempt the train).** Attempt the simultaneity derivation
quantitatively: a train moving at $v$, flashes emitted together at
its midpoint (train frame), mirrors at both ends equidistant. Show
that the train frame's simultaneous arrivals are, in the ground
frame, rear-first, and compute the time gap for $v = 0.6c$ and car
length $20\,\text{m}$.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In the train frame both mirrors sit $10\,\text{m}$ from the emitter
and the flashes arrive together at $t = 10/c$. In the ground frame
the rear mirror *approaches* the light while the front *recedes*:
the rear arrival takes $10/(c + v)$ and the front takes $10/(c -
v)$ in train-length units, a gap of $10\left(\frac{1}{c-v} -
\frac{1}{c+v}\right) = \frac{20v}{c^2 - v^2}$ seconds. At $v =
0.6c$: gap $= 20 \times 0.6c/(c^2(1 - 0.36)) = 12/(0.64c) \approx
62\,\text{ns}$, about $19\,\text{m}$ of light travel: the rear
flash lands first by a margin no measurement inside either frame
can dispute. Neither observer is wrong; "simultaneous" was never
frame-free.

</div>
</details>

**Ponder (attempt the aether's funeral).** Attempt to save the
aether with the contraction patch: what does the Michelson-Morley
null demand, what does the patch explain and what does it leave
unexplained, and what does Einstein's removal buy?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The null demands that the parallel and perpendicular arms' round-
trip times match despite Earth's motion; the contraction patch
makes them match by shrinking the parallel arm exactly as needed.
But the patch says nothing about *why* matter contracts, does
nothing for moving sources, and needs a second patch (local time)
for every new effect, patches all the way down. Einstein's removal
keeps the transforms, drops the cause: no medium, no absolute rest,
light's speed from the postulate alone, and the contraction
*derives* rather than assumes (J2). The buy is economy: one
principle replacing a family of patches, and every paradox resolving
rather than accumulating.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) (E) State both postulates, and which one contradicts Galilean speed
   addition.
2. (E) A passenger moving at $0.9c$ chases a light beam. Compute the
   light's speed in the passenger's frame, and what Galileo would
   have said.
3. (M) Derive the time gap in the train's simultaneous-arrival case, and
   its sign convention.
4. (M) Compute $\gamma$ at $0.6c$, $0.99c$, and everyday $30\,\text{m/s}$,
   and state where Newton's mechanics lives.
5. (M) Trap: "relativity says everything is relative." Decide what the
   theory actually holds invariant.
6. (M) State what the Michelson-Morley null result demanded of any
   theory, and how Einstein's answer differed from Lorentz's.
7. (H) The spacetime interval $c^2\Delta t^2 - \Delta x^2$ is invariant.
   Verify it for the two frame descriptions of one event pair under
   a Lorentz transformation, and state what it replaces.
8. (H) Synthesise with B2 and H4: state which frames the first postulate
   protects (inertial only), and what H4's constancy of $c$ supplied
   to the second.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the spacetime interval is invariant; the speed c is invariant; proper times and lengths are invariant. Slot 8: the light clock's diagonal demands a signal speed that is constant in every frame.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Same laws in all inertial frames; light's speed is $c$ in all
inertial frames regardless of source or observer motion. The second
breaks Galilean addition ($c' = c - v$ fails). The tempting shortcut is keeping absolute simultaneity and adjusting only light speed; the error is that the postulates together force relativity of simultaneity, and keeping both old intuitions breaks the second postulate.
**2.** Still $c$: the postulate forbids catching up; Galileo would
have said $0.1c$. Every measurement agrees with Einstein, which is
why police radar works and why chasing light is futile.
**3.** $\Delta t = 2Lv/(c^2 - v^2)$ with $L$ the half-length, rear
first (the rear mirror approaches the light); the sign flips if the
train moves the other way, which is the relativity: neither ordering
is privileged.
**4.** $\gamma(0.6c) = 1/\sqrt{0.64} = 1.25$; $\gamma(0.99c) =
1/\sqrt{1 - 0.9801} \approx 7.09$; $\gamma(30\,\text{m/s}) =
1/(2\sqrt{5\times10^{-18}}) \approx 1 + 5\times10^{-18}$: Newton is
the $\gamma \to 1$ limit, alive and well below jet speeds.
**5.** The theory holds the spacetime interval, the speed $c$, the
laws' form, and proper quantities (a clock's own elapsed time, an
object's own length) invariant: *some* things are absolute, and the
theory says precisely which.
**6.** The null demanded that light's speed not depend on Earth's
motion through any medium. Lorentz kept the medium and patched
matter; Einstein dropped the medium and kept the speed: same
transformations, radically different ontology.
**7.** Apply $x' = \gamma(x - vt)$, $t' = \gamma(t - vx/c^2)$ to
$(c\Delta t, \Delta x)$: expanding gives
$c^2\Delta t'^2 - \Delta x'^2 = c^2\Delta t^2 - \Delta x^2$
identically, the cross terms cancelling. The invariant interval
replaces separate absolute time and length: Minkowski's union.
**8.** The first postulate protects inertial frames only; a rocket
burning or a carousel rider (B5's fictitious forces) lives outside
it, which is why gravity (an accelerating frame, B5's equivalence
foreshadow) needed general relativity. H4's synthesis already
implied the constancy: Maxwell's $c = 1/\sqrt{\varepsilon_0\mu_0}$
named no frame, and the second postulate takes that seriously.

</div>
</details>

The trap is assuming the naive reading suffices: The naive reading is the trap: the mistake is assuming the obvious answer survives scrutiny.
:::

## Worked Example: The Light Clock Preview

**Problem.** A clock consists of two mirrors separated by $d$, with
a light pulse bouncing between them: each bounce pair is one tick.
The clock flies past you at $v$. Show that its ticks lengthen by the
factor $\gamma$, and compute the stretch at $v = 0.6c$.

**Solution.** In the clock's own frame, one tick (up and down) takes
$\Delta t_0 = 2d/c$, the *proper time*. In your frame the clock
moves, so the light travels a diagonal whose length per leg is
$\sqrt{d^2 + (v\,t_\text{leg})^2}$, still at speed $c$:

$$
\frac{2\sqrt{d^2 + (v\Delta t/2)^2}}{c} = \Delta t
\quad\Longrightarrow\quad
\Delta t = \frac{2d/c}{\sqrt{1 - v^2/c^2}} = \gamma\,\Delta t_0
$$

At $v = 0.6c$, $\gamma = 1.25$: the moving clock ticks $25\%$ slow,
and ten seconds aboard become $12.5$ seconds on your clock. Nothing
is wrong with the moving clock; the geometry of a constant-speed
signal in a moving frame demands the diagonal, and time
dilation is that diagonal's arithmetic, derived rather than
declared. J2 pushes the same transforms through length, energy, and
the twin. $\blacksquare$

## Common Pitfalls

- **"Everything is relative."** The theory's genius is naming what is
  *invariant*: the interval, $c$, proper times and lengths. The
  relativity applies to simultaneity, lengths, and clock rates as
  measured across frames.
- **Reading the postulates as assumptions in need of proof.** They
  are the axioms; the derivations are the proofs, and the
  century of experiments since (particle lifetimes, GPS clocks,
  muon flights) is the audit.
- **Blending relativity with the aether.** No medium, no rest frame,
  no wind: the transformations stand on the postulates alone, which
  is why they survived the aether's death intact.
- **Forgetting the low-speed limit.** Newton's mechanics is not
  wrong; it is the $\gamma \to 1$ case, and its three centuries of
  success are why the deviation was so hard to see.

## Cross-References

- **[H4: Maxwell's Synthesis](/course/h4-maxwells-synthesis/)**: the
  constant $c$ the second postulate elevates.
- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: the
  inertial frames the first postulate protects.
- **[J2: Time Dilation](/course/j2-time-dilation-and-length-contraction/)**:
  the effects this chapter's transforms contain.
- **[J4: Spacetime Diagrams](/course/j4-spacetime-diagrams-and-causality/)**:
  Minkowski's geometry, drawn.
