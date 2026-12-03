---
title: "M5: Phase Transitions and the States of Matter"
description: "Andrews' 1869 critical point where liquid and gas merge, the van der Waals loops that had to be replaced by straight lines, Gibbs' phase rule, Landau's order parameters, and the universality that gives wildly different systems identical exponents."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-m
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
    {"name": "Stage M", "url": "https://physics.wyattau.com/course/"},
    {"name": "M5: Phase Transitions", "url": "https://physics.wyattau.com/course/m5-phase-transitions/"}
  ]
}
</script>

**Recall prompts.** Before reading: what happens at a substance's
triple point? What is a supercritical fluid? Why do different
substances' phase transitions show the same exponents? Failure to
answer is the signal to read closely.

**The Defect.** Phase transitions are taught as lines on a diagram
with latent heats memorized, and the two deep facts are skipped.
First: phases *end*. Above the critical point, liquid and gas are
one substance, indistinguishable, and the boiling line stops:
no boundary exists to cross. Second: at transitions
matter displays **critical opalescence** (clouds of density
fluctuations at every scale) and its exponents turn out *universal*,
shared by magnets, fluids, and mixtures, a fact that needed
Kadanoff and Wilson's renormalization group to explain and earned
the 1982 Nobel.

**The One-Line Reveal.** A phase diagram is a map of which
macrostate wins the multiplicity contest, and phase boundaries are
where two winners tie: latent heat is the multiplicity jump's
price, the critical point is where the distinction dies, and near
it, universality makes every substance behave the same.

**History.** Thomas Andrews mapped carbon dioxide's isotherms in
1869 and discovered the critical point: above $31^\circ\text{C}$
the liquid-gas boundary vanished, and the gas could not be
liquefied by pressure alone. Van der Waals's 1873 thesis (F2's
equation) described the loops, and Maxwell's 1875 construction
replaced the unphysical loops with a straight line, deriving the
coexistence conditions. Gibbs's phase rule (1875-78) organized all
equilibria by counting degrees of freedom. Heike Kamerlingh Onnes
liquefied helium in 1908 (Nobel 1913), opening the cryogenic
regime where N4's superconductivity waited. Friedrich Reinitzer
found liquid crystals in 1888 (cholesterol from carrots, double
melting points) and the fourth state of solid-fluid order entered
the display industry. Kenneth Wilson's renormalization group
(1971, Nobel 1982) explained universality: at criticality, systems
become scale-invariant, and all microscopic details wash out.

## 1. The Phase Diagram: a Map of Winning Macrostates

Each region of a pressure-temperature diagram is a phase whose
free energy is lowest there; boundaries are ties, and crossings pay
**latent heat** (the multiplicity jump's energy price: water's
$2.26\,\text{MJ/kg}$ evaporating). The **triple point** is where
solid, liquid, and gas coexist (water's: $0.01^\circ\text{C}$,
$611.7\,\text{Pa}$, the kelvin's defining point); the **critical
point** is where liquid and gas become identical (water's:
$374^\circ\text{C}$, $218\,\text{atm}$), beyond which a
**supercritical fluid** fills the map: liquid-like density, gas-like
flow, no boundary to cross. Supercritical carbon dioxide
($31^\circ\text{C}$, $73.8\,\text{atm}$) decaffeinates coffee,
dry-cleans, and extracts hops: the critical point as an industry.
Water's own diagram has the famous anomalies (ice floats, melting
line tilts backwards, $15$ known solid phases), each one a
hydrogen-bond geometry's fingerprint.

## 2. Universality: the Same Exponents Everywhere

Near a critical point, quantities follow power laws: density
difference $\propto (T_c - T)^{0.325}$, correlation length grows
without bound, and fluctuations appear at every scale (critical
opalescence: the fluid clouds). The shock, proven by the
renormalization group: the exponents depend not on the substance
but on *symmetry and dimension*. A magnet's spin transition and a
fluid's critical point share exponents because both reduce to the
same coarse-grained mathematics (the Ising model, L2's lattice
cousin): universality is the statement that microscopic detail
dies at criticality, and the phase transition is the most
democratic phenomenon in physics.

