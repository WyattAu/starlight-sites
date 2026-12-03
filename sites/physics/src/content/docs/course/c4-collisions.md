---
title: "C4: Collisions: Elastic, Inelastic, and What Each Conserves"
description: "One conservation law always holds and one condition decides the rest: the coefficient of restitution, the kinetic energy lost to deformation, why Newton's cradle exchanges velocities, and the ballistic pendulum that measures a bullet with momentum and energy in sequence."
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
    {"name": "C4: Collisions", "url": "https://physics.wyattau.com/course/c4-collisions/"}
  ]
}
</script>

**Recall prompts.** Before reading: Which quantity is conserved in every
collision between isolated bodies? Which is conserved only sometimes?
What number decides whether a ball bounces or splats? Failure to answer
is the signal to read closely.

**The Defect.** Collisions are taught as two recipes, one for elastic and
one for perfectly inelastic, with the coefficient of restitution left out
or mentioned in passing. Students then match problems to recipes, apply
the elastic formula to a lump of clay, and cannot say *why* the energy
disappeared or where it went. The deeper defect is that a collision has
two unknowns (the two final velocities) and one conservation law, so a
second condition is mandatory, and that condition is empirical: how much
of the relative motion the bodies give back. Naming that dial turns two
recipes into one continuum, and it turns "energy is lost" from a rule
into an accounting.

**The One-Line Reveal.** Momentum is conserved in every isolated
collision; the coefficient of restitution $e$ fixes the remaining degree
of freedom, from $e = 1$ (elastic, kinetic energy intact) through $e = 0$
(bodies stick, the maximum loss), and the lost kinetic energy is
exactly the kinetic energy of the relative motion in the centre-of-mass
frame.

**History.** Impact was the seventeenth century's hardest problem, and
Galileo got it wrong in an instructive way: he argued that the "force of
percussion" is infinite, since a hammer stopping a nail in zero time
would need infinite force, and the claim stalled a quantitative theory of
impact. The Royal Society's 1668-69 collision papers (Wallis, Wren,
Huygens) replaced force-during-impact with momentum across it, and
Newton's *Principia* (1687) defined the restitution that measures the
rebound. The measurement that made the abstraction practical was
Benjamin Robins's ballistic pendulum, published in *New Principles of
Gunnery* (1742): a bullet fired into a hanging block, the block's swing
height measured, and from it the bullet's speed, the first reliable
measurement of a projectile's velocity. Robins' instrument is this
chapter's worked example, and it is the reason artillery tables became
science rather than folklore.

## 1. Momentum Always, Plus One Condition

For two bodies colliding in one dimension with no external impulse:

$$
m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'
$$

One equation, two unknowns. The second condition is the **coefficient of
restitution**:

$$
e = \frac{v_2' - v_1'}{v_1 - v_2} = \frac{\text{separation speed}}{\text{approach speed}}
$$

$e = 1$ is perfectly elastic, the relative motion fully returned;
$e = 0$ is perfectly inelastic, the bodies move together; real materials
sit between, steel near $0.9$, rubber near $0.8$, putty at $0$. The
coefficient is a property of the pair and the impact speed, measured,
not derived: the same empirical status as friction's $\mu$, and the same
reason (it summarises microscopic processes the model does not resolve).

## 2. Where the Energy Goes

Solve the two equations and the kinetic energy change is clean in the
centre-of-mass frame, where the total momentum is zero and the two
bodies carry equal and opposite momenta. The kinetic energy there is

$$
K_\text{cm} = \tfrac{1}{2}\mu v_\text{rel}^2, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}
$$

with $\mu$ the reduced mass and $v_\text{rel}$ the relative speed. An
elastic collision returns all of it; a perfectly inelastic one returns
none, so the loss is exactly $K_\text{cm}$, independent of the frame you
watch from. The energy becomes deformation, heat, and sound: the dent in
the car, the warmth of the clay, the click of the balls. This is the
cleanest statement of why a collision can conserve momentum and lose
energy at once: momentum is a vector sum that internal forces cannot
change, while kinetic energy is a scalar that deformation can drain.

## 3. The Special Cases Worth Knowing

