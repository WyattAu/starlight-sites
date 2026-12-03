---
title: "B5: Circular Motion and the Fictitious Forces"
description: "Why steady circular motion is accelerated motion, the geometric derivation of v-squared-over-r, what the centrifugal force is and is not, the Coriolis deflection of hurricanes, and Einstein's happiest thought about accelerating frames."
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
    {"name": "B5: Circular Motion", "url": "https://physics.wyattau.com/course/b5-circular-motion/"}
  ]
}
</script>

**Recall prompts.** Before reading: Does a body in uniform circular
motion accelerate? What force keeps a car on a flat curve? In which
frame does a centrifugal force exist? Failure to answer is the signal
to read closely.

**The Defect.** Two errors share the circular-motion ground. The first
is the speed trap from B1, hardened into doctrine: "constant speed
means no acceleration," so a body on a circle should coast off
tangentially for free. The second is the fix that makes it worse: a
real-sounding **centrifugal force** that throws bodies outward, cited
as though some partner body pushed. The repair is to see that uniform
circular motion is accelerated motion, acceleration of magnitude
$v^2/r$ pointing at the centre, that the inward acceleration is *demanded
by* real forces (friction, tension, gravity, a wall), and that the
outward push exists only inside the rotating frame, as bookkeeping for
a frame that is itself accelerating.

**The One-Line Reveal.** Steer a velocity arrow around a circle at
constant magnitude and the change in the arrow, $\Delta \mathbf{v}$,
points inward every time: uniform circular motion is acceleration
toward the centre of magnitude $v^2/r$, and *something real* must
supply it.

**History.** The formula's derivation is Christian Huygens's, completed
by 1659 and published within the *Horologium Oscillatorium* (1673),
his clock masterpiece, with Newton deriving the same result
independently in his annus mirabilis 1665-66: the $1/r^2$ pull of the
planets was already on his page, sixteen years before the *Principia*.
The rotating bucket, spinned and watched for the water's concave
surface, entered Newton's 1689 exchange with Leibniz as his argument
for absolute space, the frame where the bucket's hollow is real.
Two and a half centuries later Einstein turned the table: in his
1907 "happiest thought," a person in free fall does not feel their own
weight, so an accelerating frame is locally indistinguishable from a
gravitational one, and the fictitious forces of rotating frames are
cousins of gravity itself, which is the seed general relativity grew
from.

## 1. The Geometric Derivation

Take a body moving at constant speed $v$ on a circle of radius $r$.
Its velocity arrow has constant length $v$ but rotates through an
angle $\Delta\theta = v\Delta t/r$ each interval. Place the old and
new velocity arrows tail to tail: the change $\Delta\mathbf{v}$
closes the triangle, points *inward along the radius* (for small
$\Delta\theta$), and has magnitude $|\Delta\mathbf{v}| = v\,
\Delta\theta$. Divide by $\Delta t$:

$$
a = \frac{|\Delta \mathbf{v}|}{\Delta t} = v\,\frac{\Delta\theta}{\Delta t} = \frac{v^2}{r}
$$

directed toward the centre: **centripetal**, centre-seeking, a
description of direction rather than a new kind of force. The demand it
makes is the physics: something *real* must pull inward, or the body
coasts off along the tangent, its velocity arrow unchanged. The car's
curve is held by friction, the whirled stone by string tension, the
satellite by gravity, the loop-the-loop cart by track and weight
together. Remove the inward supply and the outward path is the tangent,
straight, immediate.

## 2. Rotating Frames and Their Fictitious Forces

A carousel rider at rest *relative to the carousel* is accelerating in
the ground frame: the rail pushes inward, $m v^2/r$ worth. In the
carousel's own rotating frame, the rider sits still, so the frame's
bookkeeping invents an outward force of $m v^2/r$ to balance the rail:
the **centrifugal force**, with no partner body, real only inside the
rotating frame's arithmetic. Two rules decide its use: in an inertial
frame, never draw it; in a rotating frame, draw it and remember you
are solving inside the fiction. The rotating frame's second
invention, the **Coriolis force**, deflects moving objects sideways:
it is why hurricanes spiral counterclockwise in the northern
hemisphere, as north-moving air is deflected east and south-moving air
west, winding the storm. Bathtubs are too small for the deflection to
beat their plumbing; the Coriolis toilet is a myth.

