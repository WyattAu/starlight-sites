---
title: "H4: Maxwell's Displacement Current: the Synthesis"
description: "The inconsistency in Ampere's law that a charging capacitor exposes, the one term Maxwell added in 1861 to close the equations, and the arithmetic"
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
    {"name": "H4: Maxwell's Synthesis", "url": "https://physics.wyattau.com/course/h4-maxwells-synthesis/"}
  ]
}
</script>

**Recall prompts.** Before reading: what did Maxwell add to Ampère's
law, and why was something missing? What speed falls out of the
completed equations? What did Hertz measure in 1887? Failure to answer
is the signal to read closely.

**The Defect.** Maxwell's synthesis is taught as a list of four
equations to admire, with the displacement current presented as a
mysterious extra term. The term exists because Ampère's law, as
Faraday's generation left it, is *inconsistent*: applied to two
different surfaces around a charging capacitor's wire, it gives two
different answers, which no physical law may do. The second defect is
the number: the completed equations contain the speed of light as a
consequence of two measured table constants, and the inference
Maxwell drew from it, that light *is* an electromagnetic wave, is the
greatest prediction in the history of physics until general
relativity.

**The One-Line Reveal.** Ampère's law fails for a capacitor mid-
charge: the fix is to let a *changing electric field* act as a
current, $\mathbf{J}_d = \varepsilon_0\,\partial\mathbf{E}/\partial
t$, and with that one term the equations close, the fields support
each other in flight, and their speed computes to $c = 1/\sqrt{
\varepsilon_0\mu_0} = 299{,}792{,}458\,\text{m/s}$, light's speed
exactly.

**History.** James Clerk Maxwell, Professor at Cambridge, published
"On Physical Lines of Force" in 1861-62, introducing the
displacement current inside a mechanical model of space-filling
vortices; the model died, the term lived. His 1865 paper, "A
Dynamical Theory of the Electromagnetic Field," dropped the
mechanics, stated the equations, computed the wave speed from
$\varepsilon_0$ and $\mu_0$, and compared it with Weber and
Kohlrausch's measured ratio of electromagnetic to electrostatic
units: agreement to within a per cent. Maxwell wrote that the
agreement seemed "to show that light and magnetism are affections of
the same substance," a sentence that made optics a branch of
electricity. Hermann von Helmholtz assigned the experimental test to
his student Heinrich Hertz, who in 1887 built a spark-gap
transmitter and loop receiver, measured standing waves of
thirty-centimetre wavelength, and reflected, refracted, and
polarized them like light: Maxwell's waves were real, and the radio
spectrum was open for engineering.

## 1. The Inconsistency, and the Fix

Charge a capacitor with a wire. Apply Ampère's law on a flat surface
piercing the wire: the integral equals $\mu_0 I$. Apply it on a
balloon surface that passes *between* the plates: no charge crosses
there, so the integral is zero. One law, two answers, chosen by how
you draw the surface: impossible. Maxwell's repair: between the
plates the electric field is changing, and the quantity $\varepsilon_0
\,d\Phi_E/dt$ equals $I$ exactly (differentiate $Q = CV = \varepsilon_0
AE$). Call it the **displacement current** and add it:

$$
\oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I_\text{encl} +
\mu_0\varepsilon_0\frac{d\Phi_E}{dt}
$$

Every surface now agrees: the wire carries conduction current, the
gap carries displacement current, and the loop is closed. The term
is not moving charge; it is a changing electric field acting with the
authority of a current, the invention that makes the equations
self-sustaining.

## 2. The Four Equations, and the Speed

In vacuum, integral form:

$$
\oint \mathbf{E}\cdot d\mathbf{A} = \frac{Q}{\varepsilon_0}
\qquad \oint \mathbf{B}\cdot d\mathbf{A} = 0
$$

$$
\oint \mathbf{E}\cdot d\mathbf{l} = -\frac{d\Phi_B}{dt}
\qquad \oint \mathbf{B}\cdot d\mathbf{l} = \mu_0 I +
\mu_0\varepsilon_0\frac{d\Phi_E}{dt}
$$

Each law says a complete sentence: charge sources electric flux; no
magnetic charge exists; changing magnetic fields curl electric ones;
currents and changing electric fields curl magnetic ones. In empty
space away from currents, the last two couple the fields: a changing
$\mathbf{E}$ makes $\mathbf{B}$, whose change remakes
$\mathbf{E}$, a self-regenerating pair that must travel. Solving the
coupled equations gives a wave with speed

