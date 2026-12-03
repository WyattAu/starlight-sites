---
title: "B7: Rotational Dynamics, Moment of Inertia, and Rolling"
description: "Why mass alone cannot predict rotation: the moment of inertia as the mass distribution's biography, the parallel-axis theorem, and the rolling constraint that makes a hoop, a disc, and a sphere race in a fixed order."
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
    {"name": "B7: Rotational Dynamics", "url": "https://physics.wyattau.com/course/b7-rotational-dynamics/"}
  ]
}
</script>

**Recall prompts.** Before reading: Does a hoop and a solid disc of
equal mass and radius roll the same way? Where should a doorknob sit,
and why? What does static friction do at a rolling wheel's contact
point? Failure to answer is the signal to read closely.

**The Defect.** After Stage A's mass and B2's inertia, the natural
belief is that a body's response to a push is decided by how *much*
matter it holds. Rotation breaks this: a hoop and a solid disc of
identical mass and radius respond to the same torque with different
accelerations, because the moment of inertia, $I = \sum m r^2$, is a
biography of where every piece of mass sits relative to the axis, not
a count of how much there is. Mass at the rim resists rotation more
than mass at the centre, with no new force law involved, and once
bodies *roll*, the link between spin and travel constrains the race so
thoroughly that the finish order is fixed by shape alone.

**The One-Line Reveal.** $I = \sum m r^2$ weights every piece of mass
by the square of its distance from the axis: move mass outward and you
buy rotational sluggishness quadratically, and the rolling race is the
experiment that reads the shopping list aloud.

**History.** The compound pendulum, a rigid body swinging about any
axis, was Huygens's subject in the *Horologium Oscillatorium* (1673),
where the effective-mass puzzle was first solved geometrically: a
swinging rod is not a point mass on a string, and Huygens's theorems
are the parallel-axis idea before the notation. The rolling
complication bit the founding experiment itself: Galileo's inclined-
plane timing (1638) used rolling balls, whose rotation quietly absorbs
a share of the energy, so his measured acceleration was systematically
below free fall's $g\sin\theta$; the correction awaited the moment
of inertia's formalisation by Euler and Steiner (the parallel-axis
theorem, published by Jacob Steiner in 1826). The race itself, hoop
against disc against sphere, became the classic demonstration: same
ramp, same mass, same radius, same finish order every time.

## 1. The Moment of Inertia: A Biography of the Mass

$$
I = \sum_i m_i r_i^2
$$

weights each piece of mass by the square of its distance from the
axis. The standard shapes, about their symmetry axes: hoop
$mr^2$ (all mass at the rim, maximal), solid disc $\tfrac{1}{2}mr^2$,
solid sphere $\tfrac{2}{5}mr^2$ (mass concentrated inward). The
**parallel-axis theorem** moves the axis:

$$
I = I_\text{cm} + Md^2
$$

rotation about a displaced axis costs the centre-of-mass value plus the
whole mass at the displacement's square. A doorknob's placement is the
theorem made domestic: force at the far edge maximises $r_\perp$, and
torque $\tau = r_\perp F$ does the turning, which is also why long
spanners loosen stubborn bolts without more muscle.

## 2. Rolling: Translation and Rotation, Locked

A rolling body is doing both jobs at once, and the contact constraint
locks them: rolling without slipping means $v = \omega R$ at every
instant. The energy splits:

$$
K = \tfrac{1}{2}Mv^2 + \tfrac{1}{2}I\omega^2 = \tfrac{1}{2}Mv^2\left(1 + \frac{I}{MR^2}\right)
$$

with the rotational share fixed by shape alone: hoop $\tfrac{1}{2}$,
disc $\tfrac{1}{3}$, sphere $\tfrac{2}{7}$ of the total. Rolling
down an incline, gravity's drop must buy both shares, and the
acceleration comes out

$$
a = \frac{g\sin\theta}{1 + I/(MR^2)}
$$

so the sphere (smallest rotational share) wins, the disc trails it,
and the hoop loses every race: $5/7$, $\tfrac{2}{3}$, $\tfrac{1}{2}$
of $g\sin\theta$ respectively. Mass and radius cancel entirely:
only the *distribution* races.

**Ponder (attempt the race).** Before computing anything, attempt to
predict the finish order of a hoop, a solid disc, and a solid sphere
rolling down the same incline, from energy bookkeeping alone: which
body's gravity drop has the smallest rotational tax to pay?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Order the rotational shares: sphere $2/7$, disc $1/3$, hoop $1/2$ of
the total kinetic energy locked into spin. The smaller the spin tax,
the more of the height's energy becomes travel speed: sphere first,
disc second, hoop last, independent of mass and radius. The finish
order is a readout of $I/(MR^2)$: the shape, not the weight, races.

</div>
</details>

**Ponder (attempt the contact point).** A wheel rolls without
slipping. Attempt to find the speed of the wheel's contact point, and
decide what work static friction does there, then what that means for
why a rolling wheel is so hard to stop.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Rolling without slipping makes the contact point momentarily at rest
against the ground: zero speed, zero work by static friction
($W = \mathbf{F} \cdot \mathbf{d}$ and the contact point's
displacement is momentarily nil). Friction supplies the torque that
keeps $\omega$ matched to $v$, but it steals no energy, which is why
rolling beats sliding a thousandfold and why ball bearings changed
civilisation: slide, and friction bills you; roll, and the contact
point stands still.

</div>
</details>

:::note[Quick check]

1. (E) Compute $I$ for two $3\,\text{kg}$ masses on a rod, $0.5\,
   \text{m}$ each side of the axis, and compare with the same masses
   at $0.25\,\text{m}$: state the scaling the comparison exhibits.