**Ponder (attempt the derivation).** Attempt Huygens's geometric
argument yourself: draw the velocity arrows at two nearby points of the
circle, tail to tail, and construct the change. Where does
$\Delta \mathbf{v}$ point, why does its magnitude grow as
$v\,\Delta\theta$, and what limit finishes the derivation?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Tail to tail, the two equal-length arrows form an isosceles triangle
whose apex angle is $\Delta\theta$; the closing side points from the
old tip to the new, along the bisector, which is the inward radius.
For small $\Delta\theta$ the closing side's length approaches the arc
the tips sweep: $v\,\Delta\theta$. Then $a = v\,\Delta\theta /
\Delta t = v\omega = v^2/r$, inward. The limit is the finisher: the
isosceles becomes the tangent-plus-radius picture in the instant.
Every circular-motion problem is this one argument wearing different
clothes.

</div>
</details>

**Ponder (attempt the frame switch).** On a carousel, the ground frame
says the rail pushes you inward at $m v^2/r$ while you accelerate
inward. Attempt the carousel frame: what does your stillness demand,
and which frame's ledger can you trust for solving problems?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In the carousel frame you are at rest, so its ledger demands an
outward $m v^2/r$ balancing the rail's inward push: the centrifugal
force, partner-less and frame-born. Both ledgers predict the same
measurable (you stay on the ride); the ground frame's is honest about
causes, the rotating frame's trades honesty for convenience, letting
you use statics inside the fiction. The rule from B3 stands: in the
inertial frame, the outward force never passes the three inventory
questions.

</div>
</details>

:::note[Quick check]

1. (E) Compute the centripetal acceleration of a car at $20\,\text{m/s}$
   on a curve of radius $50\,\text{m}$, in units of $g$.
2. (E) Derive the circular-orbit acceleration in period form,
   $a = 4\pi^2 r/T^2$, and evaluate it for a geostationary satellite
   ($r = 4.2 \times 10^7\,\text{m}$, $T = 86{,}164\,\text{s}$).
3. (M) Derive the ideal banked-curve relation $\tan\theta = v^2/(gr)$
   from the two components of the normal force on a frictionless bank.
4. (M) A roller-coaster cart passes the top of a loop of radius $r$ at
   speed $v$. Write the track's normal force there, and derive the
   minimum speed that keeps contact.
5. (M) Trap: "the centrifugal force is real: you feel it pressed against
   the carousel wall." Decide what is real, what is bookkeeping, and
   which inventory questions the outward force fails.
6. (M) Decide the hurricane mechanism: why do northern-hemisphere storms
   spiral counterclockwise, and why does bathtub drainage not follow
   the same rule?
7. (H) An astronaut floats weightless inside the station. Decide whether
   gravity has vanished, what $a = v^2/r$ equals at the station's
   altitude, and what weightlessness is the absence of.
8. (H) Synthesise: Einstein's 1907 thought, free fall feels like no force.
   Decide what that makes fictitious forces and gravity share, and
   name the theory that grew from taking it seriously.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $a = v^2/r = 400/50 = 8\,\text{m/s}^2 \approx 0.8g$: nearly