$$
c = \frac{1}{\sqrt{\varepsilon_0\mu_0}} =
\frac{1}{\sqrt{8.854\times10^{-12} \times 4\pi\times10^{-7}}}
\approx 2.998\times10^8\,\text{m/s}
$$

Light's speed, from two laboratory constants nobody had connected to
optics. Maxwell's inference stands: light is an electromagnetic
wave, the electric and magnetic fields carrying each other through
empty space with no medium at all.

**Ponder (attempt the repair).** Attempt the two-surface calculation
yourself: compute Ampère's line integral through a surface cutting
the wire and through a surface threading the capacitor gap, and
verify that the displacement term reconciles them.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Surface one (cutting the wire): $\oint \mathbf{B}\cdot d\mathbf{l} =
\mu_0 I$, the conduction current. Surface two (threading the gap):
enclosed current zero, so the old law gave zero; with the fix,
$\mu_0\varepsilon_0\,d\Phi_E/dt = \mu_0\varepsilon_0 A\,dE/dt$.
Since $E = V/d = Q/(\varepsilon_0 A)$, we get
$\varepsilon_0 A\,dE/dt = dQ/dt = I$: the displacement term
*equals* the wire's current exactly, and both surfaces now read
$\mu_0 I$. The inconsistency was never in the law's physics but in
its incompleteness: the gap carried a current nobody had named.

</div>
</details>

**Ponder (attempt the inference).** Attempt to state why the
appearance of $c$ inside electromagnetism, before any wave was
detected, licensed Maxwell's leap that light *is* the wave: what
could that number have been if the theory were wrong, and what did
Hertz's 1887 result settle?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The speed came from two constants measured on tabletops (capacitor
forces, current balances), with no optical input: if
electromagnetism had nothing to do with light, $1/\sqrt{\varepsilon_0
\mu_0}$ would have been a random number, and landing within one per
cent of the best-measured speed in physics was a coincidence too
large to believe. Maxwell inferred the identity; Hertz settled it by
generating waves at *radio* wavelengths and showing they reflected,
refracted, interfered, and polarized exactly as light does: same
equations, same speed, different wavelength. The inference is the
method's exemplar: compute an implication nobody can ignore, then
demand the experiment.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is that Maxwell's equations are independent; the mistake is forgetting that the displacement current was needed to make them consistent.
:::note[Quick check]

1. (E) Compute $1/\sqrt{\varepsilon_0\mu_0}$ and compare with the exact
   $c = 299{,}792{,}458\,\text{m/s}$.
2. (E) A $100\,\text{pF}$ capacitor charges at $dV/dt = 2\times10^5\,
   \text{V/s}$. Compute the conduction current in the wire and the
   displacement current in the gap, and state their relation.
3. (M) State what each of the four equations says in one plain sentence.
4. (M) Trap: "the displacement current is electrons moving across the
   gap." Decide what it actually is, and what moves (nothing).
5. (M) Compute the wavelength of Hertz's $30\,\text{cm}$ waves and their
   frequency, and name the band.
6. (M) State why the wave needs no medium, and what that claim did to
   the aether hypothesis.
7. (H) An electromagnetic wave's electric amplitude is $60\,\text{V/m}$.
   Compute the magnetic amplitude, and state the two fields' phase
   relation.
