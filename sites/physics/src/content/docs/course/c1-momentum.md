---
title: "C1: Momentum and Its Conservation, from Collisions"
description: "Why a collision can be solved without knowing the forces: momentum as a vector, the impulse-momentum theorem behind airbags and crumple zones, and the third-law pairing that makes the total momentum of an isolated system fixed."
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
    {"name": "C1: Momentum", "url": "https://physics.wyattau.com/course/c1-momentum/"}
  ]
}
</script>

**Recall prompts.** Before reading: What quantity does a collision conserve
that lets you predict outcomes without knowing the impact forces? Is it a
scalar or a vector? When is it *not* conserved? Failure to answer is the
signal to read closely.

**The Defect.** Momentum is introduced as a formula, $p = mv$, and then
used as a calculator: multiply mass by speed, add up the numbers, set
before equal to after. Three defects hide in that practice. The quantity
is a **vector**, and Descartes' scalar version of the conservation law
was wrong precisely because he dropped the direction. The conservation
law is a statement about a **system**, not about a body: it holds when no
external force acts on the system, and the wall in a bouncing-ball
problem breaks it. And the law's power is that it needs **no information
about the forces** during the collision, which is exactly the information
a collision withholds: the impact force rises and falls in milliseconds
and nobody can measure its shape.

**The One-Line Reveal.** Inside an isolated system every force comes in a
third-law pair, the pair's two impulses cancel exactly, and the vector
sum of the momenta cannot change: a collision only redistributes a fixed
total.

**History.** René Descartes published the first conservation claim in the
*Principia philosophiae* (1644): "quantity of motion," mass times speed,
added up over the universe, is constant. The claim was bold and wrong,
because Descartes summed speeds as scalars and had no account of
direction. The correction came from collision experiments: Christiaan
Huygens, John Wallis, and Christopher Wren each presented rules for
elastic impact to the Royal Society in 1668-69, and Huygens' rule is the
one that survives, the relative velocity of approach equals the relative
velocity of separation. Newton absorbed the result into the *Principia*
(1687) as a corollary of his laws. Meanwhile Leibniz's *vis viva* paper
(1686) argued that the conserved quantity was $mv^2$, not $mv$, and the
dispute ran for half a century until Émilie du Châtelet's 1740s
commentary on Newton showed that both are conserved, $mv$ when no
external impulse acts and $mv^2$ when no external work does. The two
conservation laws of Stage C are the two sides of that settlement.

## 1. Momentum as a Vector, and Impulse

Momentum is $\mathbf{p} = m\mathbf{v}$, a vector pointing along the
velocity. Newton's second law in its original form is a statement about
it:

$$
\mathbf{F}_\text{net} = \frac{d\mathbf{p}}{dt}
$$

Integrate over the collision interval and the forces' details collapse
into a single quantity, the **impulse**:

$$
\mathbf{J} = \int_{t_1}^{t_2} \mathbf{F}\,dt = \Delta \mathbf{p}
$$

The impulse-momentum theorem is the engineering workhorse. A car stopping
from $20\,\text{m/s}$ must absorb a fixed $\Delta p$; the airbag and the
crumple zone stretch $\Delta t$, and since $F_\text{avg} = \Delta p/\Delta t$,
stretching the time by ten cuts the peak force by ten. The passenger's
momentum change is non-negotiable; only its duration is a design choice.

## 2. Why Internal Forces Cannot Change the Total

Take a system of two colliding carts and add their momenta:
$\mathbf{P} = \mathbf{p}_1 + \mathbf{p}_2$. Differentiate:

$$
\frac{d\mathbf{P}}{dt} = \mathbf{F}_{1,\text{net}} + \mathbf{F}_{2,\text{net}}
= (\mathbf{F}_\text{ext,1} + \mathbf{F}_{2\to1}) + (\mathbf{F}_\text{ext,2} + \mathbf{F}_{1\to2})
$$

The internal pair $\mathbf{F}_{2\to1}$ and $\mathbf{F}_{1\to2}$ is a
third-law pair, equal and opposite, so the two terms cancel identically,
at every instant, whatever the force law between the carts. What
survives is

