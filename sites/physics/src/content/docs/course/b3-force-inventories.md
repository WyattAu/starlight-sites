---
title: "B3: Force Inventories and Free-Body Diagrams"
description: "The discipline that makes Newton's second law usable: isolate one body, inventory every force acting on it and nothing else, choose axes that make the bookkeeping light - and the classic errors (extra forces, cancelled pairs, invented centrifugal) that the diagram exists to kill."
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
    {"name": "B3: Force Inventories", "url": "https://physics.wyattau.com/course/b3-force-inventories/"}
  ]
}
</script>

**Recall prompts.** Before reading: What does a free-body diagram contain
and what does it deliberately exclude? What two questions decide whether
a force belongs in an inventory? Why can third-law pairs never cancel
inside one diagram? Failure to answer is the signal to read closely.

**The Defect.** Given a problem, the untrained hand reaches for a
formula: "incline, so $mg\sin\theta$." The formula is the *last* line
of a disciplined process, and skipping to it is why physics problems
feel like sorcery. The process is an inventory: isolate the one body
whose motion you want, list every force acting *on* it, draw them as
arrows on a bare representation of the body, and only then write
$\sum \mathbf{F} = m\mathbf{a}$ per axis. The defect has two failure
modes, both common: **missing forces** (forgetting the normal force on
an incline) and **invented forces** (adding "the force of motion" or a
centrifugal push that no partner body provides).

**The One-Line Reveal.** The free-body diagram is disciplined
ignorance: one body, every force acting *on* it, and nothing else in
the universe exists while the diagram is open.

**History.** The inventory principle is Jean le Rond d'Alembert's: his
*Traité de dynamique* (1743) formulated dynamics as the balance of
applied forces on each body, the ancestor of the modern diagram. The
free-body diagram itself hardened into engineering standard practice in
the nineteenth-century strength-of-materials tradition, where a bridge
member's life depends on getting every force in the list and nothing
else. D'Alembert also carries this chapter's warning: his principle is
taught with diagrams missing, and generations of students have proven
that the principle without the diagram is a rumour.

## 1. The Inventory Rules

Three questions decide whether a force belongs:

1. **Does something touch the body?** Contact requires touching: a
   surface contributes a normal force and possibly friction; a rope
   contributes tension along itself. No contact, no contact force.
2. **Does something act at a distance?** Gravity always (mass), electric
   fields when charged. Distance forces need no touching and never
   switch off.
3. **Can you name the pair partner?** Every force on the list is half
   of a third-law pair: the normal force's partner is the body pushing
   down on the surface, friction's partner is friction on the other
   surface. If no partner body can be named, the force is invented.

The rules kill the classics. "The force of motion" has no partner body
and no touch: invented. "Centrifugal force" in a static inventory has
no partner: it belongs to rotating-frame bookkeeping (chapter B5), not
to an inertial diagram. And the body's own third-law reactions, the
force it exerts on the rope or the table, are *excluded*: they act on
other bodies and belong to other inventories.

## 2. The Standard Setups

**Block on an incline**, frictionless first. Inventory on the block:
weight $mg$ down, normal force $N$ perpendicular to the surface. Choose
axes *along and perpendicular to the slope*, not horizontal-vertical:
then the motion lives on one axis only. Perpendicular:
$N = mg\cos\theta$ (no motion that way). Along:
$mg\sin\theta = ma$, so $a = g\sin\theta$, independent of mass. The
axis choice is not cheating: A5 certifies coordinate freedom, and
choosing axes that align with the motion is the freedom spent well.

**Hanging mass.** Inventory: weight down, tension up along the rope.
Statics gives $T = mg$. Two ropes at angles: two tension unknowns, two
axis equations, solvable, the warehouse of first-year statics.

**The Atwood machine.** Two masses $m_1 > m_2$ over a pulley, one rope.
Inventory each mass separately: $m_1$ has tension up, weight down,
accelerating down; $m_2$ has tension up, weight down, accelerating up.
Same tension throughout (massless rope, frictionless pulley), same
magnitude of acceleration. Solving: $a = (m_1 - m_2)g/(m_1 + m_2)$ and
$T = 2m_1 m_2 g/(m_1 + m_2)$: the tension is *less* than either weight,
which surprises everyone the first time.

**Ponder (attempt the pairing).** A book rests on a table. The table
pushes up on the book with normal force $N = mg$; the book's weight is
also $mg$ downward. Attempt the claim "the normal force and the weight
cancel, so the book is in equilibrium, but then what pushes on the
table?" and locate every third-law partner in the full set.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The cancellation is real but the pairing is wrong. The forces cancelling
*in the book's inventory* are weight (Earth on book) and normal (table
on book): they happen to be equal here but are NOT third-law partners,
one is gravitational, one is contact. The book's weight pairs with the
book pulling *Earth* upward; the normal pairs with the book pushing
down *on the table*. The table feels that push, plus Earth's pull on
the table itself, balanced by the floor: four bodies, four inventories,
every force partnered across bodies and none cancelled within one.

</div>
</details>

**Ponder (attempt the axes).** On the $30^\circ$ incline, attempt the
same problem twice: once with horizontal-vertical axes, once with
slope axes. Count how many force components each choice needs, and
decide what the axis-choice rule should be.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Horizontal-vertical: the normal force needs resolving, the weight is
clean, and *both* axes carry motion and unknowns, two coupled
equations. Slope axes: weight resolves into $mg\sin\theta$ (along)
and $mg\cos\theta$ (perpendicular), the normal is already on-axis,
and the perpendicular equation is solved by inspection
($N = mg\cos\theta$) before any algebra. The rule: point one axis
along the acceleration. The physics is identical; the bookkeeping is
not, and A5 certified exactly this freedom.

