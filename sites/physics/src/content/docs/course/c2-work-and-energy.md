---
title: "C2: Work, Energy, and the First Great Conserved Quantity"
description: "Work as force along displacement, the work-energy theorem as Newton's law integrated over space, potential energy as stored work that depends only on endpoints, and the caloric controversy that turned heat into motion."
date: 2026-11-29T00:00:00+00:00
tags:
  - physics
  - course
  - stage-c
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
    {"name": "Stage C", "url": "https://physics.wyattau.com/course/"},
    {"name": "C2: Work and Energy", "url": "https://physics.wyattau.com/course/c2-work-and-energy/"}
  ]
}
</script>

**Recall prompts.** Before reading: What does it mean for a force to do
work, and when does a force do none? What is the difference between the
work-energy theorem and conservation of energy? Is mechanical energy
always conserved? Failure to answer is the signal to read closely.

**The Defect.** Energy arrives as a vocabulary of formulas, $K =
\tfrac{1}{2}mv^2$ and $U = mgh$, plus a slogan, "energy is conserved,"
recited as though it were a law of arithmetic. The slogan hides its own
conditions, and the formulas hide their own derivation. Three defects
follow. Work is computed as force times distance even when the force is
perpendicular to the motion, so the normal force on a sliding block
appears to do work it cannot do. The work-energy theorem, which holds
always, is confused with conservation of mechanical energy, which holds
only when every force is conservative. And the deep result, that heat is
motion and not a substance, is skipped, leaving "energy" as a name for
whatever the equations balance.

**The One-Line Reveal.** Work is the component of force along the
displacement, the net work equals the change in kinetic energy, and when
every force can be written as the drop of a stored quantity, the sum of
the two is constant: energy conservation is Newton's law integrated over
space, not a separate axiom.

**History.** The word *work* in its mechanical sense is Gaspard-Gustave
de Coriolis's, from his 1829 *Du calcul de l'effet des machines*, where
it named force times distance as the measure of a machine's effect.
Energy conservation as a universal principle arrived in the 1840s from
three directions at once: Julius Robert Mayer's 1842 paper on the
mechanical equivalent of heat, James Prescott Joule's paddle-wheel
measurements (1843, presented to the British Association in 1847), and
Hermann von Helmholtz's 1847 memoir. The controversy was caloric theory:
heat was believed to be a conserved fluid, so a paddle wheel churning
water should not warm it. Joule's measurement, $4.18\,\text{J}$ of
mechanical work per calorie, was resisted by William Thomson, who
became Joule's collaborator and later admitted the conversion. The
resolution made heat a form of motion, and the first law of
thermodynamics, the subject of the thermal track, is the accounting
that followed.

## 1. Work Is a Projection

For a constant force over a straight displacement,

$$
W = \mathbf{F} \cdot \mathbf{d} = Fd\cos\theta
$$

only the component along the displacement moves energy into or out of
the body. Three consequences, each a standard error in reverse. The
normal force on a sliding block is perpendicular to the motion, so it
does no work, however large it is. The tension on a stone whirled at
constant speed is always perpendicular to the velocity, so it does no
work and the speed cannot change, exactly as B5 required. Carrying a
suitcase horizontally does no work against gravity, because the
displacement has no vertical component, though your muscles burn
energy holding the weight: the body's internal bookkeeping is not the
suitcase's. For a varying force the sum becomes an integral,

$$
W = \int_{x_1}^{x_2} F_x\,dx
$$

and the area under the force-displacement graph is the work.

## 2. The Work-Energy Theorem

Apply Newton's second law along the direction of motion and integrate
over displacement. For constant $F$ in one dimension:

$$
W_\text{net} = F\Delta x = (ma)\Delta x = m a \frac{v_2^2 - v_1^2}{2a}
= \tfrac{1}{2}mv_2^2 - \tfrac{1}{2}mv_1^2 = \Delta K
$$

using $v_2^2 = v_1^2 + 2a\Delta x$ from B1. The general version, with
$F$ varying, follows from the same substitution with the integral
carried through. The theorem is unconditional: **the net work done on a
body equals its change in kinetic energy**, whatever the forces, and it
is exactly Newton's law with time traded for space.

## 3. Potential Energy: Work That Depends Only on Endpoints

