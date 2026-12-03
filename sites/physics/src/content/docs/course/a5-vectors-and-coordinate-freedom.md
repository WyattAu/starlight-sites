---
title: "A5: Vectors and Coordinate Freedom"
description: "Vectors as geometric objects rather than coordinate tuples: the dot and cross products as geometry, why changing coordinates changes nothing physical, and the coordinate-free habit that makes later chapters readable."
date: 2026-11-28T00:00:00+00:00
tags:
  - physics
  - course
  - stage-a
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
    {"name": "Stage A", "url": "https://physics.wyattau.com/course/"},
    {"name": "A5: Vectors and Coordinate Freedom", "url": "https://physics.wyattau.com/course/a5-vectors-and-coordinate-freedom/"}
  ]
}
</script>

**Recall prompts.** Before reading: Is a vector its three components?
What does the dot product measure geometrically? Why does the cross
product return a vector *perpendicular* to its two inputs, and who
decided the handedness? Failure to answer is the signal to read
closely.

**The Defect.** School vectors are taught as triples of numbers:
$\mathbf{v} = (3, -1, 2)$, with addition as coordinate-wise arithmetic.
The triple is a *description*, not the object: rotate the coordinate
axes and the triple changes while nothing physical has happened. The
object is the arrow in space, with magnitude and direction, existing
before and independent of any axis anyone draws. The defect has real
cost: students who identify the vector with its tuple cannot tell which
statements are physical (same arrow) and which are artefacts (same
tuple, different axes). A1's map-territory discipline, applied here:
the coordinates are the map, the arrow is the territory.

**The One-Line Reveal.** A physical statement must survive a change of
coordinates: learn to write vectors as arrows and equations as relations
between arrows, and the physics stops depending on where you drew your
axes.

**History.** The arrow idea is older than its algebra: Aristotle spoke
of directed quantities, and Galileo's parabola construction (1638)
decomposed projectile motion into independent horizontal and vertical
parts, the first coordinate split in physics. The algebra is
nineteenth-century: William Rowan Hamilton's quaternions (1843) carried
a four-dimensional product that contained the modern dot and cross
products inside it, and Josiah Willard Gibbs and Oliver Heaviside
(1880s) stripped the useful three-dimensional pieces out, over
Hamiltonians' objections, into the vector analysis every physics course
now uses. Gibbs's 1881 lecture notes defined the notation this chapter
borrows. The handedness of the cross product, right-hand rule rather
than left, is a convention of that extraction: nature does not care,
but the sign in every torque and magnetic-force calculation follows it.

## 1. The Dot Product: Geometry Measuring Projection

The dot product of two arrows is a *number*:
$\mathbf{a} \cdot \mathbf{b} = ab\cos\theta$, where $\theta$ is the
angle between them. Geometrically it is one thing: the length of one
arrow times the length of the other's shadow cast along it. In
coordinates it is $a_x b_x + a_y b_y + a_z b_z$, and the two
definitions agree by the law of cosines; the geometric reading is the
one that survives axis changes.

Three consequences do physics' work: $\mathbf{a} \cdot \mathbf{b} = 0$
means perpendicularity (no shadow); $\mathbf{a} \cdot \mathbf{a} = a^2$
is Pythagoras; and the projection operation extracts the part of one
vector along another, which is how work in mechanics ($W =
\mathbf{F} \cdot \mathbf{d}$) keeps only the force that helps along the
motion. The dot product is also the tool for *testing coordinate
statements*: if an equation's value changes when you rotate the axes,
the equation was describing the axes, not the physics.

## 2. The Cross Product: Geometry Measuring Oriented Area

The cross product $\mathbf{a} \times \mathbf{b}$ is an arrow:
magnitude $ab\sin\theta$ (the area of the parallelogram the two arrows
span), direction perpendicular to both inputs, handedness fixed by the
right-hand rule. It encodes rotation and orientation, which is why
torque ($\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F}$), magnetic
force ($q\mathbf{v} \times \mathbf{B}$), and angular momentum
($\mathbf{L} = \mathbf{r} \times \mathbf{p}$) are all cross products:
each is a quantity that cares about the *plane* of two arrows and the
direction of circulation within it.

