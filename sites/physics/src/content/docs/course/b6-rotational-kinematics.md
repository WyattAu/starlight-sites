---
title: "B6: Rotational Kinematics and Angular Momentum"
description: "Rotation is not new physics: the same calculus with angle in place of distance - theta, omega, alpha - and angular momentum as the conserved quantity behind the spinning skater and Kepler's equal areas."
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
    {"name": "B6: Rotational Kinematics", "url": "https://physics.wyattau.com/course/b6-rotational-kinematics/"}
  ]
}
</script>

**Recall prompts.** Before reading: What is the rotational analogue of
velocity? Of mass? Why does a spinning skater speed up when pulling
their arms in? What does Kepler's second law claim? Failure to answer
is the signal to read closely.

**The Defect.** Rotation is taught as a second subject: new symbols
($\theta$, $\omega$, $\alpha$), new formulas, a new table to
memorise, as though spinning bodies obey different physics from sliding
ones. They do not. Every rotational quantity is a linear quantity
evaluated around an axis: angle in place of distance, angular velocity
in place of velocity, moment of inertia in place of mass. The defect is
treating the analogy as a mnemonic rather than as the truth: the
rotational equations *are* the linear equations, and the chapter's real
new object, angular momentum, is the conserved quantity that explains
both the skater and Kepler's planets without any new force law.

**The One-Line Reveal.** Substitute $\theta$ for $x$, $\omega$ for
$v$, $\alpha$ for $a$, and $I$ for $m$, and every linear equation you
have learned rewrites itself for rotation: the physics is one calculus
worn twice.

**History.** Kepler's second law (1609), planets sweeping equal areas
in equal times, is angular momentum conservation stated forty years
before Newton and two centuries before the quantity had a name:
central forces cannot torque an orbiting body, so the area sweep rate
must be constant. The general quantity arrived with Euler, whose 1776
formulation of rotational dynamics gave angular momentum its
independent life apart from linear momentum. The demonstrations are
domestic: the spinning skater pulling arms inward, the chair-and-
dumbbell classroom experiment, and every gyroscopic compass and
reaction wheel since.

## 1. Rotational Kinematics: The Same Calculus, Worn Twice

A rigid body turning about a fixed axis needs one coordinate: the
angle $\theta(t)$. Define $\omega = d\theta/dt$ (radians per
second) and $\alpha = d\omega/dt$, and the whole linear machinery
rewrites:

$$
\omega = \omega_0 + \alpha t, \qquad \theta = \omega_0 t +
\tfrac{1}{2}\alpha t^2, \qquad \omega^2 = \omega_0^2 + 2\alpha\theta
$$

the constant-acceleration equations with substitutions made. Each
point of the body also carries ordinary linear quantities tied to the
rotation: a point at radius $r$ moves with speed $v = \omega r$ and
tangential acceleration $a_t = \alpha r$, plus the centripetal
acceleration $\omega^2 r$ of chapter B5. The radians matter: the
relation $v = \omega r$ is exact only because radian measure counts
arc per radius directly, which is why physics computes angles in
radians and converts to revolutions only for display.

## 2. Angular Momentum and Its Conservation

For a point mass circling on a lever arm, angular momentum is

$$
L = m\, r_\perp\, v
$$

with $r_\perp$ the perpendicular distance from the axis to the line
of motion. The conservation statement: **if no net torque acts,
$L$ cannot change**. It explains, in one sentence each, the skater
(pulling arms in shrinks the body's effective radius and moment of
inertia, so $\omega$ must rise to keep $L = I\omega$ fixed), the
cartwheel's stability (a spinning body resists reorientation because
changing $L$ needs torque), and Kepler's second law: gravity points
along the line to the Sun, supplying no torque about it, so each
planet sweeps area at a constant rate, moving faster when close and
slower when far, exactly as Kepler measured in 1609.

**Ponder (attempt the energy audit).** A skater spins with arms out at
$0.5\,\text{rev/s}$ and pulls them in, cutting the moment of inertia
to a quarter. Attempt the conservation bookkeeping: what is the new
spin rate, and where did the extra rotational energy come from? Nothing
in the conservation law supplies energy.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$L = I\omega$ fixed: $I \to I/4$ forces $\omega \to 4\omega$, so
the spin quadruples. But $K = L^2/(2I)$: with $L$ fixed and $I$ down
to a quarter, the kinetic energy *quadruples*. The energy came from
the skater's muscles, which did real work hauling mass inward against
the outward (centrifugal) pull of the spin: the conservation law
balances angular momentum, not energy, and the audit shows exactly
which agent paid. The frame-level answer from B5: in the rotating
frame, the arms are hauled in against the centrifugal force, and that
work is the invoice.

</div>
</details>

**Ponder (attempt Kepler).** Kepler's second law says a planet sweeps
equal areas in equal times. Attempt to connect the swept area to
angular momentum: for a planet at distance $r$ moving (nearly)
transversely at speed $v$, what is the area swept per small time
$dt$, and what does its constancy assert?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The little triangle swept has base $v\,dt$ and height $r$ (the
perpendicular distance to the Sun): area $= \tfrac{1}{2} r v\,dt$,
so the sweep rate is $r v/2$, which is exactly $L/(2m)$: angular
momentum wearing Kepler's clothes. Its constancy asserts zero torque
about the Sun, which gravity at that distance cannot supply: central
forces cannot spin the orbit. The equal-areas law was angular momentum
conservation in 1609, discovered before the concept and explained only
by Newton's gravity eighty years later.

</div>
</details>

:::note[Quick check]

1. (E) Convert $120\,\text{rpm}$ to radians per second, and state why
   radians are the native unit of $\omega$.
