---
title: "B2: Newton's Three Laws, Constructed from Experiments"
description: "The three laws as three distinct experimental claims: the first defines inertial frames, the second calibrates force against acceleration, the third enforces interaction bookkeeping - each with the experiments that built it and the failure each would suffer alone."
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
    {"name": "B2: Newton's Three Laws", "url": "https://physics.wyattau.com/course/b2-newtons-three-laws/"}
  ]
}
</script>

**Recall prompts.** Before reading: What does the first law do besides
forbidding motion changes? What experiment calibrates the second law?
Give a third-law pair acting on two different bodies. Failure to answer
is the signal to read closely.

**The Defect.** The three laws are taught as one slogan, $F = ma$, with
two appendices. That reading hides what each law actually claims and
what breaks if you drop it. The first law is not a special case of the
second: it *defines the frames in which the second is true*. The second
is not the whole theory: it calibrates force against acceleration using
mass as the response constant. The third is not about equal and opposite
anything: it is the bookkeeping rule that forces come in pairs acting
on *different* bodies, and it is the seed of every conservation law in
the course. Treating the laws as one formula is why "the horse pulls
the cart and the cart pulls the horse, so nothing moves" survives.

**The One-Line Reveal.** First law: there exist frames where undisturbed
motion is straight and eternal. Second law: in those frames,
acceleration is proportional to force and inversely proportional to
mass. Third law: forces always come in equal-and-opposite pairs on
different bodies. Drop any one and a different piece of physics dies.

**History.** The *Principia* (1687) states the laws in geometric
language; the algebraic form $F = ma$ is Leonhard Euler's, from his
1750s mechanics papers, a generation later. The first law's ancestor is
Galileo's ship-cabin argument (1632): below decks, in uniform motion,
butterflies and dripping water behave exactly as at anchor, so uniform
motion is undetectable from inside. The second law's experiments are
Newton's own pendulum collision studies and the air-track experiments
of the modern laboratory: with a standard body, doubling the push
doubles the acceleration, and the same push on a doubled mass halves
it. The third law's evidence is every recoil ever measured, and its
deepest consequence, momentum conservation, is chapter C's opening.

## 1. The First Law Defines the Arena

"A body at rest or in uniform straight-line motion stays that way
unless acted on by a force." Read operationally: a frame in which
undisturbed bodies behave this way is an **inertial frame**, and the
first law is the experimentally supported claim that such frames exist
(the distant stars provide the reference). A braking car is not one:
loose objects slide forward with no force acting, and if you insist on
the car's frame you must invent fictitious forces to patch the damage.
The rule this chapter hands you: solve problems in inertial frames, and
identify the frame before applying the second law.

## 2. The Second Law Calibrates Force

In an inertial frame, experiments on a standard body show acceleration
proportional to the applied push; the same push on bodies of doubled
"doubled mass" halves the response. Force is then *defined* as the
thing proportional to acceleration, calibrated in newtons by the
standard kilogram, and mass is the body's resistance coefficient:

$$
\sum \mathbf{F} = m\mathbf{a}
$$

The vector matters: acceleration is in the direction of the *net*
force, and every problem in Stage B is an exercise in finding that net
correctly, which is chapter B3's discipline. Note what the law does not
say: it does not say bodies need force to *move*, only to *change*
motion. Aristotle's physics said the opposite, and the first law exists
to bury it.

## 3. The Third Law Is Bookkeeping

"Forces come in pairs: if A pushes B with $\mathbf{F}$, B pushes A
with $-\mathbf{F}$." The pair acts on *different bodies*, is
*equal in magnitude*, *opposite in direction*, and is the same *kind*
of force. It never cancels inside one body's inventory, because
cancellation requires acting on the same body. The third law is the
seed of momentum conservation: add $\mathbf{F} = m\mathbf{a}$ over all
bodies and the third-law pairs cancel in pairs, leaving total momentum
constant, which is Stage C's headline derived in three lines.

**Ponder (attempt the frame).** A car brakes hard and you lunge
forward. Attempt to apply the first law in the car's frame: what force
lunged you? Then attempt the same event in the roadside frame, and
decide which frame physics approves of.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In the car's frame no force acts on you, yet you accelerate forward:
the first law fails, and inventing a "forward pseudo-force" to patch it
is the classic error. In the roadside frame nothing fails: you continue
at the old velocity while the car decelerates around you, and the seat
belt provides the real force that decelerates you with it. The car's
frame is non-inertial; the first law holds only in inertial frames,
and the lunging is your inertia seen from inside the braking box.

</div>
</details>

**Ponder (attempt the paradox).** The horse pulls the cart; the cart
pulls back equally (third law). Attempt to conclude the forces cancel
and the cart cannot move, then find the error, and finish by deciding
what actually propels the horse-and-cart system.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The error: the two forces act on different bodies, the pull on the
cart and the pull on the horse, and third-law pairs never cancel in
any single body's inventory. The cart moves because the horse's pull
on it exceeds the cart's friction. What propels the *system* is the
ground: the horse pushes backward on the road, and the road pushes the
hooves forward, that push being the third-law partner that actually
drives the cart. The paradox survives only until the free-body
inventory is done per body, which is B3's discipline.

