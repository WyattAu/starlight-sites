---
title: "G3: Gauss's Law: the Counting Tool"
description: "Flux as the number of field lines through a surface, the law that makes total flux depend only on enclosed charge, and the symmetry tricks that compute the field of spheres, wires, and sheets in one line - plus why a car survives lightning."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-g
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
    {"name": "Stage G", "url": "https://physics.wyattau.com/course/"},
    {"name": "G3: Gauss's Law", "url": "https://physics.wyattau.com/course/g3-gausss-law/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is electric flux? Does the
field inside a charged conductor vanish, and why? What can Gauss's
law compute directly, and what can it not? Failure to answer is the
signal to read closely.

**The Defect.** Gauss's law is quoted as $\oint \mathbf{E}\cdot
d\mathbf{A} = Q_\text{enc}/\varepsilon_0$ and demonstrated on the
sphere, after which it is forgotten. Two defects hide in that
shrunken treatment. The flux concept, a *counting* of field lines
through a surface, is skipped, so the law reads as integral-form
ritual rather than the statement it is: charge is where field lines
begin or end, so any closed surface counts exactly the charge inside,
whatever the geometry. And the law's limits are unstated: it always
holds, but it yields an explicit field only when symmetry makes
$\mathbf{E}$ constant over a chosen surface, which is why spheres,
wires, and sheets get one-line answers and a dumbbell gets an
integral.

**The One-Line Reveal.** Field lines begin on positive charge and end
on negative charge, so the flux through any closed surface equals the
enclosed charge divided by $\varepsilon_0$: move the charge inside
the surface and the flux never changes, which is why the law is a
counting tool rather than a force formula.

**History.** The theorem appeared in Joseph-Louis Lagrange's 1773
memoir on gravitational attraction and again in Carl Friedrich
Gauss's work on the potential theory of gravitating bodies (published
1813 and 1840), always for gravity before electricity: Newton's shell
theorem of D1 is the same statement for the $1/r^2$ force. Faraday's
experimental bent made flux central: he thought in tubes of force
carrying fixed "tension," and counted them crossing surfaces; James
Clerk Maxwell translated the tubes into the integral that carries
Gauss's name and gave it the fourth slot in his electromagnetic set.
The practical descendants are everywhere: coaxial cable impedance,
particle accelerator beam pipes, electrostatic precipitators, and the
Faraday cage that shields every microwave door and cable shield.

## 1. Flux, and the Counting Statement

The flux of a field through a surface is the surface integral of its
normal component:

$$
\Phi_E = \oint_S \mathbf{E} \cdot d\mathbf{A}
$$

Picture field lines: flux is proportional to the number of lines
piercing the surface, counting signs. Since lines begin on positive
charge and end on negative charge, a closed surface's net line count
is decided entirely by the charge it encloses:

$$
\oint_S \mathbf{E} \cdot d\mathbf{A} = \frac{Q_\text{enc}}{\varepsilon_0}
$$

with $\varepsilon_0 = 8.85\times10^{-12}\,\text{F/m}$ the permittivity
of vacuum. The law is exact for any surface, any charge arrangement,
static or moving; what it does not do, alone, is hand you
$\mathbf{E}$ at a point. It hands you the *total* piercing, and only
symmetry converts the total into the local value.

## 2. The Three Canonical Fields

**Sphere or point charge.** Symmetry: $\mathbf{E}$ is radial and
constant on a sphere of radius $r$. Flux is $E \times 4\pi r^2$,
so

$$
E = \frac{kQ}{r^2} = \frac{Q}{4\pi\varepsilon_0 r^2}
$$

outside any spherically symmetric charge: Coulomb's law, re-derived
in three lines. Inside a *conducting* sphere, $\mathbf{E} = 0$
everywhere, because any interior field would drive the free electrons
until it vanished; the charge rides the surface.

**Infinite line.** Cylindrical symmetry on a coaxial cylinder of
length $L$: $E \times 2\pi r L = \lambda L/\varepsilon_0$, so

$$
E = \frac{\lambda}{2\pi\varepsilon_0 r}
$$