your weight's worth of inward push, supplied by tyre friction, which
is why hard corners press hard. The tempting shortcut is adding an outward centrifugal force to the lab-frame diagram; the error is that in an inertial frame only inward forces exist, and the curvature of the velocity is the acceleration. **2.** $a = 4\pi^2 r/T^2 \approx
4 \times 9.87 \times 4.2 \times 10^7 / (7.4 \times 10^9)^2\,
\text{(seconds)} \approx 0.224\,\text{m/s}^2$: Earth's gravity at
that altitude, exactly the pull the orbit needs. The check: the orbit
exists because the demand matches the supply. **3.** No friction: the
normal force supplies both the vertical balance $N\cos\theta = mg$
and the inward demand $N\sin\theta = mv^2/r$; dividing kills $N$ and
leaves $\tan\theta = v^2/(gr)$. The bank is a curve with friction's
job built into geometry. **4.** At the top both gravity and the track
push down: $N + mg = mv^2/r$, so $N = mv^2/r - mg$. Contact fails when
$N = 0$: $v_\text{min} = \sqrt{gr}$, below which the cart leaves
the track as a projectile. **5.** Real: your body's inertia pressing
you outward against the wall, and the wall's inward push, a genuine
pair on genuinely different bodies. Bookkeeping: the outward force
drawn in the rotating frame, which fails all three inventory
questions (no touch, no field, no partner). The feeling is real; the
force naming it is the frame's fiction. **6.** Earth rotates
eastward; air moving over it is deflected sideways in Earth's frame
(Coriolis): north-going air drifts east, south-going drifts west,
winding northern storms counterclockwise. Bathtubs: centimetres of
basin and seconds of drain overwhelm a deflection that needs hours
and kilometres, so the spiral is plumbing, not planets. **7.** No:
gravity at $400\,\text{km}$ altitude is still about $0.89g$, and
$a = v^2/r$ matches it, that *is* the orbit's condition. The
astronaut is in free fall, falling around Earth at exactly gravity's
rate, and weightlessness is the absence of normal force, the scale
reading, not the absence of gravity. **8.** It makes them share a
mechanism: both are what a frame's acceleration looks like from
inside. Einstein took the indistinguishability seriously, that no
local experiment can tell a gravitational field from an accelerating
frame, and the theory that grew from it is general relativity: gravity
demoted from force to geometry.

</div>
</details>

:::

## Worked Example: The Conical Pendulum

**Problem.** A bob on a $1.0\,\text{m}$ string swings in a horizontal
circle with the string at $\theta = 30^\circ$ from vertical. Find the
period.

**Solution.** Inventory on the bob: tension along the string, weight
down. The vertical components balance ($T\cos\theta = mg$); the
horizontal component is the inward demand ($T\sin\theta = m v^2/r$
with $r = L\sin\theta$). Dividing:
$\tan\theta = v^2/(gr)$, so
$\omega^2 = g\tan\theta/r = 9.81 \times 0.577/0.5 \approx
11.3$, giving $\omega \approx 3.4\,\text{rad/s}$ and

$$
T_\text{period} = 2\pi/\omega \approx 1.9\,\text{s}
$$

The mass never entered: a heavier bob swings identically, the same
mass-independence dimensional analysis predicted in A2.
$\blacksquare$

## Common Pitfalls

- **Drawing centrifugal forces in inertial frames.** The inertial
  inventory has real forces with real partners; the outward push
  belongs to the rotating frame's arithmetic or to nothing.
- **Confusing the centripetal force with a new force.** "Centripetal"
  names the *net inward demand*: tension, friction, gravity, or a wall
  supplies it. Add a separate "centripetal force" to an inventory and
  you have counted something twice.
- **Calling circular motion force-free at constant speed.** Constant
  *speed* is not constant *velocity*: the direction changes every
  instant, and $v^2/r$ is the bill.
- **Explaining weightlessness as no gravity.** Orbiting stations are
  in free fall *under* gravity: the fall is around the planet, and
  the missing thing is the floor's push.

## Cross-References

- **[B1: Kinematics](/course/b1-kinematics/)**: the velocity-arrow
  change this chapter turns into $v^2/r$.
- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: the
  frames whose bookkeeping differs.
- **[B3: Force Inventories](/course/b3-force-inventories/)**: the
  three questions the centrifugal force fails.
- **[Stage J: Special Relativity](/hub/)**: where accelerating frames
  and gravity's equivalence return as Einstein's starting point.