**Ponder (attempt the vanishing).** Attempt to see what happens at
the critical point: why does the meniscus disappear, what does
critical opalescence look like, and what is the fluid's density
there?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

At the critical temperature, liquid and gas densities *equalize*:
there is no density difference for the meniscus to mark, so the
boundary fades and vanishes. Near the point, density fluctuations
appear at every scale, scattering light of all wavelengths: the
fluid turns milky (opalescence), the visual signature of a
correlation length diverging. At the critical density the fluid is
supercritical: about $0.3$ to $0.5\,\text{g/cm}^3$, liquid-like
density with gas-like viscosity, a solvent that diffuses through
solids and dissolves like a liquid, which is why decaffeination,
dry cleaning, and chromatography run on it. The phases do not
transform at the critical point; they *merge*, and the distinction
itself dies.

</div>
</details>

**Ponder (attempt the universality).** Attempt to see why a magnet
and a fluid share critical exponents: what could a nickel lattice's
spin alignment and a kettle's density fluctuations possibly have in
common, and what does the renormalization group's coarse-graining
say?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

At criticality the correlation length diverges: fluctuations exist
at every scale, from atomic to macroscopic. Coarse-grain the
system, replacing blocks of atoms with blocks of blocks, and the
description stays *the same shape*: only two things survive the
washing, the symmetry of the order parameter and the dimension of
space. Nickel's spins and a fluid's density both live in the
two-dimensional order-parameter, three-dimensional space class,
so both share exponents: the Ising universality class. The
renormalization group is the machine that formalizes the washing,
and its prediction that exponents are universal, independent of
microscopic chemistry, is one of physics' deepest verified claims.

</div>
</details>

:::note[Quick check]

1. (E) (E) State water's triple point conditions, and why the kelvin is
   anchored near it.
2. (E) Compute the pressure at which water boils on Everest's summit
   ($P \approx 0.35\,\text{atm}$), from the Clausius-Clapeyron
   relation's direction, and state what temperature results.
3. (M) Define supercritical fluid, and state its two contradictory
   properties.
4. (M) State Gibbs' phase rule $F = C - P + 2$, and compute the degrees
   of freedom at water's triple point.
5. (M) Trap: "at the critical point the substance is part liquid and
   part gas." Decide the error and the correct statement.
6. (M) Compute the energy to vaporize $1\,\text{kg}$ of water at
   $100^\circ\text{C}$, and compare with heating it from $0^\circ
   \text{C}$: state what the difference's size means.
7. (H) Decide why liquid crystals have a phase of their own, and what
   the order parameter is there.
8. (H) Synthesise with F5 and M4: state which law the phase boundary
   ties equalize (free energies), and which statistics helium-4's
   superfluid transition runs on.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the distinction between liquid and gas ceases to exist; ask what the meniscus looks like at the critical point. Slot 8: supercritical CO2 dissolves like a liquid and flows like a gas.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $0.01^\circ\text{C}$ at $611.7\,\text{Pa}$: three phases