Gravity's work on a body moving from height $h_1$ to $h_2$ is
$mg(h_1 - h_2)$, independent of the path: up a ramp, down a shaft, or
along any curve, only the endpoints matter. A force with that property
is **conservative**, and it licenses a stored quantity:

$$
U_2 - U_1 = -W_\text{cons}
$$

so that $K + U$ is constant when only conservative forces act. The
condition is the whole content. Friction's work depends on the path
length, longer routes cost more, so no $U$ exists for it and mechanical
energy is not conserved: the energy goes into the surfaces' thermal
motion, which is Joule's discovery in a different costume. Power is the
rate of working, $P = dW/dt = \mathbf{F}\cdot\mathbf{v}$, and it is
what separates a stair climb from an escalator ride at equal energy.

**Ponder (attempt the zero-work audit).** Three forces look busy and do
no work: the normal force on a block sliding down an incline, the
tension on a stone whirled at constant speed, gravity on a satellite in
a circular orbit. Attempt to say, for each, which geometric fact makes
its work zero, and then attempt to find the case where gravity *does*
work on an orbit.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In each case the force is perpendicular to the velocity at every
instant: the normal is perpendicular to the incline's surface and the
block moves along it; the tension points to the centre and the stone
moves tangentially; gravity points to Earth's centre and the circular
orbit's velocity is tangential. Perpendicular forces change direction,
never speed. Gravity does work the moment the orbit is not circular: in
an ellipse the velocity has a radial component, the angle between
gravity and velocity is not $90^\circ$, and the satellite speeds up
falling inward and slows climbing outward. Kepler's varying speed is
gravity's work being paid and refunded once per orbit.

</div>
</details>

**Ponder (attempt the friction audit).** A crate slides down a rough
incline and stops. Attempt the full energy ledger: where did the
initial potential energy go, why does the answer depend on the path
length, and what would a reversible, frictionless world have done
differently?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The potential energy became thermal energy in the crate and the
incline, distributed over the contact area: microscopic kinetic energy
of atoms, which is heat. Friction's work is $\mu_k N$ times the
distance slid, so a longer, gentler ramp with the same height converts
the same potential energy but over more length at a smaller force, and
a route that doubles back pays twice. No potential function exists
because the work is not endpoint-determined: the ledger needs the path.
A frictionless world would convert all of it to kinetic energy at the
bottom and hand it back on the climb, which is why pendulums and
planets run for billions of years and sliding crates do not.

</div>
</details>

:::note[Quick check]

1. (E) Compute the work done by a $50\,\text{N}$ push at $30^\circ$ below
   horizontal over $4\,\text{m}$, and the work done by the normal force
   over the same displacement.
2. (E) A $2\,\text{kg}$ block slides from rest down a frictionless
   $5\,\text{m}$ ramp inclined at $20^\circ$. Compute the bottom speed
   by the work-energy theorem, then by kinematics, and compare.
3. (M) Derive the work-energy theorem for a constant force in one
   dimension, starting from $v^2 = v_0^2 + 2a\Delta x$.
4. (M) State the condition for mechanical energy conservation, and give one
   force that satisfies it and one that does not.
5. (M) Trap: "the Moon does no work, so Earth's gravity does nothing to
   it." Decide what is true in the circular approximation, what fails
   in the real elliptical orbit, and what changes for the Moon.
6. (M) A $70\,\text{kg}$ climber ascends $300\,\text{m}$ in $30$ minutes.
   Compute the work against gravity and the average power, and decide
   why the metabolic cost exceeds both.
7. (H) A spring with $k = 200\,\text{N/m}$ is compressed $0.10\,\text{m}$.
   Compute the stored energy, and the speed it gives a $0.5\,\text{kg}$
   ball.
8. (H) Synthesise with C1: momentum conservation needs zero external
   impulse; energy conservation needs zero external work and no
   dissipation. Decide why the two conditions differ, and give a
   collision that conserves one but not the other.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $W = 50 \times 4 \times \cos 30^\circ \approx 173\,\text{J}$; the