2. (E) Use the parallel-axis theorem: a disc ($I_\text{cm} =
   \tfrac{1}{2}MR^2$, $M = 4\,\text{kg}$, $R = 0.2\,\text{m}$)
   pivoted about a point on its rim. Compute $I$.
3. (M) Order the accelerations of a hoop, solid disc, and solid sphere
   rolling down the same incline, and give each as a fraction of
   $g\sin\theta$.
4. (M) State the rolling constraint and use it to eliminate $\omega$ from
   $K = \tfrac{1}{2}Mv^2 + \tfrac{1}{2}I\omega^2$ for a sphere
   ($I = \tfrac{2}{5}MR^2$), giving $K$ in terms of $v$ alone.
5. (M) Trap: "a hoop and a disc of equal mass and radius reach the bottom
   together, since gravity pulls equally." Decide what the trap
   drops.
6. (M) Torque application: the same $50\,\text{N}$ push applied at the
   rim versus at half-radius of a wheel. Decide the torque ratio, and
   connect to the doorknob.
7. (H) Decide why static friction at a rolling contact point does no work,
   and what it does instead.
8. (H) Synthesise with A2: a flywheel stores energy in its spin, and the
   rim carries most of it. Decide, by $I = \sum mr^2$ and $K = L^2
   /2I$, why rim-heavy flywheels are the storage champions.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $I = 2 \times 3 \times 0.5^2 = 1.5\,\text{kg}\,
\text{m}^2$ versus $0.375\,\text{kg}\,\text{m}^2$: halving the
distance quarters the inertia, the $r^2$ scaling in one comparison.
**2.** $I = \tfrac{1}{2} \times 4 \times 0.04 + 4 \times 0.04 =
0.08 + 0.16 = 0.24\,\text{kg}\,\text{m}^2$: centre-of-mass value
plus whole mass at the displacement squared. **3.** Sphere
$\tfrac{5}{7}g\sin\theta \approx 0.71$, disc
$\tfrac{2}{3}g\sin\theta \approx 0.67$, hoop
$\tfrac{1}{2}g\sin\theta = 0.5$: sphere, disc, hoop, every race,
every ramp. **4.** $v = \omega R$ gives $\omega = v/R$, so
$K = \tfrac{1}{2}Mv^2 + \tfrac{1}{2}\tfrac{2}{5}MR^2 (v^2/R^2)
= \tfrac{1}{2}Mv^2(1 + \tfrac{2}{5}) = \tfrac{7}{10}Mv^2$: the
rotational share, $2/7$, is shape's invoice on speed. **5.** The trap
drops the distribution: gravity pulls equally but rolling splits the
energy between travel and spin, and the split is set by
$I/(MR^2)$, which the hoop's rim-heavy biography makes $1$ against the
disc's $1/2$. Equal gravity, unequal tax, different arrivals.
**6.** Rim: $\tau = R \times 50$; half-radius: half that. Torque
scales with the perpendicular lever arm, so the doorknob sits far
from the hinge for the same reason long spanners work. **7.** The
contact point is momentarily at rest, so static friction's
displacement there is zero and its work is zero: what it does instead
is supply the torque that keeps $\omega = v/R$ honest, free of
charge. **8.** Energy at fixed spin rate scales with $I$, and rim
mass maximises $\sum mr^2$ for a given mass: a rim-heavy flywheel
holds the most joules per kilogram, which is why storage flywheels
are rings on light spokes, not solid discs.

</div>
</details>

:::

## Worked Example: The Race Timed

**Problem.** A solid sphere and a hoop roll without slipping down a
$30^\circ$ incline for $1.0\,\text{m}$ from rest. Compute each
finish time and the margin.

**Solution.** Sphere: $a = \tfrac{5}{7}g\sin\theta = \tfrac{5}{7}
\times 4.905 \approx 3.50\,\text{m/s}^2$, so
$t = \sqrt{2d/a} = \sqrt{2/3.50} \approx 0.76\,\text{s}$.
Hoop: $a = \tfrac{1}{2}g\sin\theta \approx 2.45\,\text{m/s}^2$,
$t = \sqrt{2/2.45} \approx 0.90\,\text{s}$. Margin:
$0.14\,\text{s}$ over one metre, and the margin grows with ramp
length because the accelerations differ constantly. The sphere wins
by its biography: $2/5$ against $1$, the mass placed where the axis
can least slow it. $\blacksquare$

## Common Pitfalls

- **Treating $I$ as a material property.** Mass and material set it
  partly; the geometry of placement sets it mostly: the rim-heavy hoop
  and the inward-heavy sphere differ by $2.5\times$ at equal mass and
  radius.
- **Adding a friction force to a freely rolling body's drive.** On a
  friction-free ramp the rolling still happens: gravity's torque about
  the contact point spins the body, and static friction's work stays
  zero.
- **Using $\tau = rF$ without the perpendicular arm.** The lever arm
  is $r_\perp = r\sin\theta$ to the force's line: pushing along the
  spoke turns nothing.
- **Assuming rolling friction is kinetic friction.** Rolling's contact
  point is momentarily at rest: the resistance is deformation and
  hysteresis, a different mechanism with a different coefficient, and
  orders of magnitude kinder.

## Cross-References

- **[B6: Rotational Kinematics](/course/b6-rotational-kinematics/)**:
  the $\theta$-$\omega$-$\alpha$ language this chapter loads with
  real inertia.
- **[B4: Friction](/course/b4-friction/)**: the contact mechanism, and
  why rolling's friction is a different beast.
- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: the
  second law, rewritten as $\tau = I\alpha$.
- **[The Course Map](/hub/)**: Stage B's completion point, and Stage C
  next.