coexist, and the triple point's temperature is reproducible to
microkelvin by any laboratory, which is why the kelvin was defined
there (now via $k_B$, with the water point preserved as a
calibration). The tempting shortcut is extrapolating a gas's smooth equation of state through the critical point; the error is that non-analyticity is the transition's signature, and no smooth fit survives the diverging susceptibility.
**2.** Lower pressure means lower boiling temperature: near
$0.35\,\text{atm}$ water boils around $72^\circ\text{C}$, which is
why mountain tea is weak and pressure cookers reverse the trick by
raising the pressure to $2\,\text{atm}$ and the boiling point to
$120^\circ\text{C}$.
**3.** A fluid above its critical temperature and pressure, beyond
the boiling line: liquid-like density (dissolving power) with
gas-like viscosity and diffusivity (penetrating solids). Neither
phase, one substance.
**4.** $F = C - P + 2$: components minus phases plus two. At
water's triple point, $F = 1 - 3 + 2 = 0$: no freedom at all, the
pressure and temperature are fixed, which is why triple points
make laboratory standards.
**5.** At the critical point the substance is *neither*: the
distinction between liquid and gas ceases to exist, densities
merge, and calling it "part liquid, part gas" imports a boundary
that has evaporated with the meniscus.
**6.** Vaporizing: $2.26\,\text{MJ}$; heating $0$ to $100^\circ
\text{C}$: $419\,\text{kJ}$. Breaking hydrogen bonds costs five
times the warming, which is why steam burns worse than boiling
water and why sweating works: the latent heat is the coolant.
**7.** Liquid crystals flow like fluids but keep orientational
order: the order parameter is the average molecular alignment,
zero in the isotropic liquid, nonzero in the nematic phase. The
display industry runs on electric fields tilting that order
parameter pixel by pixel.
**8.** Phase boundaries tie free energies (M3's $F = -kT\ln Z$),
which is the second law's bookkeeping in diagram form; and
helium-4's superfluid transition is Bose statistics condensing
(M4's counting at $2.2\,\text{K}$), with helium-3's fermion
version needing pairs (N4's cousin).

</div>
</details>

:::

## Worked Example: The Coffee Decaffeinator

**Problem.** Supercritical $\text{CO}_2$ extracts caffeine with
water as co-solvent at $90^\circ\text{C}$ and $250\,\text{atm}$.
Confirm the fluid is supercritical ($T_c = 31.1^\circ\text{C}$,
$P_c = 73.8\,\text{atm}$), compute how far past the critical
coordinates the process runs, and decide why the solvent is ideal
for food.

**Solution.** The process runs at $90/31.1 \approx 2.9$ times the
critical temperature and $250/73.8 \approx 3.4$ times the critical
pressure: deep in the supercritical region, where $\text{CO}_2$ has
liquid-like density (dissolving caffeine) and gas-like diffusivity
(walking into solid coffee beans). The solvent's virtues: carbon
dioxide is non-toxic, cheap, chemically inert at these conditions,
and *removes itself* when the pressure drops, sublimating out of
the decaffeinated beans with zero residue. The critical point's
engineering is invisible to the coffee drinker and complete in the
physics: past $31^\circ\text{C}$ and $73.8\,\text{atm}$, the
liquid-gas distinction that constrains every ordinary solvent has
ceased to exist, and extraction runs in the merged phase's
properties. $\blacksquare$

## Common Pitfalls

- **Drawing the boiling line past the critical point.** The line
  terminates; beyond it, no boiling exists because no distinction
  exists, and "heating a liquid at fixed pressure past $T_c$" is
  crossing a line that isn't there.
- **Confusing the triple point with the freezing point.** The
  triple point is a pressure-temperature coordinate where three
  phases coexist; water's freezing point at one atmosphere is a
  different, ordinary landmark.
- **Reading latent heat as temperature change.** Latent heat changes
  the *phase* at constant temperature, which is why the
  Clausius-Clapeyron relation ties it to the boundary's slope.
- **Expecting exponents to depend on the substance.** Universality
  says otherwise: the exponents depend on symmetry and dimension,
  and every Ising-class system shares them.

## Cross-References

- **[F2: The Ideal Gas](/course/f2-the-ideal-gas/)**: van der Waals'
  corrections and the loops.
- **[M4: Quantum Statistics](/course/m4-quantum-statistics/)**: the
  condensation that superfluidity runs on.
- **[F5: The Second Law](/course/f5-the-second-law/)**: the entropy
  jumps latent heats price.
- **[Stage N: Condensed Matter](/hub/)**: the solid phases, bands,
  and magnets next door.
