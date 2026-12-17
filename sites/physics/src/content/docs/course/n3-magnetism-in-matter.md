---
title: "N3: Magnetism in Matter"
description: "Curie's 1895 law, Weiss's 1907 domains, the 770-degree temperature where iron forgets, Néel's antiferromagnets, and the zoo from diamagnetism's"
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
    {"name": "N3: Magnetism in Matter", "url": "https://physics.wyattau.com/course/n3-magnetism-in-matter/"}
  ]
}
</script>

**Recall prompts.** Before reading: are all metals magnetic? What
temperature kills iron's magnetism? Why isn't every iron nail a
magnet? Failure to answer is the signal to read closely.

**The Defect.** Magnetism in matter is taught as a zoo of names
(para, ferro, dia) with no organizing principle. The organizing
principle is L2's electron spins in three arrangements: aligned
with the field (paramagnetism, weak), locked aligned in domains
(ferromagnetism, strong), and paired into cancellation
(diamagnetism, weaker still, present everywhere and swamped
wherever the stronger responses appear). The second defect: ferromagnetism's *domains* (Weiss's
1907 hypothesis, confirmed by powder-pattern imaging) explain both
why iron magnets stick and why every iron nail is not a magnet.

**The One-Line Reveal.** All magnetism in matter is electron spins:
unpaired spins align with fields (paramagnetism, $\chi \propto 1/T$),
exchange forces lock them into domains whose orientations decide
whether the bulk is a magnet (ferromagnetism), paired electrons
generate a feeble opposing response (diamagnetism), and temperature
destroys alignment at the Curie point, iron's being $770^\circ\text{C}$.

**History.** Pierre Curie's 1895 doctoral thesis measured
paramagnetic susceptibility falling as $1/T$ (Curie's law) and
ferromagnetism's sudden death at high temperature (the Curie
point). Pierre Weiss hypothesized domains in 1907: regions of
locked alignment whose walls move under external fields; the
powder patterns of 1931 (Bitter figures) made the walls visible,
and Louis Néel added antiferromagnetism (1930s) and ferrimagnetism
(Nobel 1970): lattices of opposing spins that cancel or
half-cancel. The modern magnet record belongs to
neodymium-iron-boron (1984), whose energy product is ten times
alnico's, and whose rare-earth price is the electric-vehicle
motor's supply-chain headline.

## 1. The Zoo, Organized by Spins

