---
title: "H2: Ampere's Law and Magnetic Fields"
description: "The Biot-Savart law of October 1820 and Ampere's line integral that counts encircled current: straight wires, solenoids, and the iron multiplier, the magnetic field's closed loops with no monopoles, and the MRI magnet's superconducting arithmetic."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-h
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
    {"name": "Stage H", "url": "https://physics.wyattau.com/course/"},
    {"name": "H2: Ampere's Law", "url": "https://physics.wyattau.com/course/h2-amperes-law/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does the magnetic field
around a straight wire look like? Do magnetic field lines ever end?
What does iron do to a solenoid's field? Failure to answer is the
signal to read closely.

**The Defect.** Magnetic fields are taught with rule-of-thumb hand
gestures ("right-hand rule") and no counting law, so the student
cannot compute a field, cannot say why the solenoid concentrates it,
and inherits the wrong topology: magnetic "poles" suggest field lines
that begin and end, when every line in nature closes on itself. The
second defect is the missing odd-one-out: of Maxwell's four laws,
only the magnetic one has no source term in its divergence, because
no magnetic charge has ever been found, a fifty-decade experimental
failure that is itself one of physics' most precise results.

**The One-Line Reveal.** The line integral of $\mathbf{B}$ around any
closed loop equals $\mu_0$ times the current pierced by the loop,
$\oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_\text{encl}$: currents
create circulating fields, field lines close, and no monopole exists
to end them.

**History.** Jean-Baptiste Biot and Félix Savart measured the field's
dependence on distance within weeks of Ørsted's 1820 announcement,
and their law gives the field of any wire shape by integration.
Ampère's own contribution, the line integral now bearing his name,
arrived through his 1825-1827 electrodynamics papers, built on
curl-free mathematics before the curl existed. The electromagnet
escalated fast: William Sturgeon's 1825 horseshoe lifted a few
kilograms; Joseph Henry's Yale-era designs, insulated with silk from
his wife's petticoats by legend, lifted over a tonne by 1831 and
powered the first telegraph demonstrations. The monopole question
stays open by failure: every search, from magnetized cosmic dust to
superconducting loops monitoring Paul Dirac's 1931 quantum argument
(that a single monopole would explain charge quantization), has
returned zero candidates, and the divergence-free condition remains
the best-tested "never" in the equation set, a nine-decade streak of
finding nothing.

## 1. The Law and Its Canonical Fields

$$
\oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_\text{encl}, \qquad
\mu_0 = 4\pi\times10^{-7}\,\text{T}\,\text{m/A}
$$

Gauss's law's magnetic sibling, with a line integral in place of a
surface one. Symmetry again decides what it can solve:

**Straight wire.** A circle of radius $r$ centred on the wire sees
constant $B$ tangential to the circle: $B(2\pi r) = \mu_0 I$, so

$$
B = \frac{\mu_0 I}{2\pi r}
$$

the circular field Ørsted's needle found, falling as $1/r$.

**Solenoid.** A rectangle threading the solenoid with one side
inside: only that side contributes, and the enclosed current is
$nLI$ for turn density $n$:

$$
B = \mu_0 n I
$$

uniform inside, independent of position, zero outside an ideal
solenoid: the standard field of laboratories and MRI scanners.

**Toroid.** Entirely enclosed field, nothing outside, the geometry
of transformer cores and tokamaks.

## 2. Closed Lines, No Monopoles, and the Iron Multiplier

Magnetic field lines never end: cutting a magnet in half produces
two magnets, not isolated poles, all the way down to the single
electron, whose magnetic moment is a quantum loop, not a tiny bar.
The formal statement, $\nabla\cdot\mathbf{B} = 0$, is the only
source-free law in the Maxwell set, and it means there is no
magnetic charge for field lines to start or stop on. Iron multiplies
fields because its electrons' spins act as built-in current loops:
aligned domains add their fields to the coil's, a factor of
thousands, which is why a $5\,\text{A}$ solenoid with an iron core
matches what an air-core coil needs thousands of amperes to reach.
The domain alignment is Stage N's subject; the engineering is this
chapter's.

**Ponder (attempt the odd one out).** Maxwell's four laws: electric
fields begin and end on charge; magnetic fields begin and end on
nothing; changing electric fields make magnetic ones; changing
magnetic fields make electric ones. Attempt to see what a monopole
would do to each law, and why Dirac thought finding one would
explain why charge comes in units of $e$.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A monopole would give $\nabla\cdot\mathbf{B}$ a source term, magnetic
field lines ending on "north charge," and would add a magnetic
current to Faraday's induction law, making the equation set
beautifully symmetric between electricity and magnetism. Dirac's
1931 argument: quantum mechanics requires the product of any
electric charge and any magnetic charge to be quantized in units of
a fixed constant, so the mere existence of one monopole anywhere in
the universe would force all electric charge into integer multiples,
explaining G1's mysterious granularity. The searches (1970s-80s
superconducting loops, cosmic-ray detectors, moon dust assays) found
nothing, and the symmetry remains the theory's one unfinished rhyme.