</div>
</details>

:::note[Quick check]

1. (E) State what each law claims, and what breaks if that one law alone
   is dropped.
2. (E) Decide whether the car's frame, a lift descending at constant
   velocity, and Earth's surface are inertial, with one test each.
3. (M) A $2\,\text{kg}$ body accelerates at $3\,\text{m/s}^2$ under a
   single unknown force. Compute the force, then the acceleration of
   the same force on $6\,\text{kg}$.
4. (M) Identify the third-law partner of each: (a) Earth pulls the Moon;
   (b) a floor pushes up on your feet; (c) a bat hits a ball.
5. (M) Trap: "when you push a wall, the wall pushes back equally, so the
   net force is zero and nothing can accelerate." Decide the double
   error.
6. (M) A lift accelerates upward at $a$. Write the scale reading in terms
   of $m$, $g$, and $a$, and decide what a scale would show in free
   fall.
7. (H) What does the second law say a body needs to *move* at constant
   velocity, and which pre-Newtonian doctrine does that answer kill?
8. (H) Derive total-momentum conservation from the three laws in three
   lines, naming where the third law does the work.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** First: inertial frames exist and undisturbed motion persists
(drop it and no frame is privileged, dynamics loses its arena). Second:
in those frames $\sum \mathbf{F} = m\mathbf{a}$ (drop it and force and
acceleration decouple, no dynamics). Third: forces pair across bodies
(drop it and momentum conservation fails, one-way forces appear). The tempting shortcut is listing forces from the motion; the error is that forces come from interactions, not from velocity, so an inventory built from 'it is moving' invents fictitious pushes.
**2.** Car's frame: non-inertial, braking throws loose objects forward
with no force. Lift at constant velocity: inertial, everything behaves
as at rest. Earth's surface: nearly inertial; Earth's rotation
introduces small corrections, negligible at school scale. **3.**
$F = 2 \times 3 = 6\,\text{N}$; then $a = 6/6 = 1\,\text{m/s}^2$:
the same force, one third the response. **4.** (a) the Moon pulls
Earth; (b) your feet push down on the floor; (c) the ball pushes the
bat. Each partner acts on the *other* body. **5.** Two errors: the
paired forces act on different bodies (you and the wall), so they never
cancel in either inventory; and if you did accelerate off the wall,
the deciding net force is yours versus friction, the wall's pair being
the wall's problem. **6.** $N - mg = ma$ gives $N = m(g + a)$: the
scale reads more than weight, your true weight times $(g + a)/g$. In
free fall $a = -g$ gives $N = 0$: weightlessness is zero *normal
force*, not zero gravity. **7.** Nothing: constant velocity needs zero
net force, not any force. This kills the Aristotelian doctrine that
motion requires a continuous mover, the impetus picture the first law
was built to bury. **8.** For each body $F_i = d p_i/dt$; sum over
bodies: $\sum F_i = d\mathbf{P}_\text{total}/dt$; internal forces
cancel in third-law pairs, leaving only external forces, so isolated
systems keep $\mathbf{P}$ constant: conservation was hiding inside the
third law all along.

</div>
</details>

:::

## Worked Example: The Lift Scale

**Problem.** A $70\,\text{kg}$ passenger stands on a scale in a lift.
The lift accelerates upward at $1.5\,\text{m/s}^2$, cruises, then
decelerates to stop at $1.5\,\text{m/s}^2$. Compute all three scale
readings.

**Solution.** Inventory on the passenger: normal force $N$ up, weight
$mg$ down. Upward phase: $N - mg = ma$ gives
$N = 70(9.81 + 1.5) \approx 792\,\text{N}$, about $81\,\text{kg}$
on the dial: heavier. Cruising ($a = 0$): $N = mg \approx 687\,
\text{N}$, the true weight. Deceleration (accelerating downward while
moving up): $N = m(g - a) \approx 582\,\text{N}$, about
$59\,\text{kg}$: lighter. The scale reads the normal force, which is
the third-law partner of your push on it, not your weight; that is why
lifts are the cheapest laboratory for the second law. $\blacksquare$

## Common Pitfalls

- **Applying the second law in non-inertial frames without
  acknowledging it.** The braking-car and rotating-frame errors both
  start here; identify the frame first.
- **Cancelling third-law pairs in one body's inventory.** Pairs act on
  different bodies; within any single inventory they cannot appear
  together, which is the whole point.
- **Confusing weight with the scale reading.** The scale reads the
  normal force; weight is $mg$; the two disagree in every accelerating
  lift, and weightlessness is the disagreement's extreme.
- **Reading the laws as one formula.** Each law carries a distinct
  claim and a distinct failure mode; the slogan $F = ma$ is the second
  law's calibration, not the theory.

## Cross-References

- **[B1: Kinematics](/course/b1-kinematics/)**: the description this
  chapter explains.
- **[A3: Uncertainty](/course/a3-uncertainty/)**: the error bars behind
  "the experiments show proportionality."
- **[B3: Force Inventories](/course/b3-force-inventories/)**: the
  discipline that makes the second law usable.
- **[Stage C: Momentum and Energy](/hub/)**: where the third law's
  bookkeeping becomes conservation.