$$
\frac{d\mathbf{P}}{dt} = \mathbf{F}_\text{ext,total}
$$

Momentum is conserved exactly when the net external force is zero. The
cancellation is the reason a collision is solvable: the messy internal
forces, the ones nobody can measure, are guaranteed to drop out. B3's
inventory rule becomes a conservation theorem: every force has a partner,
and inside the system the partners annihilate.

**Ponder (attempt the pairing).** A ball bounces off a wall and returns
with the same speed. Attempt the conservation audit: is the ball's
momentum conserved? Is the ball-plus-wall system's? What is the external
force, and where did the momentum go?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The ball's momentum reverses, from $+mv$ to $-mv$: a change of $2mv$,
so the ball alone is not a conserved system. The wall supplies the
external impulse, and the wall-plus-Earth recoils by exactly $2mv$,
which is unmeasurably small for a wall but exactly there. Choose the
system as ball plus wall plus Earth and momentum is conserved with
nothing left over. The lesson: conservation is a claim about a chosen
boundary, and the boundary must contain every partner of every force
that acts.

</div>
</details>

**Ponder (attempt the frame).** Two carts collide. Attempt to find the
frame in which the total momentum is zero, and then attempt to say what
is special about the collision as seen from that frame: what is the same
before and after, even in an inelastic collision?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The centre-of-mass frame moves at $\mathbf{V} = \mathbf{P}/M_\text{total}$,
and in it the total momentum is zero by construction. Before the
collision the two carts approach with equal and opposite momenta; after,
they recede with equal and opposite momenta. The total stays zero at
every instant, so inelastic or not, the *shape* of the outcome is
symmetric. In an elastic collision the extra fact is that the approach
speed equals the recession speed, Huygens' rule; in a perfectly
inelastic one the two bodies end at rest in this frame, which is the
cleanest definition of "they stuck together."

</div>
</details>

:::note[Quick check]

1. (E) Compute the momentum of a $0.145\,\text{kg}$ baseball at
   $40\,\text{m/s}$, and of a $1200\,\text{kg}$ car at $2\,\text{m/s}$.
   Which is larger, and what does the comparison say about mass?
2. (E) State the impulse-momentum theorem, and compute the average force on
   a $70\,\text{kg}$ driver stopping from $15\,\text{m/s}$ in
   $0.10\,\text{s}$, then in $1.0\,\text{s}$ with an airbag.
3. (M) Derive $d\mathbf{P}/dt = \mathbf{F}_\text{ext}$ for three bodies,
   naming each internal pair that cancels.
4. (M) A $3\,\text{kg}$ cart at $4\,\text{m/s}$ hits a stationary
   $1\,\text{kg}$ cart and they lock together. Compute the final
   velocity two ways: with momentum conservation and with the
   centre-of-mass frame.
5. (M) Trap: "momentum is conserved in every collision." Decide the two
   hidden conditions the trap drops, and give a case where the law
   fails for the system as stated.
6. (M) A rocket in deep space accelerates by throwing gas backward. Decide
   which system conserves momentum, and why the rocket still
   accelerates.
7. (H) A $60\,\text{kg}$ skater pushes off a $40\,\text{kg}$ skater on
   frictionless ice; they separate at $3\,\text{m/s}$ relative. Compute
   each speed from momentum conservation plus the relative-velocity
   constraint.
8. (H) Synthesise with B2: state momentum conservation as a corollary of
   the third law, and decide what happens to the law if the third law
   were violated for a pair of particles.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $p = 5.8\,\text{kg}\,\text{m/s}$ for the ball, $2400\,\text{kg}\,