Two properties do the work. Anticommutativity,
$\mathbf{a} \times \mathbf{b} = -\mathbf{b} \times \mathbf{a}$,
swapping the inputs flips the arrow, which is how the algebra remembers
which way the circulation goes. And in components,
$(\mathbf{a} \times \mathbf{b})_z = a_x b_y - a_y b_x$, the determinant
pattern that Chapter 17's Jacobians will reuse. The right-hand rule is
a *decision*, inherited from Gibbs, not a fact of nature: a mirror
world computes with the left rule and all its physics still works, with
every cross product's sign flipped consistently.

**Ponder (attempt the invariance test).** The statement "$v_x = 5$"
describes a particle. Attempt to break it: rotate the axes and watch it
become false while the particle's motion is unchanged. Then attempt to
rewrite it as a statement that survives: what form must physical laws
take?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Rotate the axes by ninety degrees and the same motion reads $v_x = 0$,
$v_y = 5$: the component statement described the axis, not the motion.
The surviving form names the arrow and its relation to other arrows:
$\mathbf{v}$ points along the x-axis *of the room*, a relation between
the velocity arrow and a physical direction (the room's wall), written
$\mathbf{v} \parallel \hat{\mathbf{x}}_\text{room}$. Physical laws take
this form: relations between arrows and physical directions, invariant
under coordinate choice. Laws that cannot be written this way are
describing the map.

</div>
</details>

**Ponder (attempt the dot-product test).** Attempt to use the dot
product to decide whether two arrows are perpendicular without
measuring any angle, then use it to find the angle between the space
diagonal of a cube ($\mathbf{d} = (1,1,1)$) and its face diagonal
($\mathbf{f} = (1,1,0)$), and give the angle.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Perpendicularity test: $\mathbf{a} \cdot \mathbf{b} = 0$, no protractor
needed. For the diagonals: $\mathbf{d} \cdot \mathbf{f} = 1 + 1 + 0 =
2$, and $d = \sqrt{3}$, $f = \sqrt{2}$, so $\cos\theta = 2/(\sqrt{3}
\sqrt{2}) = 2/\sqrt{6} \approx 0.816$: $\theta \approx 35.3°$. The
computation ran in one coordinate system, but the angle it returned is
a geometric fact: any axes agree, which is exactly the invariance test
passed.

</div>
</details>

:::note[Quick check]

1. (E) State the defect in identifying a vector with its coordinate triple,
   using an axis rotation as the witness.
2. (E) Compute $\mathbf{a} \cdot \mathbf{b}$ for $\mathbf{a} = (2, 0, 1)$
   and $\mathbf{b} = (0, 3, 0)$, and state the geometric verdict.
3. (M) Why is the cross product's right-hand rule a convention rather than
   a fact of nature, and what would break in a mirror world?
4. (M) Compute the area of the parallelogram spanned by
   $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (1, 1, 0)$ via the cross
   product.
5. (M) Trap: "the cross product's magnitude $ab\sin\theta$ gives the
   component of $\mathbf{b}$ perpendicular to $\mathbf{a}$." Decide
   what it actually measures, and what operation measures projections.
6. (M) Decompose a projectile's motion into horizontal and vertical parts
   (Galileo's split), and decide which parts influence each other under
   gravity.
7. (H) Apply the invariance test: which of these survives an axis rotation,
   and why: "$\mathbf{F} \cdot \mathbf{v} = 5\,\text{W}$" versus
   "$F_x = 5\,\text{N}$"?
8. (H) Synthesise with A1: coordinate freedom is the map-territory rule
   for algebra. Decide what the "territory" of a vector equation is,
   and what habit makes later chapters' coordinate-free statements
   readable.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Rotating the axes changes every component of
$\mathbf{v} = (3, -1, 2)$ while the arrow, magnitude and direction in
the room, changes not at all: the triple describes the arrow relative
to a frame, and the frame is not part of the physics. **2.**
$\mathbf{a} \cdot \mathbf{b} = 0 + 0 + 0 = 0$: the arrows are
perpendicular, no angle measured. **3.** Gibbs's extraction fixed the
right-hand rule; a mirrored physics would use the left rule with every
cross product flipped consistently, and no measurement inside that
world would disagree. What breaks is cross-system bookkeeping: signs
of torques and magnetic forces flip, so the convention must be
declared once and honoured everywhere. **4.**
$\mathbf{a} \times \mathbf{b} = (0, 0, 1)$, magnitude 1: unit area,
and the direction $\hat{\mathbf{z}}$ is the right-hand circulation
from $\mathbf{a}$ to $\mathbf{b}$. **5.** $ab\sin\theta$ measures the
*area* of the parallelogram the arrows span, not any component; the
projection-measuring operation is the dot product, whose result is the
shadow length $b\cos\theta$. The trap swaps the two products' jobs.
**6.** Horizontal: constant $\mathbf{v}_x$, no force. Vertical: constant
downward $g$. The parts influence each other not at all under uniform
gravity, which is why the trajectory is a parabola: the two
independent motions, composed. **7.** The first survives: a dot
product of two arrows is a number agreed by all rotated frames (power,
5 watts in any axes). The second is a component statement, frame-bound:
rotate and it reads differently. Test every physics sentence by asking
what survives a rotation. **8.** The territory is the relation between
arrows: force along displacement, velocity perpendicular to radius,
fields crossed with each other. The habit that makes coordinate-free
physics readable: read every equation first as geometry between arrows,
then, only if a number is needed, choose axes and compute, choosing
the axes that make the bookkeeping lightest.

</div>
</details>

:::

## Worked Example: Work Along a Slope, Two Ways

**Problem.** A crate is dragged $5\,\text{m}$ up a $30^\circ$ slope
by a force $F = 200\,\text{N}$ applied along the slope. Compute the
work done, once by projection and once by components, and confirm the
coordinate-freedom claim.

**Solution.** Geometrically:
$W = \mathbf{F} \cdot \mathbf{d} = Fd\cos\theta$ with
$\theta = 0$ (force parallel to displacement along the slope):
$W = 200 \times 5 \times 1 = 1000\,\text{J}$. In components with
$x$ along the slope: $\mathbf{F} = (200, 0)$,
$\mathbf{d} = (5, 0)$, dot product $200 \times 5 = 1000\,\text{J}$.
With $x$ horizontal instead: $\mathbf{F} = (200\cos 30^\circ,
200\sin 30^\circ)$, $\mathbf{d} = (5\cos 30^\circ, 5\sin
30^\circ)$, dot product $= 1000(\cos^2 30^\circ + \sin^2 30^\circ)
= 1000\,\text{J}$. Three coordinate choices, one answer: the work is
a geometric fact, and the algebra's agreement across frames is the
invariance test passing in real time. $\blacksquare$

## Common Pitfalls

- **Identifying the arrow with its triple.** The triple is a view; the
  arrow is the thing. Asking "what are the components?" before "what is
  the geometry?" inverts the relationship and makes rotation questions
  unanswerable.
- **Forgetting the handedness convention.** The right-hand rule is
  declared, not discovered: mixing left- and right-handed signs across
  a calculation silently reverses torques and magnetic forces.
- **Dotting when you mean crossing.** The dot product asks "how much
  along?"; the cross product asks "how much circulation in which
  plane?" Work, power, and projections take dots; torque, magnetic
  force, and angular momentum take crosses.
- **Choosing awkward axes and then blaming the algebra.** You are free
  to choose axes: pick the frame where forces align or cancel, and let
  the coordinate freedom this chapter certifies do your work for you.

## Cross-References

- **[A1: What Physics Asks](/course/a1-models-not-truths/)**: the
  map-territory rule, now applied to algebra.
- **[A2: Units and Dimensions](/course/a2-units-and-dimensions/)**: the
  type system vectors carry alongside their directions.
- **[Stage B: Motion and Force](/hub/)**: the next stage, where these
  arrows start moving.
- **[The Course Map](/hub/)**: Stage A's place in the dependency order.
