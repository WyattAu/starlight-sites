---
title: "N4: Superconductivity: the Zero-Resistance State"
description: "Onnes' 1911 surprise in mercury at 4.2 kelvin, the Meissner effect that made levitation physics, BCS's 1957 Cooper pairs riding lattice waves, the"
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-n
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
    {"name": "Stage N", "url": "https://physics.wyattau.com/course/"},
    {"name": "N4: Superconductivity", "url": "https://physics.wyattau.com/course/n4-superconductivity/"}
  ]
}
</script>

**Recall prompts.** Before reading: is a superconductor just a wire
with zero resistance? What does a superconductor do to a magnetic
field inside it? Why do electrons pair? Failure to answer is the
signal to read closely.

**The Defect.** Superconductivity is summarized as "zero
resistance," which misses the defining property: superconductors
*expel* magnetic fields (the Meissner effect), making them perfect
diamagnets, and levitation follows from expulsion, not from
conduction. The second defect: zero resistance sounds like
"frictionless electrons," when the mechanism is electrons *pairing
into bosons* and condensing (M4's statistics run by lattice waves),
one of quantum theory's least intuitive and best-verified stories.

**The One-Line Reveal.** Below a critical temperature, electrons
pair into bosonic Cooper pairs riding lattice vibrations, and the
pairs condense into one collective state with zero resistance and
expelled magnetic fields: a macroscopic quantum state you can hold
in tongs (with gloves, at liquid-helium or liquid-nitrogen
temperature).

**History.** Heike Kamerlingh Onnes, having liquefied helium in
1908 (Nobel 1913), measured mercury's resistance at cryogenic
temperatures in 1911 expecting a gradual decline toward zero and
found instead an abrupt plunge at $4.2\,\text{K}$: resistance
*vanishing*, a new state of matter. Meissner and Ochsenfeld's 1933
discovery (field expelled from the interior) showed the state was
more than perfect conduction. The theory waited forty-six years:
Bardeen, Cooper, and Schrieffer's 1957 BCS theory paired electrons
through lattice vibrations (phonons), explained the isotope effect,
and won the 1972 Nobel; Brian Josephson's 1962 tunnelling prediction
(Nobel 1973) built the SQUID magnetometer. The ceiling stood near
$23\,\text{K}$ until Bednorz and Müller's 1986 cuprate at $35\,
\text{K}$ (Nobel 1987, the fastest physics Nobel ever awarded);
YBCO crossed liquid nitrogen's $77\,\text{K}$ in 1987, and the
record, hydrogen sulfide at $250\,\text{K}$ under $200$
gigapascals of pressure (2015-2019), still demands a diamond anvil,
not a kitchen.

## 1. The State, and Its Two Signatures

**Zero resistance:** persistent currents in superconducting rings
have flowed for decades without decay, bounding the resistivity
below $10^{-25}\,\Omega\,\text{m}$ (copper's is $10^{-8}$). Current
is carried by **Cooper pairs**: two electrons bound by the
lattice's deformation (one electron pulls positive ions, the
denser ions attract the second), with integer spin, behaving as
bosons and condensing into one collective wavefunction (M4's
statistics). Because the condensate moves as one object, scattering
off impurities cannot remove energy without breaking pairs: below
the gap, there is nothing to scatter.

**The Meissner effect:** a superconductor expels interior magnetic
fields, screening them with surface supercurrents: perfect
diamagnetism, not merely perfect conduction. Levitation follows:
the expelled field's pressure ($P = B^2/2\mu_0$, N2's geometry in
magnetic costume) supports the superconductor above the magnet.
The effect also sets the critical field, above which
superconductivity dies, and with the critical current, defines the
three-number operating envelope every magnet engineer reads.

## 2. High Temperature, and What "High" Means

The cuprates (copper-oxide ceramics) broke the phonon-pairing
paradigm: their mechanism is still debated, their critical
temperatures reach $135\,\text{K}$ at ambient pressure, and they
work in liquid nitrogen ($77\,\text{K}$), a hundred times cheaper
than liquid helium. Hydrogen sulfide under $200\,\text{GPa}$
reached $250\,\text{K}$; room-temperature claims have circulated
and been retracted, and the honest summary is: ambient-pressure
room-temperature superconductivity remains undiscovered, and its
discovery would be the largest engineering revolution since
electricity's. Meanwhile MRI scanners, the LHC's dipoles, fusion
tokamak coils, and the maglev's guideways all run on the low-
temperature state, with the MRI's $60\,\text{km}$ of niobium-titanium
wire as the industry's quiet monument.

