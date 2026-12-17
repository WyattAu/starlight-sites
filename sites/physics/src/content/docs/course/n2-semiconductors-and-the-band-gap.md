---
title: "N2: Semiconductors and the Band Gap"
description: "Bell Labs' December 1947 point-contact transistor, doping silicon a millionfold with one part in a million, the p-n junction's built-in field, the"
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
    {"name": "N2: Semiconductors", "url": "https://physics.wyattau.com/course/n2-semiconductors-and-the-band-gap/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does doping silicon with
phosphorus do? What happens where p-type meets n-type? Why does
current flow through a diode one way? Failure to answer is the
signal to read closely.

**The Defect.** Semiconductors are explained as "materials that
sometimes conduct," which hides the whole industry. The physics:
semiconductors are *engineerable*, and that is their entire
advantage. Doping adds one impurity atom per million and multiplies
conductivity a millionfold; joining p-type to n-type builds a
built-in electric field that passes current one way (the diode);
stacking junctions makes amplification (the transistor); and the
band gap itself is a design dial (N1's number), tunable by alloy to
emit any colour of light. The second defect is historical: the
transistor's December 1947 demonstration was three men, one
paperclip, and a germanium slab, and the Nobel and the industry
both followed.

**The One-Line Reveal.** Doping turns silicon's $10^{10}$ thermal
carriers per cubic centimetre into $10^{16}$, a millionfold
amplification from one impurity atom per million; a p-n junction's
depletion region carries a built-in $0.7\,\text{V}$ field that
gates current one way, and the band gap, alloyed, emits any colour
of light you can name.

**History.** John Bardeen, Walter Brattain, and William Shockley at
Bell Labs pursued a solid-state amplifier through 1947; on 23
December, Brattain and Bardeen's point-contact device (a germanium
slab, a gold foil triangle cut with a razor, a paperclip spring)
amplified a signal by changing contact voltage: the transistor.
Shockley's junction transistor (1951) made it manufacturable; all
three shared the 1956 Nobel, and Shockley's later trajectory
(founding Fairchild, then Silicon Valley's darkest scientific
footnote as a race theorist) is a standing warning that technical
brilliance travels separately from judgment. Jack Kilby (1958,
germanium, wires by hand) and Robert Noyce (1959, silicon, printed
connections) built the integrated circuit, sharing patents in court
and the 2000 Nobel with Kilby alone. Gordon Moore's 1965 observation
(doubling every two years) became the industry's law. Shuji
Nakamura's 1993 indium-gallium-nitride blue LED completed the colour
triangle (Nobel 2014 with Akasaki and Amano) and made white
lighting from semiconductors possible.

## 1. Doping: a Millionfold from One-in-a-Million

Pure silicon holds about $10^{10}$ thermally promoted carriers per
cubic centimetre (the $1.1\,\text{eV}$ gap's leakage). Doping with
phosphorus (five valence electrons, one spare) plants a donor level
just below the conduction band: each phosphorus donates its extra
electron at room temperature, and one part-per-million doping lifts
the carrier count to $10^{16}$-$10^{17}$: **n-type**. Doping with
boron (three valence electrons) creates holes, missing electrons
that behave as positive carriers: **p-type**. The Fermi level
(M4's sea surface) shifts toward the conduction or valence band
respectively, and the carrier arithmetic, not the atom count, is
what the device reads.

## 2. The Junction: a Built-in Field

Join p-type and n-type: electrons diffuse into the p side, holes
into the n side, and the departing charges leave a **depletion
region** of fixed ionized dopants straddling the junction. Its
field (about $0.7\,\text{V}$ across silicon's junction) opposes
further diffusion, and equilibrium freezes the barrier in.
Forward bias (positive on p) shrinks the barrier and current flows
exponentially; reverse bias grows it, and only the tiny leakage
remains: the diode. A solar cell is the same junction run
backwards: absorbed photons (N1's gap arithmetic) create
electron-hole pairs, the built-in field separates them, and the
voltage is the light's harvest. An LED is the diode's emission:
forward-injected electrons recombine across the gap, and the photon
carries the gap's energy, which is why LED colour is set by the
band gap and alloying is colour tuning.

**Ponder (attempt the junction).** Attempt to see the depletion
region's birth: two doped crystals joined, carriers diffusing down
their gradients, and the ionized dopants left behind. Attempt to
compute why the built-in field stops the diffusion exactly at
$0.7\,\text{V}$ rather than some other number.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The built-in voltage equals the Fermi levels' difference before
contact: it is set by the doping densities through
$V_\text{bi} = (kT/q)\ln(N_A N_D/n_i^2)$, logarithmic in the doping
and anchored by the intrinsic carrier concentration $n_i$. For
silicon's $n_i = 10^{10}$ and dopes of $10^{16}$-$10^{17}$, the
logarithm is near $28$, and $kT/q$ at room temperature is
$25.9\,\text{mV}$: the product lands near $0.7\,\text{V}$. The
number is thermodynamics' (M3's chemical potential difference),
not metallurgy's: change the doping by tenfold and the barrier
moves by $60\,\text{mV}$, which is why diode thresholds cluster
and why germanium's smaller gap gives $0.3\,\text{V}$.

</div>
</details>

**Ponder (attempt the blue LED).** Attempt to see why blue LEDs took
thirty years after red ones (1962 to 1993): what does a $2.7$ to
$3.4\,\text{eV}$ gap demand of the crystal, and what did Nakamura's
two-flow MOCVD growth fix?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Blue needs a wide-gap material with a *good crystal*: gallium
nitride's $3.4\,\text{eV}$ is right, but growing its lattice
without dislocations defeated every substrate (sapphire's lattice
mismatch spawns defects that swallow carriers before they emit).
Nakamura's two-flow MOCVD fed reactants horizontally then
vertically, growing a low-defect buffer layer, and doping tricks
(slightly indium-rich active regions) localized the emission: blue
at last, then white (blue LED plus yellow phosphor), then the
lighting industry's rewrite. The band gap dial was always there;
the crystal growth was the thirty-year wall, and materials science
was the bottleneck that no circuit design could route around.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is that doping adds charge; the mistake is forgetting that doping shifts the Fermi level, which changes the carrier populations.
:::note[Quick check]

1. (E) Compute silicon's intrinsic carrier density's ratio to its atom
   density ($5\times10^{22}\,\text{cm}^{-3}$), and what a
   $10^{16}$ doping does to it.
2. (E) State what n-type and p-type doping contribute, and which
   impurity family (valence) each comes from.
3. (M) Compute the current ratio through a diode when forward bias
   changes from $0.5\,\text{V}$ to $0.7\,\text{V}$ ($I \propto
   e^{qV/kT}$).
4. (M) State what the depletion region is made of, and why its field
   gates current.
5. (M) Trap: "doping adds electrons permanently, so the semiconductor
   becomes a metal." Decide the two errors.
6. (M) Compute the wavelength of an LED made from a $2.26\,\text{eV}$
   gap material, and its colour.
7. (H) Decide why solar cells and LEDs are the same junction run
   backward, and what sets each one's efficiency limit.
8. (H) Synthesise with N1 and M3: state which band property doping
   shifts (the Fermi level), and what M3's partition arithmetic
   computes for the junction's carrier populations.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: doping turns silicon's band gap into an engineer's dial.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Intrinsic ratio: $10^{10}/5\times10^{22} = 2\times10^{-13}$:
two electrons per ten trillion atoms conduct intrinsically; doping
to $10^{16}$ raises the conducting fraction to $2\times10^{-7}$,
a millionfold lift from a millionfold dilution. The tempting shortcut is treating doped semiconductors as simply better conductors; the mistake is that dopants set carrier type, and majority versus minority carriers is exactly what a junction exploits.
**2.** n-type: donor electrons (phosphorus, five valence);
p-type: acceptor holes (boron, three valence). The spare electron
and the missing electron are the two currencies.
**3.** $I_2/I_1 = e^{q(0.7-0.5)/kT} = e^{0.2/0.0259} \approx
e^{7.7} \approx 2200$: two hundred millivolts of forward bias
multiplies current two-thousandfold, the diode equation's
exponential tyranny that makes voltage thresholds so sharp.
**4.** Fixed ionized dopant atoms (negative acceptors on the p
side, positive donors on the n side) with no mobile carriers: an
insulating layer carrying the built-in field, the gate that
passes current only when the external bias overcomes it.
**5.** Error one: the donated electrons are mobile, but the
ionized donors stay fixed, and the crystal remains a
semiconductor with an engineered Fermi level. Error two: even at
metallike carrier density, the electrons sit in a *doped*
band structure, not a partially filled metal band: doping moves
the Fermi level, it does not create a metal.
**6.** $\lambda = 1240/2.26 \approx 549\,\text{nm}$: yellow-green,
the phosphor-friendly region, and why indium alloying shifting the
gap upward gives blue while aluminium shifting it downward gives
red.
**7.** Same junction, opposite energy flow: the LED turns
electrical work into photons at the gap's energy; the solar cell
turns photons above the gap into separated electron-hole pairs and
voltage. Each is capped by thermodynamics (the LED by I2's
entropy-free emission needing current above threshold, the cell by
the gap-versus-spectrum compromise that lands the practical
maximum near $33\%$, the Shockley-Queisser bound).
**8.** Doping shifts the Fermi level's position inside the gap
(M4's sea surface, moved); and M3's partition arithmetic sets the
carrier populations at the junction's local band edges, the
same exponential that becomes the diode equation's
$e^{qV/kT}$.

The trap is calling a doped crystal a metal because the carrier count
rose: the mistake is that dopants set carrier type, not conduction
alone, the junction's majority-minority balance gates every current,
and guessing diode current linearly instead of through the
exponential $e^{qV/kT}$ misses thresholds by orders of magnitude.

</div>
</details>

:::

## Worked Example: The Blue LED's Colour

**Problem.** An indium-gallium-nitride LED has an active-region gap
of $2.76\,\text{eV}$. Compute the emission wavelength and colour,
the forward voltage needed to inject carriers, and why the LED's
efficiency collapses if the gap is alloyed down to
$2.2\,\text{eV}$.

**Solution.** Emission wavelength:

$$
\lambda = \frac{hc}{E_g} = \frac{1240\,\text{eV}\,\text{nm}}
{2.76\,\text{eV}} \approx 450\,\text{nm}
$$

blue. Forward injection needs roughly the gap's voltage:
$V_f \approx E_g/e \approx 2.8\,\text{V}$ plus resistive overheads,
which is why blue LEDs run near $3\,\text{V}$ while red ones
($1.9\,\text{eV}$) run near $2\,\text{V}$. Alloying *down* to
$2.2\,\text{eV}$ ($\lambda \approx 564\,\text{nm}$, green) in a
nitride crystal backfires: high indium content strains the lattice
and creates defects, and carriers recombine *without* photons
(non-radiative loss), so efficiency collapses instead of shifting
cleanly. Nakamura's Nobel was the growth recipe that kept the
crystal perfect at the wide gap; the physics says the colour dial
and the crystal quality are the same dial, and every white bulb in
the room runs on $450\,\text{nm}$ blue pumping yellow phosphor.
$\blacksquare$

## Common Pitfalls

- **Reading "semiconductor" as "half conductor."** Intrinsic
  silicon conducts a trillion times worse than copper; doped
  silicon conducts exponentially better per impurity atom, and the
  word describes the band gap, not the quality.
- **Forgetting the junction's own voltage.** The $0.7\,\text{V}$
  built-in field is thermodynamic (M3's chemical potential
  difference), not a battery; it gates current and cannot power
  anything by itself.
- **Assuming doping is permanent in every sense.** The dopant atoms
  stay put, but carriers recombine, drift, and are re-supplied:
  a doped semiconductor in equilibrium is a dynamic population, not
  a charged capacitor.
- **Expecting LED colour from the current.** Colour is the gap;
  current is the count of photons. Dim the current and the colour
  stays, which is why phosphors and alloys, not dimmers, tune LED
  light.

## Cross-References

- **[N1: Bonds and Bands](/course/n1-bonds-bands-and-why-copper-conducts/)**:
  the band structure doping engineers.
- **[M3: Partition Functions](/course/m3-partition-functions/)**: the
  exponential the diode equation inherits.
- **[I2: Interference](/course/i2-interference-youngs-experiment/)**:
  the photon statistics of emitted light.
- **[N4: Superconductivity](/course/n4-superconductivity/)**: the
  other extreme of conduction, zero resistance.