**Equal masses, elastic:** the two velocities exchange. A cue ball
striking a stationary ball stops dead and the target leaves at the cue
ball's speed, the fact Newton's cradle displays. **Heavy target:** a ball
bouncing off Earth returns at nearly its incoming speed, because the
recoil is negligible; the wall's momentum change is twice the ball's.
**Light target:** the projectile ploughs through nearly unchanged, which
is why a bullet's path barely bends when it clips a leaf. **Perfectly
inelastic:** the final velocity is the momentum-weighted average,
$v' = (m_1v_1 + m_2v_2)/(m_1+m_2)$, and the energy loss is largest when
the masses are comparable, because the reduced mass peaks there.

**Ponder (attempt Newton's cradle).** Five steel balls hang in a row.
Lift one and release it: one ball leaves the far side at the same speed.
Attempt to explain why the outcome is one ball at the original speed,
and why "all five leaving at a fifth of the speed" is forbidden even
though it conserves momentum.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Momentum alone permits any split: five balls at $v/5$ carries the same
total. Energy decides. The elastic collision conserves kinetic energy,
and the original energy is $\tfrac{1}{2}mv^2$; five balls at $v/5$
carry $\tfrac{1}{2}(5m)(v/5)^2 = \tfrac{1}{10}mv^2$, a tenth of the
original, which an elastic collision cannot produce. The one-ball
outcome carries exactly $\tfrac{1}{2}mv^2$. Two conservation laws
together pin the unique solution, and the cradle is a machine for
demonstrating that one law is never enough.

</div>
</details>

**Ponder (attempt the wall).** A rubber ball bounces elastically off a
stationary wall at $5\,\text{m/s}$ and returns at $5\,\text{m/s}$.
Attempt the same collision with the wall receding at $1\,\text{m/s}$:
switch to the wall's frame, use the elastic result there, and translate
back.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In the wall's frame the ball approaches at $5 - 1 = 4\,\text{m/s}$ and
leaves at $4\,\text{m/s}$ the other way (elastic, infinite mass).
Translate back: $-4 + 1 = -3\,\text{m/s}$, so the ball returns at
$3\,\text{m/s}$ rather than $5$. A receding wall takes speed, an
approaching wall adds it, and the bookkeeping is one frame change. The
same arithmetic, with a planet as the wall, is the gravity assist that
robotic probes use to gain speed without fuel.

</div>
</details>

:::note[Quick check]

1. (E) A $2\,\text{kg}$ cart at $6\,\text{m/s}$ hits a stationary
   $4\,\text{kg}$ cart and they stick. Compute the final velocity and
   the kinetic energy lost.
2. (E) The same carts collide elastically. Compute both final velocities
   from momentum plus $e = 1$, and check that kinetic energy is
   unchanged.
3. (M) Derive the perfectly inelastic loss $K_\text{cm} =
   \tfrac{1}{2}\mu v_\text{rel}^2$ for the two carts above, and compare
   with your answer to item 1.
4. (M) Compute the reduced mass for a $1\,\text{kg}$ and a
   $1000\,\text{kg}$ body, and explain why the light body's energy
   change is nearly all of the loss.
5. (M) Trap: "in an inelastic collision the momentum is lost along with
   the energy." Decide which law the trap misapplies, and give the
   ledger for a clay ball hitting a wall.
6. (M) A ball dropped from $1.0\,\text{m}$ rebounds to $0.64\,\text{m}$.
   Compute $e$ from the height ratio, and state the assumption that
   makes the ratio $e^2$.
7. (H) Two identical carts approach each other at $3\,\text{m/s}$ each and
   stick. Compute the final state, and decide which frame makes the
   answer look trivial.
8. (H) Synthesise with C1 and C2: state the three conservation statements
   this chapter uses, their conditions, and the one collision that
   conserves all three.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $v' = 12/6 = 2\,\text{m/s}$; $K_\text{before} = 36\,\text{J}$,
$K_\text{after} = 12\,\text{J}$, so $24\,\text{J}$ lost to
deformation. The tempting shortcut is conserving kinetic energy in every collision; the mistake is that only elastic collisions conserve it, and assuming so in a sticking collision manufactures phantom energy. **2.** Momentum $12 = 2v_1' + 4v_2'$ and
$v_2' - v_1' = 6$: solving gives $v_1' = -2\,\text{m/s}$ and
$v_2' = 4\,\text{m/s}$; $K_\text{after} = 4 + 32 = 36\,\text{J}$,
unchanged. **3.** $\mu = 8/6 = 1.33\,\text{kg}$,
$v_\text{rel} = 6\,\text{m/s}$, so $K_\text{cm} = \tfrac{1}{2}(1.33)(36)
= 24\,\text{J}$: the loss item 1 measured, predicted without solving
for the final velocity. **4.** $\mu = 1000/1001 \approx 1\,\text{kg}$,
so the light body carries nearly all the centre-of-mass kinetic
energy; the heavy body's share of the loss is its tiny recoil.
**5.** Momentum is never lost in an isolated collision: the clay ball
plus wall plus Earth conserves it exactly, the wall's share being
unmeasurably small but real. Energy is what the clay converts to heat,
and the two ledgers are independent. **6.** $e = \sqrt{h'/h} =
\sqrt{0.64} = 0.8$; the ratio is $e^2$ because the rebound height
scales as the square of the rebound speed, and gravity is the only
force after contact. **7.** Equal and opposite momenta sum to zero, so
they stop: $v' = 0$, all $18\,\text{J}$ lost. In the centre-of-mass
frame, which is the ground frame here, the answer is immediate.
**8.** Momentum (zero external impulse), mechanical energy (no
dissipation, every force conservative), and angular momentum (zero
external torque, C5's subject). The perfectly elastic head-on
collision of two spheres conserves all three, and real collisions
conserve momentum and angular momentum always while losing some
energy.

</div>
</details>

:::

## Worked Example: Robins' Ballistic Pendulum

**Problem.** A $10\,\text{g}$ bullet at $400\,\text{m/s}$ embeds in a
$2.0\,\text{kg}$ block hanging from light strings. Find the block's speed
just after impact, the height it rises, and the fraction of the bullet's
kinetic energy that survives.

**Solution.** Two stages, two different laws, in strict order. During
the impact the block has not moved, so the strings exert no horizontal
impulse: momentum is conserved and energy is not.

$$
v' = \frac{mv}{m + M} = \frac{0.010 \times 400}{2.010} \approx
1.99\,\text{m/s}
$$

After impact the block swings with only gravity and tension acting, both
conservative or perpendicular, so energy is conserved and momentum is
not (gravity supplies an external impulse):

$$
h = \frac{v'^2}{2g} = \frac{3.96}{19.6} \approx 0.20\,\text{m}
$$

The energy ledger: $K_\text{before} = \tfrac{1}{2}(0.010)(400)^2 =
800\,\text{J}$; $K_\text{after} = \tfrac{1}{2}(2.010)(1.99)^2 \approx
3.98\,\text{J}$. Half a percent survives, $796\,\text{J}$ went into
deforming the block and heating it. The instrument works because the
surviving fraction is small and the swing height is measurable; a
pendulum that kept the energy would swing metres and be useless as a
gauge. $\blacksquare$

## Common Pitfalls

- **Applying energy conservation through the impact.** During contact
  the bodies deform, and deformation is dissipative: momentum crosses
  the impact, energy does not, and the two stages need separate ledgers.
- **Applying the elastic formula to a sticking collision.** The elastic
  condition $e = 1$ is a claim about the material pair, and clay's is
  zero; the formula's answer (bodies passing through each other) is the
  signal that it was the wrong tool.
- **Thinking momentum is lost when energy is.** Momentum is conserved
  in every isolated collision; only the *system boundary* can remove
  it, and a wall is a boundary, not a violation.
- **Forgetting the frame.** Relative speeds, restitution, and the
  energy loss are frame-independent; individual velocities are not, and
  a "the ball stops" result is often a centre-of-mass statement wearing
  a ground-frame costume.

## Cross-References

- **[C1: Momentum](/course/c1-momentum/)**: the conservation law that
  holds through every impact.
- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the ledger
  that runs between impacts and after them.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the swing stage drawn as a well.
- **[C5: Angular Momentum](/course/c5-angular-momentum-conservation/)**:
  the third conserved quantity, and the one that keeps a spinning
  projectile steady.