a $1/r$ falloff, slower than the point charge's $1/r^2$, which is why
transmission-line fields reach further than a spark's.

**Infinite sheet.** Planar symmetry on a pillbox straddling the
sheet: $2EA = \sigma A/\varepsilon_0$, so

$$
E = \frac{\sigma}{2\varepsilon_0}
$$

constant: a uniform field that does not fade with distance, the
reason parallel plates (G5) make clean capacitors and why the Earth's
fair-weather field is roughly uniform near the ground.

**Ponder (attempt the invariance).** A point charge sits inside a
closed balloon, first at the centre, then squashed against the
inner wall. Attempt to see why the total flux is unchanged, even
though the local field on the near side is huge, and what the
squashed case does to the *distribution* of flux.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Field lines begin on the charge and must leave the balloon, however
it is deformed: a line that leaves eventually crosses the surface
exactly once (counting signs), so the net count is fixed at
$Q/\varepsilon_0$. At the centre the flux spreads evenly; against
the wall, most of the flux exits through the nearby patch at high
density while the far side carries little: the *total* is invariant,
the distribution moves. That invariance is why the law is a counting
statement about topology (lines start and end on charge) rather than
a formula about geometry.

</div>
</details>

**Ponder (attempt the cage).** A car is struck by lightning and its
occupants survive. Attempt the physics: why does the field inside
the metal body vanish, what does the charge do, and why do bicycle
frames and trees not offer the same protection?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The strike dumps charge on the car's skin; free electrons rearrange
until the field *inside* the conductor is zero (Gauss plus conductor
equilibrium), and the current flows around the exterior to ground.
The occupants sit in a field-free cavity: a Faraday cage, named for
Faraday's 1836 room-sized demonstration with an electrified foil
cube he sat inside. A bicycle's narrow tube offers less surrounding
metal and no enclosed cavity; a tree is a poor conductor that
explodes as sap boils. The rule is enclosure by conductor, which is
why the advice is "get into a car" and not "stand near one."

</div>
</details>

:::note[Quick check]

1. (E) Compute the flux through a sphere of radius $20\,\text{cm}$
   enclosing $+3\,\mu\text{C}$, and the flux through a cube enclosing
   the same charge.
2. (E) Derive the field of an infinite line charge from Gauss's law, and
   compute $E$ at $2\,\text{cm}$ from a line carrying $\lambda = 2\times
   10^{-7}\,\text{C/m}$.
3. (M) A uniformly charged insulating sphere of radius $R$ carries total
   $Q$. State $E$ inside and outside, and where the maximum sits.
4. (M) State why the field inside a conductor in electrostatic
   equilibrium is zero, and what that implies for where the charge
   lives.
5. (M) Trap: "Gauss's law fails for a dipole because there is no
   symmetry." Decide what is wrong in that sentence.
6. (M) Compute Earth's net charge if its fair-weather surface field is
   $E = 130\,\text{V/m}$ at $R = 6.37\times10^6\,\text{m}$.
7. (H) Decide why parallel plates with $\pm\sigma$ have field
   $\sigma/\varepsilon_0$ between them and zero outside, using
   superposition on Gauss's sheet result.
8. (H) Synthesise with D1 and G2: state what Newton's shell theorem and
   Gauss's law share, and what the field concept adds between them.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Phi = Q/\varepsilon_0 = 3\times10^{-6}/8.85\times10^{-12}