**Ponder (attempt the 1911 surprise).** Attempt Onnes' experiment
as he saw it: cooling mercury to measure how resistance vanishes at
absolute zero, and what the abrupt $4.2\,\text{K}$ jump implied
about the state he had found.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Every theory expected resistance to decline gradually toward zero
as thermal scattering died, perhaps reaching zero only at absolute
zero itself. Onnes' mercury fell normally to $4.2\,\text{K}$, then
dropped by ten thousandfold in a fraction of a degree: a
*transition*, not a trend. Abruptness implied a new phase with its
own boundary, like freezing, and the next decades found the
boundary's siblings (critical field, critical current) while the
mechanism waited until 1957. The lesson of abrupt transitions:
nature's phases have boundaries, and thermodynamics' job is to map
them.

</div>
</details>

**Ponder (attempt the pairing).** Attempt to see why electrons, which
repel each other via Coulomb, bind into pairs: what the lattice's
deformation does between them, why the pair's spin makes it bosonic
(M4), and what temperature does to the pairing.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

One electron passing deforms the lattice (positive ions pull
toward it); the deformation lingers briefly, and a second electron
riding through finds the region *positively dense*, an attraction
mediated by the lattice's spring, the phonon. The pair is weak
(millielectronvolts, against copper's thermal energy at room
temperature, which is why the state dies at tens of kelvin) but
has integer spin: a boson, condensable into the collective
wavefunction by M4's counting. Heat breaks pairs: above the
critical temperature the phonon glue is thermalized away, the
condensate evaporates, and resistance returns in a sharp step, the
mirror image of Onnes' discovery.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is that superconductors are perfect conductors; the mistake is forgetting that the Meissner effect is the defining property.
:::note[Quick check]

1. (E) Compute the magnetic pressure supporting a levitated
   superconductor under a $0.1\,\text{T}$ field, and the mass it
   can hold per square metre.
2. (E) State the Meissner effect, and why it distinguishes
   superconductors from perfect conductors.
3. (M) Compute BCS pair binding energy in kelvin for a
   $1\,\text{meV}$ gap, and compare with the critical
   temperature's typical value.
4. (M) State the three critical numbers every superconducting magnet
   engineer must respect.
5. (M) Trap: "high-temperature superconductors work at room
   temperature." Decide the record, and what "high temperature"
   means in the field.
6. (M) Compute the energy gap a Josephson junction's photons need, and
   state what SQUIDs measure with them.
7. (H) Decide why persistent currents decay (or rather, why they do
   not), and what the decade-long experiments bounded.
8. (H) Synthesise with M4 and L2: state what the Cooper pair's bosonic
   nature owes to its spins, and which statistics its condensation
   runs.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: Cooper pairs are bosons; the condensate carries current with zero resistance.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $P = B^2/2\mu_0 = 0.01/(2 \times 4\pi\times10^{-7})