\text{m/s}$ for the car: the car's mass wins by four hundredfold, which
is why momentum measures "how hard to stop" and mass alone does not.
**2.** $J = \Delta p = 1050\,\text{N}\,\text{s}$; $F_\text{avg} =
1050/0.10 \approx 10.5\,\text{kN}$ without the bag, and
$1.05\,\text{kN}$ with it. The same impulse, a tenth of the peak force.
**3.** $\mathbf{P} = \mathbf{p}_1 + \mathbf{p}_2 + \mathbf{p}_3$; the
pairs $(1,2)$, $(1,3)$, $(2,3)$ each appear twice with opposite signs
and cancel, leaving only the three external forces. The proof is
identical for any number of bodies, which is why the law scales.
**4.** Momentum: $12 = 4v$, so $v = 3\,\text{m/s}$. Centre-of-mass
frame: $V = 12/4 = 3\,\text{m/s}$, the carts' final common velocity, and
in that frame the total momentum is zero before and after: both
routes give $3\,\text{m/s}$.
**5.** The trap drops isolation (net external force zero) and the
system boundary (the conservation holds for the *chosen* system, not
for any body inside it). A ball bouncing off a wall, with the ball as
the system, conserves nothing: the wall's impulse is external.
**6.** Rocket plus exhausted gas conserves momentum: the gas carries
backward momentum exactly equal to the rocket's forward gain. The
rocket accelerates because the gas it expels pushes on it through the
combustion chamber, an internal force that redistributes the fixed
total.
**7.** $60v_1 = 40v_2$ and $v_1 + v_2 = 3$: substituting gives
$v_1 = 1.2\,\text{m/s}$ and $v_2 = 1.8\,\text{m/s}$, the lighter skater
faster, both directions opposite.
**8.** The third law pairs the internal forces, so the corollary *is*
the third law integrated over the system. Violate the third law for one
pair and the total momentum drifts at a rate equal to the imbalance:
conservation of momentum and Newton's third law are the same statement
seen at different scales.

</div>
</details>

:::

## Worked Example: The Two Skaters

**Problem.** Two skaters stand together on frictionless ice. The $60\,
\text{kg}$ skater pushes the $40\,\text{kg}$ skater away, and they
separate with relative speed $3.0\,\text{m/s}$. Find each skater's speed
and the kinetic energy created, and name its source.

**Solution.** The system is the two skaters; the push is internal, so
total momentum stays zero:

$$
60v_1 = 40v_2, \qquad v_1 + v_2 = 3.0\,\text{m/s}
$$

Substituting $v_2 = 1.5v_1$ gives $2.5v_1 = 3.0$, so
$v_1 = 1.2\,\text{m/s}$ and $v_2 = 1.8\,\text{m/s}$. Kinetic energy
after:

$$
K = \tfrac{1}{2}(60)(1.2)^2 + \tfrac{1}{2}(40)(1.8)^2 = 43.2 + 64.8
= 108\,\text{J}
$$

Zero before, $108\,\text{J}$ after: the skaters' muscles supplied it.
Momentum conservation fixed the *distribution* of the motion; it says
nothing about the energy budget, which is C2's subject. The separation
speed is the data that closes the system, and a push of any strength
that achieves $3.0\,\text{m/s}$ gives the same speeds. $\blacksquare$

## Common Pitfalls

- **Treating momentum as a scalar.** Adding speeds without signs is
  Descartes' error: a head-on collision and a rear-end collision with
  the same speeds have different totals, because one momentum is
  negative.
- **Applying conservation to a body with an external force.** The
  bouncing ball, the braking car, the falling apple: each has a net
  external force, and each momentum changes at rate $F_\text{ext}$.
- **Confusing momentum with kinetic energy.** Momentum is a vector,
  conserved when no external impulse acts; kinetic energy is a scalar,
  conserved only in elastic collisions. A collision can conserve one,
  the other, both, or neither, depending on the system and the
  elasticity.
- **Forgetting that a collision's internal forces are unknown by
  design.** If a solution needs the impact force's magnitude, momentum
  conservation is being used wrongly: the law exists to make that
  force unnecessary.

## Cross-References

- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: the
  third law whose pairing the conservation theorem integrates.
- **[B3: Force Inventories](/course/b3-force-inventories/)**: the
  partner-naming discipline that becomes the cancellation proof.
- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the scalar
  conservation law and its own conditions.
- **[C4: Collisions](/course/c4-collisions/)**: elastic against
  inelastic, and which law each one keeps.