\approx 3.4\times10^5\,\text{N}\,\text{m}^2/\text{C}$, identical for
the cube: the flux counts enclosed charge and nothing else, the
chapter's whole thesis. The tempting shortcut is reading zero flux as zero field; the error is that flux measures net penetration, and a field with equal entry and exit through the surface has zero flux however strong it is. **2.** Cylinder of length $L$: $E(2\pi rL) =
\lambda L/\varepsilon_0$ gives $E = \lambda/2\pi\varepsilon_0 r$;
at $r = 0.02$: $2\times10^{-7}/(2\pi \times 8.85\times10^{-12}
\times 0.02) \approx 1.8\times10^5\,\text{N/C}$.
**3.** Outside $E = kQ/r^2$; inside $E = kQr/R^3$, growing linearly
from the centre; the maximum sits exactly at the surface, $kQ/R^2$.
**4.** Any interior field would push free electrons, so equilibrium
is reached only when it vanishes; the charge then sits entirely on
the surface, which is where the electrons collect without force.
**5.** The law never fails; what fails is the *derivation of an
explicit field* from it, since a dipole's field lacks the symmetry
to make the integral solvable. The law still holds, flux is still
$Q_\text{enc}/\varepsilon_0$ (zero for a dipole's closed surface):
holding and solving are different properties. **6.** $Q =
4\pi\varepsilon_0 R^2 E = R^2 E/k = (6.37\times10^6)^2 \times
130/8.99\times10^9 \approx 5.9\times10^5\,\text{C}$, six hundred
thousand coulombs on the whole planet, which the thunderstorms
pump and the fair-weather leak drains. **7.** Each sheet alone has
$\sigma/2\varepsilon_0$ on each side; between the plates the two
fields point the same way and add to $\sigma/\varepsilon_0$, outside
they oppose and cancel: superposition on top of the counting tool.
**8.** Both are statements that a spherically symmetric $1/r^2$
source acts as if its charge (or mass) were concentrated at the
centre, with zero field inside a uniform shell; the field concept is
what lets the same theorem be written as a surface integral and
generalize beyond spheres to every geometry at all.

</div>
</details>

:::

## Worked Example: The Coaxial Shield

**Problem.** A coaxial cable has an inner wire of radius
$a = 0.5\,\text{mm}$ carrying line charge $\lambda = 4\times
10^{-9}\,\text{C/m}$ and an outer braided shield of radius
$b = 3.0\,\text{mm}$ carrying $-\lambda$. Compute the field between
them, the field outside the shield, and the field inside the inner
wire's copper.

**Solution.** Between $a < r < b$, a coaxial cylinder encloses the
inner wire's charge only:

$$
E = \frac{\lambda}{2\pi\varepsilon_0 r} =
\frac{4\times10^{-9}}{2\pi(8.85\times10^{-12})\,r}
= \frac{71.9}{r}\,\text{N/C}\quad (r\ \text{in m})
$$

so at $1\,\text{mm}$ radius the field is about $7.2\times10^4\,
\text{N/C}$. Outside the shield, any enclosing cylinder captures
$\lambda - \lambda = 0$: the field is zero, the shield's interior
charge and its own induced charge canceling exactly. Inside the solid
inner wire, conductor equilibrium demands zero. The cable's whole
design is Gauss's law: the signal lives in the annulus, the outside
world sees nothing, and the shield that carries away interference is
a counting statement made into hardware. $\blacksquare$

## Common Pitfalls

- **Expecting Gauss's law to solve everything.** It always holds and
  rarely solves: without symmetry (constant $E$ over a simple
  surface), the integral is a statement, not a computation.
- **Enclosing charge that is not there.** The right-hand side counts
  only charge *inside* the surface; a charge resting on the surface
  is the boundary case that trick questions use.
- **Assuming the field inside any charged object is zero.** Zero
  inside *conductors* at equilibrium; inside a uniformly charged
  insulating sphere the field grows linearly, and the two cases are
  distinguished by whether charge is free to move.
- **Confusing flux with field.** Flux is field times area times
  alignment, a count through a surface; the field at a point is the
  local arrow, and the law relates the integral of one to the charge
  of the other.

## Cross-References

- **[G2: Coulomb's Law](/course/g2-coulombs-law/)**: the law Gauss
  re-derives for spheres.
- **[D1: Apple and Moon](/course/d1-apple-and-moon/)**: the shell
  theorem, Gauss's gravitational ancestor.
- **[G5: Capacitors](/course/g5-capacitors-and-dielectrics/)**: the
  parallel-plate field this chapter built.
- **[Stage H: Magnetism and Maxwell](/hub/)**: the first of the four
  equations, with the magnetic analogue to come.