</div>
</details>

**Ponder (attempt the multiplier).** A $5\,\text{A}$ coil on air
makes $6\,\text{mT}$; the same coil on an iron core makes several
tesla. Attempt to explain the thousandfold jump without new physics,
using only current loops, and decide what happens to the domains
when the external field is removed.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Iron's unpaired electrons are current loops (spin magnetic moments);
in unmagnetized iron they live in domains, each internally aligned,
randomly oriented overall. The coil's modest field turns domains
toward alignment, and each aligned loop adds its field: the coil
merely organizes an army that was already there, a thousandfold
amplification with no new physics. Remove the external field and
soft iron's domains randomize (the electromagnet switches off,
which makes it useful), while hard iron's domains stay stuck
(permanent magnets), the difference being crystal anisotropy, Stage
N's door.

</div>
</details>

:::note[Quick check]

1. (E) Compute $B$ at $5\,\text{cm}$ from a wire carrying $20\,\text{A}$,
   and compare with Earth's $50\,\mu\text{T}$.
2. (E) Derive the solenoid field from Ampère's law, and compute $B$ for
   $n = 1000\,\text{m}^{-1}$ at $5\,\text{A}$.
3. (M) An MRI solenoid needs $1.5\,\text{T}$ with $n = 20{,}000\,\text{m}^{-1}$.
   Compute the current, and decide why the wire is superconducting.
4. (M) State what the Biot-Savart law provides that Ampère's law does
   not, and when each is the right tool.
5. (M) Trap: "magnetic field lines start at the north pole and end at
   the south pole." Decide the error and the correct topology.
6. (M) A toroid has $500$ turns, mean radius $10\,\text{cm}$, current
   $2\,\text{A}$. Compute the interior field and the exterior field.
7. (H) Decide why cutting a bar magnet in half never isolates a pole,
   from the electron-loop picture, and what the smallest "magnet"
   is.
8. (H) Synthesise with G3 and H1: state what Ampère's law and Gauss's
   law share as counting tools, and what the circular-field geometry
   of H1 explains about Ørsted's needle.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $B = 4\pi\times10^{-7} \times 20/(2\pi \times 0.05) =