\approx 4000\,\text{Pa}$, supporting about $400\,\text{kg}$ per
square metre: the maglev's arithmetic, ten times more at
$0.3\,\text{T}$. The tempting shortcut is reading superconductors as merely perfect conductors; the error is that the Meissner effect expels flux regardless of history, and perfect conductivity alone would freeze the field in.
**2.** Expulsion of interior magnetic fields by surface
supercurrents, at any field below the critical one. A perfect
conductor would *retain* its interior field; a superconductor
*removes* it, which is why levitation is Meissner's signature and
not conduction's.
**3.** $\Delta E/k = 10^{-3}\,\text{eV} \times 1.16\times10^4\,
\text{K/eV} \approx 11.6\,\text{K}$: the pairing energy sits in the
tens of kelvin, so room temperature's $25\,\text{meV}$ thermal
energy shreds conventional pairs and only the exotic cuprates
survive higher.
**4.** Critical temperature (the state's existence), critical field
(the Meissner's ceiling), critical current (the surface
supercurrents' capacity): exceed any one and the superconductor
quenches to ordinary resistive metal, often violently in a magnet
full of stored megajoules.
**5.** The pressure-side record is $250\,\text{K}$ at $200\,\text{GPa}$
(diamond-anvil laboratory conditions); the ambient-pressure record
is $135\,\text{K}$ in cuprates; "high temperature" in the field
means *above liquid nitrogen's* $77\,\text{K}$: room-temperature
superconductivity at ambient pressure remains an undiscovered
material.
**6.** The Josephson junction's photons need the pair-gap energy
(millielectronvolts), placing its radiation in the microwave-to-
terahertz band; SQUIDs measure magnetic fields to $10^{-15}\,
\text{T}$, a billionth of Earth's field, which is why they read
brains and hearts.
**7.** The condensate carries current as one collective object with
no scattering states below the gap: resistance is not small but
zero, and decade-long ring experiments bound the decay time above
$100{,}000$ years, the only resistance measurement ever reported
as a lower limit.
**8.** Each electron carries spin $\hbar/2$; the pair's two spins
sum to an integer, making it bosonic, so M4's Bose counting and
condensation run the state: L2's fermion arithmetic pairing into
M4's statistics, with the lattice as the matchmaker.

The trap is equating a superconductor with a perfect conductor: the
error is that zero resistance alone would freeze interior flux in
place where the Meissner effect expels it, and ignoring the critical
temperature, field, and current quenches any magnet design however
impressive the material.

</div>
</details>

:::

## Worked Example: The Levitating Cube

**Problem.** A small superconducting cube of face area
$4\,\text{cm}^2$ levitates above a magnet with $0.15\,\text{T}$
field at its base. Compute the supporting pressure, the maximum
mass the cube can carry, and decide what happens if the cube warms
past its critical temperature mid-flight.

**Solution.** Magnetic pressure:

$$
P = \frac{B^2}{2\mu_0} = \frac{0.0225}{2 \times 4\pi\times10^{-7}}
\approx 8950\,\text{Pa}
$$

Over $4\,\text{cm}^2$ ($4\times10^{-4}\,\text{m}^2$), the force is

$$
F = PA \approx 8950 \times 4\times10^{-4} \approx 3.6\,\text{N}
$$

supporting $m = F/g \approx 360\,\text{g}$: a cube of a few tens of
grams levitates with margin, and heavier loads sink toward the
field until $B^2/2\mu_0$ balances their weight. If the cube warms
past $T_c$, pairs break, the Meissner currents die, and the
support vanishes in milliseconds: the cube drops, which is why the
demonstration uses YBCO (critical temperature $92\,\text{K}$, well
above liquid nitrogen's $77\,\text{K}$) and why the dewar's
boiling nitrogen is the performance's clock. The levitation is
Meissner's pressure, J3's energy discipline in the currents, and
M4's condensate holding the field out: three chapters of this
course balancing a paperweight. $\blacksquare$

## Common Pitfalls

- **Equating superconductivity with perfect conductivity.** The
  Meissner effect is the defining property; a hypothetical perfect
  conductor would trap fields, while a superconductor expels them,
  and the two behaviours differ in every magnetic experiment.
- **Assuming room-temperature superconductors exist.** The verified
  ambient-pressure ceiling is $135\,\text{K}$; claims above it have
  required pressure or have failed replication, and the field's
  history of retractions is part of the physics.
- **Forgetting the three critical numbers.** Temperature, field,
  and current each kill the state; magnet design is the art of
  staying inside all three, and quenches happen when one is
  forgotten.
- **Explaining high-$T_c$ with phonons.** The cuprates' pairing
  mechanism is unresolved; phonon-mediated BCS describes the
  conventional superconductors, and applying it to cuprates is
  the field's standing temptation.

## Cross-References

- **[M4: Quantum Statistics](/course/m4-quantum-statistics/)**: the
  condensation the pairs run.
- **[L2: Spin and Pauli](/course/l2-spin-and-the-pauli-principle/)**:
  the spins that sum to bosonic.
- **[H2: Ampere's Law](/course/h2-amperes-law/)**: the fields the
  supercurrents expel and sustain.
- **[Stage O: The Research Frontier](/hub/)**: the room-temperature
  prize and the theory still owed.