</div>
</details>

:::note[Quick check]

1. (E) State the three inventory questions, and use them to reject "the
   force of motion" as a candidate force.
2. (E) A box slides down a rough incline. List every force in the box's
   inventory, naming each force's pair partner.
3. (M) Trap: "the normal force and gravity are third-law partners, since
   they are equal and opposite." Decide the two separate errors.
4. (M) For the Atwood machine with $m_1 = 3\,\text{kg}$ and
   $m_2 = 2\,\text{kg}$, compute the acceleration and the tension.
5. (M) Why does the tension survive unchanged along a massless rope over a
   frictionless pulley, and what would a massive rope change?
6. (M) On a $30^\circ$ frictionless incline, compute the acceleration and
   the normal force per kilogram, and decide which axis choice shortens
   the work.
7. (H) A student's free-body diagram of a car turning a corner includes an
   outward "centrifugal force." Apply the inventory questions to it,
   and state what the correct inward force is.
8. (H) Synthesise with B2: why does every inventory terminate in exactly
   the question "what is the partner body?", and which of Newton's laws
   makes that question mandatory?

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Touch? Distance action? Nameable partner? "The force of motion"
fails all three: nothing touches, no field supplies it, no partner body
exists, it is a name for inertia misread as a push. The tempting shortcut is adding ma as a force on the free-body diagram; the mistake is that ma is the result of the sum, not a member of it, and writing it in double-counts the physics. **2.** Weight
$mg$ down (partner: box pulls Earth up); normal $N$ perpendicular out
of the surface (partner: box presses into the incline); friction $f$
up the slope, opposing sliding (partner: box drags down the slope on
the incline). Three forces, three partners, three other bodies.
**3.** Error one: equal-and-opposite is not the third law's definition,
the pair must act on different bodies. Error two: weight is
gravitational and normal is contact; a gravitational-contact pair would
be the same *kind* of force on the two bodies, and these are not even
the same kind. **4.** $a = (m_1 - m_2)g/(m_1 + m_2) = (1/5)g \approx
1.96\,\text{m/s}^2$; $T = 2m_1 m_2 g/(m_1 + m_2) = 2.4g \approx
23.5\,\text{N}$, less than either hanging weight: the system's
acceleration is what keeps the tension honest. **5.** A massless rope
transmits force without costing any: net force on zero mass must be
zero, so tension is the same at every point. A real rope's weight and
inertia make tension vary along it, which is why heavy crane cables
have thick low ends. **6.** $a = g\sin 30^\circ \approx
4.9\,\text{m/s}^2$; $N = g\cos 30^\circ \approx 8.5\,\text{N
per kg}$. Slope-aligned axes: the perpendicular equation solves by
inspection and the motion equation needs one resolved component only.
**7.** No touching, no distance law, no partner: the outward push is
invented. The correct inventory has the seat, door, or friction
pushing inward, and the "outward force" is the body's inertia seen
from a rotating frame, chapter B5's subject. **8.** Because the third
law makes every force half of a pair, the partner's identity is the
audit that separates real forces from invented ones: the law that
pairs the forces is the same law that polices the inventory.

</div>
</details>

:::

## Worked Example: The Incline Gains Friction

**Problem.** The $30^\circ$ incline now has $\mu_k = 0.30$ with the
block sliding down. Compute the acceleration, and decide what
coefficient would hold the block at constant speed.

**Solution.** Inventory: weight, normal, friction *up* the slope
(kinetic, opposing downward sliding). Along the slope:
$mg\sin\theta - \mu_k N = ma$ with $N = mg\cos\theta$, so

$$
a = g(\sin\theta - \mu_k\cos\theta) = 9.81(0.500 - 0.30 \times
0.866) \approx 9.81 \times 0.240 \approx 2.35\,\text{m/s}^2
$$

down the slope. Constant speed needs $a = 0$, that is
$\tan\theta = \mu_k$, so $\mu_k = \tan 30^\circ \approx 0.58$:
the sliding angle, which is how coefficients are actually measured.
$\blacksquare$

## Common Pitfalls

- **Inventing forces to explain motion.** Every force in the inventory
  must pass the three questions; "it is moving, so there is a force"
  is the Aristotelian relic B2 buried.
- **Cancelling third-law pairs inside one diagram.** The pairs act on
  different bodies; the diagram's job is one body, and the partner is
  always someone else's problem.
- **Using horizontal-vertical axes on inclines out of habit.** Legal
  but costly: slope axes solve half the problem by inspection.
- **Drawing the diagram after choosing the formula.** The diagram *is*
  the solution's skeleton; the formula is its last line.

## Cross-References

- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: the
  laws the inventory serves, and the pairing that polices it.
- **[B1: Kinematics](/course/b1-kinematics/)**: the $\mathbf{a}$ the
  inventory feeds.
- **[B4: Friction](/course/b4-friction/)**: the next chapter gives
  $f = \mu N$ its mechanism.
- **[A5: Vectors](/course/a5-vectors-and-coordinate-freedom/)**: the
  coordinate freedom the axis choice spends.
