---
title: "G2: Coulomb's Law and the Electric Field"
description: "The inverse-square law measured with a torsion balance in 1785, verified to sixteen decimals since: the force between charges, the field as Faraday's invention that replaced action at a distance, and the 10-to-the-36 comparison with gravity."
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
    {"name": "G2: Coulomb's Law", "url": "https://physics.wyattau.com/course/g2-coulombs-law/"}
  ]
}
</script>

**Recall prompts.** Before reading: how does the force between two
charges depend on their separation? How much stronger is electricity
than gravity? What is an electric field, and why introduce it when
forces suffice? Failure to answer is the signal to read closely.

**The Defect.** Coulomb's law is presented as a formula with a
constant, and two ideas that make electromagnetism learnable are
skipped. The first is the field: students compute forces between
pairs of charges and never meet the invention that freed physics from
action at a distance, the idea that a charge fills space with a
condition, and a second charge responds to the *local* condition
wherever it is. Without the field, superposition (G3's Gauss law,
Maxwell's equations, and light itself) has no language. The second
skip is the comparison with gravity: students memorise that
electricity is stronger without absorbing how much stronger, and what
that strength costs (charge neutrality's strictness).

**The One-Line Reveal.** The force between two charges obeys the same
inverse square as gravity, but a trillion trillion trillion times
stronger for equal sources; the field $\mathbf{E} = \mathbf{F}/q$
turns each charge into the author of a condition filling all space,
and other charges read the condition locally.

**History.** Charles-Augustin de Coulomb established the law in 1785
with a torsion balance of his own design, measuring the force's
dependence on charge and separation to a few per cent; Henry
Cavendish had verified the inverse square indirectly with spherical
shells around 1772 but never published, and Maxwell edited the
notebooks a century later. The law's exponent has since been tested
to about one part in $10^{16}$ (Williams, Faller, and Hill, 1971),
making Coulomb's law among the best-verified statements in physics;
a power different from $2$ would give the photon a nonzero mass,
which is what the precision experiment actually constrains. The field
concept is Michael Faraday's: self-taught, bookbinder's apprentice,
suspicious of action at a distance, he drew *lines of force* filling
space and insisted that influence travels through the space between,
at finite speed. James Clerk Maxwell put Faraday's pictures into
equations, and the field became the deepest object in physics: light,
Stage H's subject, is a field wave.

## 1. The Law and Its Strength

For point charges $q_1$ and $q_2$ separated by $r$:

$$
F = k\,\frac{|q_1 q_2|}{r^2}, \qquad k = \frac{1}{4\pi\varepsilon_0}
= 8.99\times10^9\,\text{N}\,\text{m}^2/\text{C}^2
$$

attractive for opposite signs, repulsive for like, directed along the
line between them. Compare gravity $F = Gm_1m_2/r^2$: same
structure, different strength. For two protons at any distance the
ratio is

$$
\frac{F_\text{elec}}{F_\text{grav}} = \frac{k e^2}{G m_p^2}
\approx 1.2\times10^{36}
$$

a factor of a trillion trillion trillion. Gravity governs the cosmos
only because bulk matter is electrically neutral: every atom cancels
its electrons against its nucleus to one part in $10^{36}$, and the
slightest imbalance would overpower the planet's gravity. That
neutrality's precision is itself a fact to explain, and Stage L's
atomic structure is the answer's outline.

## 2. The Field: Influence as a Local Condition

Define the electric field at a point as the force a small test
charge would feel there, per unit charge:

$$
\mathbf{E} = \frac{\mathbf{F}}{q_\text{test}}, \qquad
\mathbf{E}_\text{point} = k\frac{q}{r^2}\,\hat{\mathbf{r}}
$$

The test charge must be small enough not to disturb the sources. The
field is a *vector field*: an arrow at every point of space,
assembled by superposition (vectors add). Field lines are the
visualization: they start on positive charge, end on negative, never
cross, and their density encodes the magnitude. Faraday's lines were
mocked as mathematics-free pictures until they predicted everything
G3's Gauss law counts: the field's power is locality, a charge
responds to the field *at its own position*, and nothing needs to
reach across space, which is the door Stage H opens onto waves.

**Ponder (attempt the invention).** Forces between charges work fine
for two charges. Attempt to compute the force on a charge when a
million charges surround it, then attempt the same computation with
fields, and decide what the field concept bought.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

With forces: a million pairwise terms, each with its own distance
and direction, an $N$-body accounting that grows worse as bodies are
added. With fields: each source contributes its $\mathbf{E}$ at the
target point, the vectors add once, and the target responds to the
sum. The field decouples the problem into two halves: sources build
fields (any number of them), and each charge responds locally. The
decoupling is what lets G3 count flux instead of pairs and what lets
Stage H write four equations for all of electromagnetism: the field
is not a convenience, it is the object the deeper theory is about.

</div>
</details>

**Ponder (attempt the comparison).** Attempt to explain why gravity,
a trillion trillion trillion times weaker, rules galaxies while
electricity rules atoms and gloves. What does bulk neutrality
accomplish, and what breaks it?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Neutrality cancels electricity's strength: at one part in $10^{36}$,
cancellation makes residual gravity the only long-range player left
standing, which is why planets and galaxies obey Newton and Kepler.
Electricity wins at every scale where charge imbalances exist: atoms
(binding electrons), surfaces (the balloon), lightning (cloud charge
separation). What breaks neutrality: friction transfers surface
electrons, radiation tears charges off atoms, batteries pump them.
The two forces are not competitors but tenants of different floors:
electricity on the small and surface scales where imbalance lives,
gravity on the large scales where neutrality is enforced.

</div>
</details>

:::note[Quick check]

1. (E) Compute the force between charges $+2\,\mu\text{C}$ and
   $-3\,\mu\text{C}$ at $5\,\text{cm}$, and state its direction.
2. (E) Compute the electric field $1.0\,\text{cm}$ from a point charge of
   $+5\,\text{nC}$, and the force on an electron placed there.
3. (M) Two charges of $+1\,\mu\text{C}$ sit $10\,\text{cm}$ apart. Compute
   the field at the midpoint, and decide why the answer is zero.
4. (M) State the three rules of field lines, and what property of the
   field each encodes.
5. (M) Trap: "the electric field at a point depends on the test charge
   used to measure it." Decide the error, and the role of the test
   charge's smallness.
6. (M) Compute the electron-proton force in hydrogen at the Bohr radius
   $5.29\times10^{-11}\,\text{m}$, and the electron's acceleration.
7. (H) Decide why the inverse-square exponent's precision matters, and
   what a deviation would imply about light.
8. (H) Synthesise with B2 and G1: state Coulomb's law as the third law
   applied to charges, and identify what G1's polarization does to
   the "two-body" assumption.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $F = 8.99\times10^9 (2\times10^{-6})(3\times10^{-6})/(0.05)^2
= 8.99\times10^9 \times 6\times10^{-12}/2.5\times10^{-3} \approx
21.6\,\text{N}$, attractive, along the line joining them: the force
of a few kilograms' weight from millionths of a coulomb, electricity's
strength made visible. The tempting shortcut is applying the point-charge law to a distribution without integrating; the mistake is that the law is for points, and the integral is what sums the contributions correctly. **2.** $E = 8.99\times10^9 \times 5\times
10^{-9}/(0.01)^2 = 4.5\times10^5\,\text{N/C}$ outward; on an
electron, $F = eE = 1.602\times10^{-19} \times 4.5\times10^5 \approx
7.2\times10^{-14}\,\text{N}$, inward toward the positive charge.
**3.** The two fields are equal in magnitude ($k q/r^2$ each,
$r = 5\,\text{cm}$) and opposite in direction, so they cancel
exactly: zero. Superposition's cleanest display. **4.** Lines start
on positive and end on negative charge (they encode where the field
is sourced), never cross (the field has one direction at each
point), and crowd where the field is strong (density is magnitude).
**5.** The field is defined *per unit charge*, a property of the
source distribution at that point; the test charge's role is only to
sample it, and it must be small so its own field does not move the
sources it is measuring. **6.** $F = ke^2/r^2 = 8.99\times10^9
\times 2.566\times10^{-38}/(2.80\times10^{-21}) \approx 8.2\times
10^{-8}\,\text{N}$; acceleration $F/m_e \approx 9\times10^{22}\,
\text{m/s}^2$, about $10^{22}$ times surface gravity: the binding
that makes chemistry possible. **7.** A non-$2$ exponent would give
the photon mass, light would travel at speeds depending on
frequency, and magnetic phenomena would change: the $10^{16}$
precision is really a measurement of the photon's masslessness.
**8.** The force on $q_1$ from $q_2$ is equal and opposite to the
force on $q_2$ from $q_1$, Coulomb's version of Newton's third law,
with the same instant-pair structure B2 noted; and G1's polarization
means the "two charges" of the law are rarely alone, since nearby
neutral matter rearranges and modifies the field, which is why
dielectrics (G5) enter the story.

</div>
</details>

:::

## Worked Example: The Hydrogen Atom's Glue

**Problem.** In the Bohr model, hydrogen's electron orbits its proton
at $r = 5.29\times10^{-11}\,\text{m}$. Compute the Coulomb force, the
electron's orbital speed, and the comparison with gravity between
the same pair.

**Solution.** The force:

$$
F = k\frac{e^2}{r^2} = 8.99\times10^9 \times
\frac{(1.602\times10^{-19})^2}{(5.29\times10^{-11})^2} \approx
8.2\times10^{-8}\,\text{N}
$$

Setting this as the centripetal force (B5's demand), with electron
mass $m_e = 9.11\times10^{-31}\,\text{kg}$:

$$
v = \sqrt{\frac{Fr}{m_e}} = \sqrt{\frac{8.2\times10^{-8} \times
5.29\times10^{-11}}{9.11\times10^{-31}}} \approx 2.2\times10^6\,
\text{m/s}
$$

under $7\%$ of light speed. Gravity between the same pair:
$F_g = Gm_em_p/r^2 \approx 3.6\times10^{-47}\,\text{N}$, a factor of
$2\times10^{39}$ weaker: the atom is an electric object with gravity
as a rounding error, which is why chemistry never needed
gravitation and why the cosmos's neutrality (G1) is the fact that
lets gravity run the sky while electricity runs everything small.
$\blacksquare$

## Common Pitfalls

- **Forgetting the inverse-square's direction.** The force acts along
  the line between charges; adding magnitudes without directions
  produces wrong superpositions.
- **Confusing field with force.** The field is force *per unit
  charge*, a property of space; the force on a specific charge is
  field times that charge, and the test charge does not change the
  field.
- **Treating field lines as physical objects.** They are a
  visualization with rules; the density-to-magnitude encoding is the
  content, and G3 will count flux without drawing a single line.
- **Applying Coulomb's law inside matter.** The law is for point
  charges in vacuum; molecules' polarizability (G5's dielectrics)
  modifies the field inside materials.

## Cross-References

- **[G1: Charge](/course/g1-charge/)**: the quantity the law acts on.
- **[B5: Circular Motion](/course/b5-circular-motion/)**: the
  centripetal role Coulomb's force plays in atoms.
- **[G3: Gauss's Law](/course/g3-gausss-law/)**: the counting tool
  the field makes possible.
- **[Stage H: Magnetism and Maxwell](/hub/)**: the field concept
  grown into four equations and light.
