---
title: "B1: Kinematics - Describing Motion Before Explaining It"
description: "The precise language of motion: position, velocity, and acceleration as limits of measured ratios, the slope-area duality of graphs, constant-acceleration equations derived rather than memorised, and why kinematics deliberately refuses to explain."
date: 2026-11-28T00:00:00+00:00
tags:
  - physics
  - course
  - stage-b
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
    {"name": "Stage B", "url": "https://physics.wyattau.com/course/"},
    {"name": "B1: Kinematics", "url": "https://physics.wyattau.com/course/b1-kinematics/"}
  ]
}
</script>

**Recall prompts.** Before reading: How is instantaneous velocity defined
from measured positions? What does the area under a velocity-time graph
represent? Does a body turning a corner at constant speed accelerate?
Failure to answer is the signal to read closely.

**The Defect.** Students rush to causes: forces, energies, explanations.
Kinematics refuses all of it. Before asking *why* something moves, you
must be able to say precisely *how* it moves, and "how" is a language
with exactly three words: position, velocity, acceleration. The defect
this chapter repairs is the belief that velocity is "distance over
time" and acceleration is "how fast you speed up." Both definitions are
approximations that fail the moment motion varies, and their exact
replacements, limits of ratios, are the load-bearing idea of all
calculus-based physics.

**The One-Line Reveal.** Velocity and acceleration are *defined* as
limits: $\mathbf{v} = \lim_{\Delta t \to 0} \Delta \mathbf{x}/\Delta t$,
and the limit is not a computing trick but the definition itself;
everything else in this chapter is consequences of it.

**History.** The language of motion took two thousand years to get
right. The Merton College calculators of the 1330s, William Heytesbury
among them, stated the mean-speed theorem, that uniformly accelerated
motion covers the same distance as uniform motion at the mean speed,
in words, without equations; Nicole Oresme drew velocity as the height
of a geometric figure around 1350, inventing the velocity-time graph
three centuries before coordinates were standard. Galileo's inclined-
plane experiments (1638) then showed that falling bodies *are* uniformly
accelerated, matching the definition to the world. The differential
calculus of Newton and Leibniz (1660s-1680s) finally made "instantaneous
velocity" computable: the limit language this chapter uses is their
machine, built to answer exactly this question.

## 1. Three Words and Two Graph Dualities

Position $\mathbf{x}(t)$ is where; velocity is the limit of position
change per time; acceleration is the limit of velocity change per time.
In one dimension:

$$
v(t) = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t}, \qquad
a(t) = \frac{dv}{dt}
$$

The graph dualities fall out of these definitions by unit analysis.
Velocity is $[L]/[T]$, so velocity times a time interval is a length:
the **area under the velocity-time curve is displacement**. Acceleration
is $[L]/[T]^2$, so its slope times... rather, velocity's slope is
$[L]/[T]^2$: **the slope of the velocity-time graph is acceleration**.
Each graph encodes its neighbour by differentiation one way and
integration the other, and reading graphs is reading the calculus
directly.

One distinction the language forces: **speed** is the magnitude
$|\mathbf{v}|$, **velocity** the arrow. A car lapping a roundabout at a
steady $30\,\text{km/h}$ has constant speed and constant velocity
magnitude but *changing velocity*, since its direction turns. Chapter B5
turns that observation into an acceleration formula; here it only
needs to be visible: direction changes are changes, and changes have
rates.

**Ponder (attempt the descriptions).** A car pulls away from a light,
cruises, then brakes to rest at a junction. Attempt to describe this
one trip three times: as a list of positions, as a velocity story, as
an acceleration story. Then decide: which of the three stories
*explains* the trip?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

None of them. The position list tells you where and when; the velocity
story tells you the rate; the acceleration story tells you how the rate
changed, three brake presses. But "why did the velocity change" is
outside kinematics entirely: that needs forces, the next chapter's
subject. Kinematics is a complete description and a deliberate refusal
to explain, and keeping the boundary sharp is what makes B2's physics
possible: only when description is airtight can a cause be tested
against it.

</div>
</details>

**Ponder (attempt the unit analysis).** Attempt to discover, from units
alone, what the area under a velocity-time graph means and what the
slope of a position-time graph means: the units are the only clue you
need.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Area: $[L]/[T]$ multiplied by $[T]$ gives $[L]$, a displacement.
Slope: $[L]$ divided by $[T]$ gives $[L]/[T]$, a velocity. Unit
analysis cannot tell you these are *true* (that takes the limit
definition), but it tells you what to test, and they pass: the graph
dualities are unit-analysis predictions confirmed by the calculus.

</div>
</details>

:::note[Quick check]

1. (E) Define instantaneous velocity as a limit, and explain why
   "distance over time" is only an average.