8. (H) Synthesise with H3 and C2: state how the induction law and the
   displacement term together form the wave's self-renewal, and
   where the wave's energy sits (E3's answer, generalized).

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: Maxwell's displacement current closes the circuit: without it, changing electric fields make no magnetic field.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $1/\sqrt{8.854\times10^{-12} \times 1.2566\times10^{-6}} =
1/\sqrt{1.1127\times10^{-17}} \approx 2.998\times10^8\,\text{m/s}$,
matching the defined exact value to the digits the inputs carry:
the number that made optics electrical. The tempting shortcut is treating the four equations as independent; the error is that the displacement current closes the loop between Ampere and charge conservation, and without it the set is inconsistent. **2.** $I = C\,dV/dt = 100
\times10^{-12} \times 2\times10^5 = 2\times10^{-5}\,\text{A} = 20
\,\mu\text{A}$ in the wire; the gap's displacement current is the
same $20\,\mu\text{A}$, since $\varepsilon_0 A\,dE/dt = C\,dV/dt$:
the "current" flows through the insulator as changing field, closing
the circuit. **3.** Charge sources electric flux; magnetic charge
does not exist (lines close); changing magnetic fields make electric
fields; currents and changing electric fields make magnetic fields.
**4.** It is a changing electric field acting with a current's
authority, $\varepsilon_0\,d\mathbf{E}/dt$; nothing crosses the gap,
and no electron needs to, which is why the capacitor "carries"
current while blocking charge. **5.** $\lambda = 0.30\,\text{m}$
gives $f = c/\lambda \approx 10^9\,\text{Hz}$: the VHF/UHF radio
region, Hertz's lab-scale cousin of every broadcast since.
**6.** The fields generate each other, so propagation needs
nothing but itself; the aether, a medium for light to wave in,
lost its job and survived only as the century's most expensive
non-detection (Stage J). **7.** $B = E/c = 60/(3\times10^8) =
2\times10^{-7}\,\text{T}$, tiny but inseparable; the fields peak
together, perpendicular to each other and to travel, an exact
phase match. **8.** Faraday's law turns a changing $\mathbf{B}$ into
$\mathbf{E}$; the displacement term turns a changing $\mathbf{E}$
into $\mathbf{B}$: each field's change manufactures the other, a
two-stroke engine running on its own exhaust. The energy density is
$\tfrac{1}{2}\varepsilon_0 E^2 + B^2/2\mu_0$, G5's stored energy
now travelling at $c$: the wave is the capacitor's field, moving.

The trap is picturing displacement current as charge drifting across
the capacitor gap: the error is that no material motion occurs, only
a changing electric flux that closes Ampere's law, and treating the
four equations as separable misses how that term makes the fields
self-renewing waves moving at $c$.

</div>
</details>

:::

## Worked Example: Reading the Speed Off the Table

**Problem.** Using only $\varepsilon_0 = 8.854\times10^{-12}\,
\text{F/m}$ and $\mu_0 = 4\pi\times10^{-7}\,\text{T}\,\text{m/A}$,
compute the electromagnetic wave speed, convert it to the light
year's convenience, and decide what the agreement with Fizeau's
$3.15\times10^8\,\text{m/s}$ (1862 measurement) meant historically.

**Solution.**

$$
c = \frac{1}{\sqrt{\varepsilon_0\mu_0}} =
\frac{1}{\sqrt{8.854\times10^{-12} \times 1.2566\times10^{-6}}}
\approx 2.998\times10^8\,\text{m/s}
$$

One light second is therefore $3.0\times10^8$ metres, one light
minute $1.8\times10^{10}\,\text{m}$, and the Sun sits $8.3$ light
minutes away, all quotable from two capacitor-and-wire constants.
Fizeau's measured light speed agreed with the computed electromagnetic
speed to within a per cent at a time when the two branches of physics
had never shared a datum: the tables matched, the inference was
drawn, and twenty-two years later Hertz's spark confirmed it in a
laboratory. No prediction in this course, and few in physics, spans
so cleanly from arithmetic to revolution. $\blacksquare$

## Common Pitfalls

- **Calling the displacement current a current of particles.** It is
  $\varepsilon_0\,\partial\mathbf{E}/\partial t$, a changing field
  with current's authority; nothing crosses the gap, which is the
  whole point of capacitors.
- **Memorising the four equations without the sentences.** Each one
  makes a claim about sources, absence, or mutual generation, and
  the wave exists only because the last two form a loop.
- **Expecting the wave speed to depend on amplitude or frequency.**
  In vacuum, $c$ is universal: all electromagnetic waves, from
  Hertz's $30\,\text{cm}$ to gamma rays, share one speed, and only
  wavelength and frequency trade.
- **Forgetting the fields' phase and orientation.** $\mathbf{E}$ and
  $\mathbf{B}$ are perpendicular to each other and to the travel
  direction, peaking together, with $B = E/c$: a transverse wave
  with no longitudinal component.

## Cross-References

- **[H3: Faraday's Induction](/course/h3-faradays-induction/)**: one
  half of the wave's self-renewal.
- **[G5: Capacitors](/course/g5-capacitors-and-dielectrics/)**: the
  field energy the wave carries.
- **[E5: The Wave Equation](/course/e5-the-wave-equation/)**: the
  mathematics the coupled fields obey.
- **[H5: Light as an EM Wave](/course/h5-light-as-an-em-wave/)**: the
  prediction worked into optics.