2. (E) A wheel brakes from $30\,\text{rad/s}$ to rest with constant
   $\alpha = -6\,\text{rad/s}^2$. Compute the stopping time and the
   angle swept.
3. (M) A record spins at $33\,\text{rpm}$ with radius $0.15\,\text{m}$.
   Compute the speed of a point on its rim, via $v = \omega r$.
4. (M) A skater at $I = 4.6\,\text{kg}\,\text{m}^2$ spins at
   $0.5\,\text{rev/s}$ and pulls in to
   $I = 1.0\,\text{kg}\,\text{m}^2$. Compute the new spin rate and
   the ratio of kinetic energies.
5. (M) Trap: "angular momentum is conserved, so a spinning body's angular
   velocity never changes." Decide the hidden assumption the trap
   drops.
6. (M) Kepler's second law: a comet moves fastest at perihelion. Decide
   what is conserved that forces this, and what gravity cannot supply.
7. (H) State the torque definition this chapter's conservation law points
   toward: what must be zero for $L$ to stay fixed, and what quantity
   changes $L$ at what rate?
8. (H) Synthesise with A5: angular momentum is $\mathbf{r} \times
   \mathbf{p}$, a cross product. Decide why the lever arm's
   perpendicular component is the one that counts, and what a push
   along the line to the axis cannot do.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $120 \times 2\pi/60 \approx 12.6\,\text{rad/s}$. Radians
are native because $\theta$ in radians makes $v = \omega r$ exact:
the arc is radius times angle, by definition of radian. The tempting shortcut is applying v = omega r about any point; the error is that the relation is about the centre or the instant centre, and picking the wrong reference point mixes translation with rotation. **2.**
$t = 30/6 = 5\,\text{s}$; $\theta = \tfrac{1}{2} \times 6 \times
25 = 75\,\text{rad}$, about twelve revolutions. **3.** $\omega =
33 \times 2\pi/60 \approx 3.46\,\text{rad/s}$; $v = \omega r
\approx 0.52\,\text{m/s}$. **4.** $L$ fixed gives $\omega_2 =
\omega_1 (I_1/I_2) = 0.5 \times 4.6 = 2.3\,\text{rev/s}$; kinetic
energy scales as $I_1/I_2 = 4.6$ times: the muscles' invoice, per the
ponder. **5.** The hidden assumption is $I$ constant: conservation
fixes $L = I\omega$, and if the body redistributes mass relative to
the axis, $\omega$ must change in inverse proportion. **6.** Angular
momentum about the Sun is conserved: gravity is central, supplying no
torque, so the sweep rate $L/2m$ cannot vary. What gravity cannot
supply: a push perpendicular to the Sun-planet line, the only thing
that would torque the orbit. **7.** Torque $\tau = r_\perp F$, the
lever-arm-weighted force; $\tau = dL/dt$, so zero net torque holds
$L$ fixed, and torque changes angular momentum at its own rate, the
rotational twin of $F = dp/dt$. **8.** The cross product weights the
momentum by the perpendicular lever arm: motion along the line to the
axis has $r_\perp = 0$ and contributes no angular momentum. A push
along that line, a central push, can change the orbit's size and
speed but never its angular momentum: the audit that powers Kepler's
law.

</div>
</details>

:::

## Worked Example: The Classroom Chair Spin

**Problem.** A student on a frictionless stool holds two $2\,
\text{kg}$ dumbbells at $0.8\,\text{m}$ from the axis, spinning at
$1\,\text{rev/s}$. Approximating the dumbbells as point masses
(spinning student alone: $I_\text{body} = 3\,\text{kg}\,
\text{m}^2$), compute the total $I$, the spin rate after extending
nothing but pulling the dumbbells in to $0.2\,\text{m}$, and the
work done.

**Solution.** Before: $I = 3 + 2 \times 2 \times 0.8^2 = 3 +
2.56 = 5.56\,\text{kg}\,\text{m}^2$; $L = I\omega = 5.56 \times
2\pi \approx 34.9\,\text{kg}\,\text{m}^2/\text{s}$. After:
$I' = 3 + 2 \times 2 \times 0.2^2 = 3.16$, so $\omega' = L/I'
\approx 11.0\,\text{rad/s} \approx 1.76\,\text{rev/s}$. Kinetic
energy before $\tfrac{1}{2}I\omega^2 \approx 108\,\text{J}$,
after $\approx 191\,\text{J}$: the $83\,\text{J}$ difference is
the student's arms doing work against the centrifugal pull, the same
invoice the ponder audited. $\blacksquare$

## Common Pitfalls

- **Degrees instead of radians.** The identities $v = \omega r$ and
  $a_t = \alpha r$ are exact in radians only; degree-mode calculators
  silently corrupt every rotational formula.
- **Confusing angular momentum with angular velocity.** $L = I\omega$:
  conservation protects the product, and a changing $I$ makes
  $\omega$ the adjusting variable, not the conserved one.
- **Forgetting the perpendicular lever arm.** $L = m r_\perp v$: a
  body moving straight toward the axis has speed but no angular
  momentum about it, the case that powers Kepler's law.
- **Expecting conservation to supply energy.** $L$ conservation
  balances angular momentum only; when $I$ shrinks, rotational energy
  rises, and someone's muscles or springs paid for it.

## Cross-References

- **[B1: Kinematics](/course/b1-kinematics/)**: the linear machinery
  this chapter substitutes into.
- **[B5: Circular Motion](/course/b5-circular-motion/)**: the
  centripetal accounting beneath every spinning point.
- **[B7: Rotational Dynamics](/course/b7-rotational-dynamics/)**: the
  moment of inertia's computation and the rolling constraint.
- **[Stage C: Momentum and Energy](/hub/)**: the conservation
  bookkeeping's linear twin.