2\times10^{-7} \times 20/0.05 = 8\times10^{-5}\,\text{T} = 80\,
\mu\text{T}$, about $1.6$ times Earth's field: a desk lamp's wire
out-magnets the planet, which is why the demonstration works and why
compasses on ships needed correction. The tempting shortcut is reading a nonzero line integral as a strong field everywhere along the loop; the error is that only the component along the path integrates, and symmetry is what makes Amperian loops solvable at all. **2.** Rectangle: only the
interior side contributes, $BL = \mu_0 nLI$, giving $B = \mu_0 nI =
4\pi\times10^{-7} \times 1000 \times 5 \approx 6.3\,\text{mT}$.
**3.** $I = B/(\mu_0 n) = 1.5/(4\pi\times10^{-7} \times 2\times10^4)
\approx 60\,\text{A}$; normal wire would cook itself at those
amperes in a coil that stays cold, so the coil is superconducting:
zero resistance, the current runs for years without a joule lost.
**4.** Biot-Savart integrates the contribution of every wire
element, solving arbitrary shapes; Ampère's law counts pierced
current through a symmetry-chosen loop. Use Ampère for symmetric
cases (wires, solenoids, toroids) and Biot-Savart when the geometry
defeats symmetry. **5.** Lines never start or end: they close
through the magnet's interior, and a "north pole" is where lines
emerge, not where they begin. Cut a magnet and each half has both
poles with closed loops inside. **6.** Interior: $B = \mu_0 NI/(2\pi
r) = 4\pi\times10^{-7} \times 500 \times 2/(2\pi \times 0.1) =
2\times10^{-3}\,\text{T} = 2\,\text{mT}$; exterior: zero, every loop
pierces $N$ currents one way and none the other, the self-shielding
geometry. **7.** Each electron's spin is a closed current loop, the
atom a bundle of loops, the domain a stack of them: no arrangement
of loops has an unclosed line, so no piece of magnet, however small,
has a lone pole. The smallest magnet is the electron's spin, and
Stage L will meet its quantum rules. **8.** Both laws equate an
integral over a chosen surface or loop to the source enclosed, both
need symmetry to yield explicit fields, and both re-derive point
laws (Coulomb, Biot-Savart) in three lines; the circular geometry
is why Ørsted's needle swung sideways under the wire rather than
being pulled toward it, the geometry every predecessor missed.

</div>
</details>

:::

## Worked Example: The MRI's Cold Coil

**Problem.** A $1.5\,\text{T}$ MRI magnet is an air-core solenoid with
turn density $n = 20{,}000\,\text{m}^{-1}$ over a $1\,\text{m}$
bore. Compute the current, the field's uniformity requirement's
meaning, and the energy density inside, and decide what fails if the
superconductor quenches.

**Solution.** From $B = \mu_0 n I$:

$$
I = \frac{B}{\mu_0 n} = \frac{1.5}{4\pi\times10^{-7} \times 2\times10^4}
\approx 60\,\text{A}
$$

The energy density is

$$
u = \frac{B^2}{2\mu_0} = \frac{(1.5)^2}{2 \times 4\pi\times10^{-7}}
\approx 9.0\times10^5\,\text{J/m}^3
$$

and a one-metre bore holds several megajoules, the energy of a few
kilograms of TNT, sitting in the field with no circuit visibly
carrying it. If the superconductor quenches (loses superconductivity
locally, most often from a local heat pulse or a mechanical shift), the current decays through resistive
wire in seconds and megajoules dump as heat into cryogenic helium,
which flashes to gas and vents: the MRI room's oxygen monitor and
quench pipe exist because of the energy density formula, and the
patients' safety cases are this chapter's arithmetic wearing a hard
hat. $\blacksquare$

## Common Pitfalls

- **Applying Ampère's law without symmetry.** Like Gauss's, it always
  holds and rarely solves; a bent wire needs Biot-Savart, not a
  wish.
- **Drawing open field lines between poles.** Every line closes,
  through the magnet's interior or the surrounding space; pole
  drawings are the two-pole habit that hid Ørsted's discovery.
- **Forgetting $\mu_0$'s exactness.** $\mu_0 = 4\pi\times10^{-7}$ by
  definition for most of the SI's life, the ampere's definition
  wearing a constant; the 2019 redefinition changed its meaning, not
  the formulas.
- **Treating iron's amplification as mysterious.** It is domain
  alignment of existing electron loops, and the same loops limit the
  amplification (saturation) when all domains have turned.

## Cross-References

- **[H1: Current and Magnetism](/course/h1-current-and-magnetism/)**:
  the force these fields exert.
- **[G3: Gauss's Law](/course/g3-gausss-law/)**: the counting method
  with a surface integral.
- **[H3: Faraday's Induction](/course/h3-faradays-induction/)**: what
  happens when this field changes.
- **[Stage N: Condensed Matter](/hub/)**: the domains that iron
  contributes.