2. (E) A position-time graph is a straight line with slope
   $5\,\text{m/s}$. Describe the motion fully in words.
3. (M) Compute, for $x(t) = 6t - t^2$ (metres, seconds): the velocity and
   acceleration functions, the instant the particle turns around, and
   the position where it turns.
4. (M) Distinguish speed from velocity with one example where speed is
   constant and velocity is not.
5. (M) A braking car's velocity-time graph runs straight from
   $20\,\text{m/s}$ to zero in $5\,\text{s}$. Compute the
   acceleration and the braking distance, stating which graph reading
   gives which.
6. (M) Trap: "acceleration means speeding up." Decide what acceleration
   actually measures, and give a case of acceleration at constant speed.
7. (H) A stone and a feather fall together in vacuum. Decide whether they
   share position, velocity, and acceleration functions, and what
   Galileo's inclined planes established about the *shape* of fall.
8. (H) Derive the braking-distance rule: doubling the speed quadruples the
   stopping distance, from $d = v^2/(2\mu g)$.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $v = \lim_{\Delta t \to 0} \Delta x/\Delta t$; distance
over time is the *average* over the interval, which blurs every stop
and sprint inside it. The tempting shortcut is dividing total distance by total time and calling it the velocity at any instant; the error is that the average blurs every stop and sprint, and only the derivative gives the instantaneous value. **2.** Uniform motion at $5\,\text{m/s}$ in the
positive direction: position grows by five metres per second, no
acceleration, velocity constant, acceleration zero. **3.**
$v(t) = 6 - 2t$ and $a(t) = -2\,\text{m/s}^2$; the turn is at
$v = 0$, so $t = 3\,\text{s}$, at $x(3) = 9\,\text{m}$. **4.** The
roundabout car: constant $30\,\text{km/h}$ speed, velocity arrow
continuously turning. **5.** Slope gives acceleration:
$a = (0 - 20)/5 = -4\,\text{m/s}^2$. Area gives distance:
$\tfrac{1}{2} \times 20 \times 5 = 50\,\text{m}$. **6.**
Acceleration measures the *rate of change of the velocity vector*:
direction changes count. The roundabout car accelerates centripetally
at constant speed, and braking is acceleration too (negative, along the
motion). **7.** In vacuum they share all three functions: same
$x(t)$, same $v(t)$, same downward $a = g$. Galileo's planes
established that fall distance grows as $t^2$, uniform acceleration,
independent of mass. **8.** From $v^2 = v_0^2 - 2\mu g d$ with
$v = 0$: $d = v_0^2/(2\mu g)$, quadratic in $v_0$. Doubling the
speed quadruples $d$: the reason a $20\%$ speed cut beats a $20\%$
brake upgrade, and why urban speed limits do more than they advertise.

</div>
</details>

:::

## Worked Example: Reaction Time and the Quadruple Rule

**Problem.** A driver reacts for $0.8\,\text{s}$ before braking,
decelerating at $\mu g = 7\,\text{m/s}^2$. Compare total stopping
distance at $13\,\text{m/s}$ (urban) versus $26\,\text{m/s}$
(rural).

**Solution.** Reaction phase, constant speed:
$d_r = v \times 0.8$, giving $10.4\,\text{m}$ and $20.8\,\text{m}$.
Braking phase: $d_b = v^2/(2 \times 7)$, giving $12.1\,\text{m}$ and
$48.3\,\text{m}$. Totals: $22.5\,\text{m}$ urban versus
$69.1\,\text{m}$ rural: tripled speed, tripled-plus braking distance,
because the quadratic part tripled while the linear reaction part only
doubled. Every term's scaling, linear or quadratic, is kinematics
speaking. $\blacksquare$

## Common Pitfalls

- **Explaining during describing.** "Because of the engine" is not a
  kinematic statement; keep the description pure and the causes for B2.
- **Reading velocity graphs as position graphs.** The slope-area
  duality is the whole skill: always ask which graph you hold before
  asking what it says.
- **Calling deceleration "no acceleration."** A car braking at
  $-4\,\text{m/s}^2$ is accelerating at $4\,\text{m/s}^2$ in the
  minus direction; zero acceleration is the only absence.
- **Treating the constant-acceleration formulas as the subject.** They
  are consequences of $v = dx/dt$ under one special condition; when
  acceleration varies, the limit definition is the only law.

## Cross-References

- **[A5: Vectors and Coordinate Freedom](/course/a5-vectors-and-coordinate-freedom/)**:
  the arrows this chapter differentiates.
- **[A2: Units and Dimensions](/course/a2-units-and-dimensions/)**: the
  unit analysis behind the graph dualities.
- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: where
  explanation finally begins.
- **[The Course Map](/hub/)**: Stage B's place in the dependency order.