normal force is perpendicular, so $0\,\text{J}$. The tempting shortcut is applying energy conservation to a system friction touches; the error is that thermal dissipation is energy leaving the mechanical ledger, and the books only balance when heat is counted. **2.** $W =
mg\sin 20^\circ \times 5 \approx 33.5\,\text{J}$, so
$v = \sqrt{2W/m} = \sqrt{33.5} \approx 5.8\,\text{m/s}$; kinematics
gives $a = g\sin 20^\circ \approx 3.35\,\text{m/s}^2$ and
$v = \sqrt{2 \times 3.35 \times 5} \approx 5.8\,\text{m/s}$: the same
number, because the theorem *is* the kinematics integrated.
**3.** $F\Delta x = ma\Delta x$ and $2a\Delta x = v^2 - v_0^2$, so
$W = \tfrac{1}{2}m(v^2 - v_0^2)$. **4.** Every force must be
conservative, no friction, no drag, no applied push: gravity and
springs qualify, kinetic friction does not. **5.** In the circular
approximation gravity is perpendicular to the velocity and does zero
work, so the orbital speed is constant; in the real ellipse the radial
component lets gravity work, and the Moon speeds up at perigee. What
changes is the orbit's eccentricity, not the law. **6.**
$W = 70 \times 9.81 \times 300 \approx 206\,\text{kJ}$,
$P \approx 206\,\text{kJ}/1800\,\text{s} \approx 114\,\text{W}$; the
body runs at roughly a quarter efficiency, so the metabolic bill is
four to five times the mechanical work, and holding the posture costs
more still. **7.** $U = \tfrac{1}{2}kx^2 = \tfrac{1}{2}(200)(0.01) =
1\,\text{J}$, so $v = \sqrt{2/m} \approx 2\,\text{m/s}$. **8.**
Impulse is force integrated over time, work is force integrated over
space, so the conditions differ in what the surroundings supply. A
perfectly inelastic collision of two carts conserves momentum (no
external impulse) and loses kinetic energy (deformation work):
exactly the split that C4's taxonomy makes precise.

</div>
</details>

:::

## Worked Example: The Loop-the-Loop Minimum Height

**Problem.** A cart starts from rest at height $h$ on a frictionless
track that ends in a vertical loop of radius $R$. Find the minimum $h$
that keeps the cart on the track at the top, and decide how much of
that height is spent on speed.

**Solution.** Contact at the top requires the track's normal force to
stay non-negative. At the top both weight and normal point down, and
together they supply the centripetal demand from B5:

$$
N + mg = \frac{mv^2}{R} \quad\Rightarrow\quad N = \frac{mv^2}{R} - mg
$$

so the minimum speed is $v^2 = gR$. Now the energy ledger, from the
start (at rest, height $h$) to the top (height $2R$, speed $v$):

$$
mgh = mg(2R) + \tfrac{1}{2}mv^2 = 2mgR + \tfrac{1}{2}mgR = \tfrac{5}{2}mgR
$$

so $h = 2.5R$, not $2R$: the extra half-radius buys the speed the top
demands. A cart released at exactly $2R$ reaches the top with zero
speed, loses contact just before, and becomes a projectile; the
difference between the naive answer and the right one is B5's
centripetal bill. $\blacksquare$

## Common Pitfalls

- **Computing work without the angle.** $W = Fd\cos\theta$, and the
  cosine is where perpendicular forces are acquitted: normal forces,
  tension in circular motion, gravity on a level path.
- **Reciting "energy is conserved" without conditions.** Total energy
  is conserved always; *mechanical* energy only when no dissipative
  force acts, and the difference goes somewhere specific: thermal
  motion in the contact, sound in the air, deformation in the bodies.
- **Using the work-energy theorem as if it needed conservation.** The
  theorem holds with friction, with applied forces, always: it is the
  net work that changes $K$, and the net work includes the friction.
- **Forgetting the zero point's freedom.** Potential energy is defined
  up to a constant, and only differences enter: choosing the floor or
  the table as $h = 0$ changes no prediction.

## Cross-References

- **[C1: Momentum](/course/c1-momentum/)**: the vector conservation
  law, and the collision that keeps it while losing energy.
- **[B5: Circular Motion](/course/b5-circular-motion/)**: the
  centripetal demand that sets the loop's minimum speed.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  reading the whole motion from a graph of $U(x)$.
- **[Stage E: Thermal Physics](/hub/)**: where the dissipated
  mechanical energy reappears as heat, and Joule's equivalent becomes
  a law.