**Diamagnetism** (all matter): paired electrons respond to a field
by induced orbital currents that oppose it, $\chi < 0$ at around
$10^{-5}$: copper, gold, water, and the frog that levitated in
Nijmegen's $16\,\text{T}$ magnet. **Paramagnetism** (unpaired
spins): spins align with the field against thermal chaos, $\chi >
0$ and $\propto 1/T$ (Curie's law), around $10^{-3}$ in salts.
**Ferromagnetism** (iron, nickel, cobalt): quantum exchange forces
neighbouring spins to lock parallel within domains of $10^{12}$-
$10^{15}$ atoms; the domains' random orientations cancel in bulk,
and an external field grows favourably-oriented domains at others'
expense until saturation. **Antiferromagnetism/ferrimagnetism**
(chromium, magnetite): opposing sublattices cancel completely, or
cancel incompletely (magnetite's ferrous-ferric imbalance, the
original lodestone's magnetism).

## 2. Domains, Hysteresis, and the Curie Point

A domain wall is a transition region where spin alignment rotates
from one domain's direction to another's; walls cost energy (the
wall's area times wall energy density) but dividing into domains
cuts the external field's energy, so the equilibrium domain size is
a compromise. External fields move walls (soft magnets: easy,
reversible, transformer cores) or pin them (hard magnets: hysteresis
loops wide, permanent magnets). Heating past the **Curie
temperature** thermalizes the alignment: iron's domains dissolve at
$770^\circ\text{C}$, nickel's at $355^\circ\text{C}$, cobalt's at
$1115^\circ\text{C}$, and the magnetism returns on cooling as fresh
domains form, which is the induction cooktop's safety logic and the
demagnetizer's trick.

**Ponder (attempt the nail).** Attempt to explain why an iron nail
sits unmagnetized: what are its domains doing, what does a nearby
magnet do to them, and why does stroking with a magnet leave the
nail magnetized?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The nail's domains point every which way, cancelling in bulk:
randomization costs no energy, and a single-domain nail would carry
a large external field whose energy the domain walls avoid.
Bringing a magnet near pushes favourably-oriented domains to grow
at their neighbours' expense (walls move), magnetizing the nail
temporarily. Stroking drags the walls bodily along the nail,
leaving the domains aligned along the stroke: permanent
magnetization by wall positioning, which is why soft iron loses it
(walls spring back) and hard steel keeps it (defects pin the walls,
which is why hard steel and permanent magnets are the same
material science).

</div>
</details>

**Ponder (attempt Curie's law).** Attempt to derive paramagnetic
susceptibility's $1/T$ dependence: spins aligning against thermal
chaos, the competition whose ratio Curie measured, and the
connection to M2's temperature arithmetic.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Each spin's energy in the field is $\pm\mu B$, and the thermal
competition is Boltzmann's: the aligned fraction exceeds the
anti-aligned by $e^{2\mu B/kT}$. For weak fields the magnetization
becomes $M \propto (\mu B/kT)$: doubling the field doubles
alignment, doubling the temperature halves it, and
$\chi = C/T$ falls out with Curie's constant $C$ set by the spin
density and moment. The $1/T$ is entropy versus energy, M2's
slope arithmetic at one spin: alignment orders (entropy cost),
heat punishes ordering (thermal chaos), and Curie's law is the
exchange rate measured.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) List the five magnetic behaviours with one material each, and
   rank them by strength.
2. (E) Compute iron's Curie temperature in kelvin, and state what
   happens to a magnetized screwdriver heated past it in a bonfire.
3. (M) State what exchange force does and what distinguishes
   ferromagnetism from paramagnetism.
4. (M) Compute a domain's linear size for $10^{13}$ spins at iron's
   atomic density ($8.5\times10^{28}\,\text{m}^{-3}$).
5. (M) Trap: "all metals are attracted to magnets." Decide which
   families the claim covers and what copper and gold do.
6. (M) Explain what hysteresis means for a transformer core, and why
   laminations and soft iron are chosen.
7. (H) Decide why diamagnetism is called "universal and invisible
   in normal settings," and which famous demonstration made it
   visible.
8. (H) Synthesise with L2 and H2: state which L2 property all of this
   chapter's magnetism runs on, and which H2 counting the domains
   amplify.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the frog levitated because diamagnetism is universal and the magnet was strong enough; ask what field strength the frog's water content demands. Slot 8: the Curie temperature is where thermal chaos overwhelms the exchange force.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Ferromagnetic (iron, strongest; domains lock), ferrimagnetic
(magnetite; sublattices half-cancel), paramagnetic (aluminium;
spins align, $\chi \propto 1/T$), antiferromagnetic (chromium;
sublattices cancel), diamagnetic (copper, water, everything;
induced opposition, $\chi < 0$, weakest): five families, one spin
origin. The tempting shortcut is equating magnetic response with ferromagnetism; the error is that diamagnetism is universal, and para and ferro are ordered stages above it with different temperature dependence.
**2.** $1043\,\text{K}$ ($770^\circ\text{C}$); the screwdriver's
domains thermalize into disorder and the tool demagnetizes in the
fire, recovering its iron but not its memory: the Curie point is
why quenching and heat treatment rewrite magnet history.
**3.** Exchange (a quantum effect favouring parallel neighbour
spins in iron) locks spins into domains *without* a field;
paramagnetism aligns only against a field and forgets when it
leaves. Ferromagnetism remembers; paramagnetism does not.
**4.** $n_d = 10^{13}/8.5\times10^{28} \approx 1.2\times
10^{-16}\,\text{m}^3$, cube root $\approx 5\times10^{-6}\,\text{m}$:
five microns, matching the powder-pattern domains Bitter's figures
imaged in 1931.
**5.** The claim covers ferromagnets (iron, nickel, cobalt) and
weakly paramagnets (aluminium, platinum); copper, gold, silver,
and bismuth are diamagnetic, *repelled* feebly, and water's
diamagnetism is the frog levitation's physics: "metals are
magnetic" covers two families out of five.
**6.** Hysteresis is the magnetization lagging the field, and the
loop's area is energy burned per cycle: transformer cores want
narrow loops (soft iron, laminated to cut eddy currents), so the
 AlternatingCurrent cycle heats the core as little as possible.
**7.** Diamagnetism exists in everything (paired electrons respond
oppositely) but loses to stronger responses; it became visible
when Andre Geim levitated a live frog in a $16\,\text{T}$ magnet
(2000, Ig Nobel then real Nobel 2010 for graphene): diamagnetism's
moment, lifting biology with pure $\chi < 0$.
**8.** Every behaviour runs on electron spin's magnetic moment
(L2's intrinsic $\hbar/2$ plus orbital contributions), and the
domains multiply the response by H2's counting: the coil's field
aligns domains, and the domains' alignment builds fields a
thousandfold, the amplifier that made electromagnets, motors, and
recording possible.

The trap is assuming every metal is attracted to a magnet: the error
is that copper, gold, and water are diamagnetic and feebly repelled,
the exchange alignment is quantum rather than dipolar, and heating
past the Curie point erases ferromagnetic order the metal's chemistry
cannot restore.

</div>
</details>

:::

## Worked Example: The Induction Cooktop's Secret

**Problem.** An induction cooktop heats a ferromagnetic pan but
ignores an aluminium one. Compute how the pan's Curie temperature
bounds its use, why the pan must be ferromagnetic for the eddy
currents to couple efficiently, and what happens at the pot's
centre where the field is strongest.

**Solution.** The cooktop's coil (H2's field at
$20$-$100\,\text{kHz}$) drives eddy currents in the pan's base; the
heating is resistive ($I^2R$) in the pan's own metal, and
coupling's efficiency depends on the pan's high magnetic
permeability concentrating the field lines through the base. Iron's
$\mu_r \approx 4000$ concentrates the flux; aluminium's $\mu_r
\approx 1$ passes it unattended, so the aluminium pan sees almost
no induced current: the cooktop is a transformer with the pan as
its shorted secondary, and the pan must be the iron-bearing half.
The pan's temperature cannot exceed iron's Curie point while it
remains ferromagnetic: past $770^\circ\text{C}$ the permeability
collapses, coupling drops, and heating self-throttles. The pot's
centre field is strongest at the coil's core, so the base's outer
ring heats first, and the cooktop's temperature sensors read the
curie-limited plateau: the physics of this chapter, running dinner.
$\blacksquare$

## Common Pitfalls

- **Thinking spin alignment needs a magnet in ferromagnets.**
  Exchange locks domains spontaneously; the external field only
  chooses *which* domains grow.
- **Calling every attraction "magnetic."** Paper sticking to a
  charged comb is electrostatic polarization (G1); iron sticking
  to a magnet is ferromagnetic domain growth (this chapter): same
  verb, different physics.
- **Forgetting diamagnetism's universality.** Every material has
  it; it is *visible* only where the stronger responses are absent,
  which is why the frog levitated and the copper pipe slows magnets
  (H3's eddy currents doing the braking instead).
- **Confusing Curie temperature with melting point.** Iron melts at
  $1538^\circ\text{C}$ but forgets its magnetism at
  $770^\circ\text{C}$: the magnetic death comes long before the
  material's.

## Cross-References

- **[L2: Spin and Pauli](/course/l2-spin-and-the-pauli-principle/)**:
  the spins this chapter arranges.
- **[H2: Ampere's Law](/course/h2-amperes-law/)**: the fields the
  domains amplify.
- **[M2: Boltzmann's Entropy](/course/m2-boltzmanns-entropy-and-temperature/)**:
  the slope Curie's law measures.
- **[N4: Superconductivity](/course/n4-superconductivity/)**: the
  perfect diamagnet, and where $\chi$ hits its floor.
