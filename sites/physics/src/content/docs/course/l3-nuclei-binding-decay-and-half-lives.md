---
title: "L3: Nuclei: Binding, Decay, and Half-Lives"
description: "Becquerel's 1896 fogged plates, the Curies' radium, Rutherford's alpha and the exponential half-life, Chadwick's 1932 neutron, the binding-energy curve with iron at the summit, and carbon dating's arithmetic that reads ages from atom counts."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-l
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
    {"name": "Stage L", "url": "https://physics.wyattau.com/course/"},
    {"name": "L3: Nuclei", "url": "https://physics.wyattau.com/course/l3-nuclei-binding-decay-and-half-lives/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is a half-life? What holds a
nucleus together against proton repulsion? Why is iron the end of
the stellar fusion road? Failure to answer is the signal to read
closely.

**The Defect.** Nuclear physics is taught as decay vocabulary
(alpha, beta, gamma) with half-lives memorized per isotope. The
physics: the binding-energy curve *explains* which nuclei can
release energy (J3's ledger), decay is the K5 tunnelling leak with
an exponential whose rate no chemistry can touch, and the half-life
is a population statistic, not a countdown on individual atoms: a
single nucleus has no age, only a probability per second.

**The One-Line Reveal.** The nucleus is protons and neutrons bound
by the strong force against proton repulsion, with binding energy
per nucleon peaking at iron: fusion below iron and fission above it
both climb the curve, decay rates are per-nucleus probabilities
that sum to a clean exponential, and half-lives run from
microseconds to $10^{24}$ years by K5's exponential arithmetic.

**History.** Henri Becquerel's 1896 discovery was accidental
bookkeeping: uranium salts left on a wrapped photographic plate
fogged it, and the fog had no light source. Marie and Pierre Curie
processed tonnes of pitchblende to isolate polonium and radium
(1898), Marie's radium becoming the era's scientific celebrity and
her hands the era's cautionary tale. Rutherford named alpha and
beta (1899), proved alpha to be helium (1908, Nobel in chemistry,
a joke he relished), and with Soddy stated the exponential decay
law (1902): transmutation was real, alchemy's dream delivered by
accident. James Chadwick found the neutron in 1932, completing the
nucleus; Otto Hahn and Fritz Strassmann's December 1938 chemistry
found barium in neutron-bombarded uranium, and Lise Meitner with
Otto Frisch, exiled from Germany, explained it over a Christmas
walk as fission: the nucleus as a wobbling drop that splits,
releasing J3's two hundred megaelectronvolts per event. The
fission chain reaction's history is this chapter's dark twin, and
its physics is one exponential.

## 1. Binding Energy: the Curve That Rules the Road

Nuclei weigh less than their parts: the mass defect (J3) is the
binding energy, and per nucleon it climbs from hydrogen to a peak
at iron-56 ($8.8\,\text{MeV}$/nucleon) before descending slowly to
uranium ($7.6$). Fusion of light nuclei and fission of heavy ones
both move *up* the curve, releasing energy; iron is the summit
neither can profit from, which is why stellar cores end as iron and
why supernovae must supply everything heavier. The strong force
binds only at femtometre range, so above roughly fifty protons the
Coulomb repulsion (G2, now inside the nucleus) forces the ledger to
prefer adding neutrons: heavy nuclei grow neutron-rich, and
instability creeps in from both sides, proton-rich and
neutron-rich, until every possible nucleus is radioactive beyond
bismuth.

## 2. Decay, Half-Lives, and the Exponential

Decay is a per-nucleus probability per unit time, $\lambda$, which
sums over a population to

$$
N(t) = N_0 e^{-\lambda t}, \qquad t_{1/2} = \frac{\ln 2}{\lambda}
$$

the half-life: the time for half of any population to decay,
independent of chemistry, temperature, pressure, or history. Alpha
decay tunnels (K5), beta decay converts a neutron to a proton via
the weak force (Stage L4's carrier), and gamma decay sheds
excitation as photons. The exponential's uses are enormous:
carbon-14's $5730$-year half-life dates organic remains (atmospheric
ratio $N_0/N$ read by counting), uranium-lead's $4.5$-billion-year
chain dates the Earth, and medical tracers exploit short half-lives
to vanish before the patient does.

**Ponder (attempt the dating).** Attempt carbon dating's arithmetic:
a wooden beam holds $25\%$ of the atmospheric carbon-14 ratio. How
old is it, and what three assumptions does the method ride on?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$N/N_0 = 1/4$ means two half-lives: $t = 2 \times 5730 \approx
11{,}460$ years. The assumptions: atmospheric carbon-14's ratio has
been constant (calibration curves from tree rings correct its
wobble), the sample's carbon cycle closed at death (no contamination
or conservation chemicals), and the half-life's $5730$ years is
known (Libby's original $5568$ needed correction). The method's
reach is about ten half-lives, $50{,}000$ years, past which the
remaining $0.1\%$ drowns in noise: every radiometric clock has a
range set by its exponential, and the honest date carries its
assumptions as error bars.

</div>
</details>

**Ponder (attempt the barium).** Attempt the 1938 puzzle: Hahn and
Strassmann bombarded uranium with neutrons expecting heavier
elements, and their chemistry kept insisting on barium (half of
uranium's mass, a light element). Attempt to see why barium was
impossible under every nuclear model of the day, and what Meitner
and Frisch's Christmas walk added.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Every model of 1938 let neutrons knock protons or alphas out, small
crumbs: ejecting a fragment half the nucleus's size was forbidden
by the barrier's height, which is why Hahn (a chemist, certain of
his barium) deferred to Meitner (the physicist, exiled in Sweden).
Meitner and Frisch computed the liquid-drop arithmetic: a
neutron-excited uranium nucleus wobbles into a peanut, Coulomb
repulsion pinches the neck, and two fragments fly apart carrying
$200\,\text{MeV}$ (the mass defect, J3's ledger cashed), with two
or three fresh neutrons released to trigger the next split. Frisch
named it fission after biology's cell division, and the chain
reaction's mathematics was already sitting in the exponential this
chapter teaches: each fission's neutrons being the population's
growth rate.

</div>
</details>

:::note[Quick check]

1. (E) Compute the decay constant of carbon-14 ($t_{1/2} = 5730$ yr),
   in per-year units.
2. (E) A sample shows $12.5\%$ of atmospheric carbon-14. Compute its
   age.
3. (M) State the three decay modes, what each changes in the nucleus,
   and which K5 mechanism drives the first.
4. (M) Compute the mass defect and binding energy per nucleon of
   helium-4 ($4.0026\,\text{u}$; parts: $2p + 2n = 4.0319\,\text{u}$).
5. (M) Trap: "after two half-lives, the radioactive material is gone."
   Decide what remains and what the population statistic says.
6. (M) Decide why heavy nuclei grow neutron-rich, and what the N-Z
   ratio's drift means for stability.
7. (H) Decide why iron can't power a star or a reactor, from the
   binding curve.
8. (H) Synthesise with J3 and K5: state which law supplies the fission
   energy, and which supplies the decay's timescale.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\lambda = \ln 2/5730 \approx 1.21\times10^{-4}\,
\text{yr}^{-1}$, about one decay per $8{,}270$ years for any given
nucleus: the per-nucleus rate is the slow thing, the population
statistic is the sharp one. The tempting error is waiting for one
particular nucleus to decay on schedule; decay is stochastic case by
case, and only the ensemble obeys the exponential clock.
**2.** $12.5\% = 1/8$ is three half-lives: $17{,}190$ years, the
range where calibration curves earn their keep.
**3.** Alpha: nucleus loses two protons and two neutrons (tunnels,
K5). Beta-minus: neutron becomes proton plus electron plus
antineutrino (weak force). Gamma: excited nucleus sheds photons,
changing nothing but energy. **4.** Defect $= 4.0319 - 4.0026 =
0.0293\,\text{u} \times 931.5\,\text{MeV/u} \approx 27.3\,\text{MeV}$,
divided by four: $6.8\,\text{MeV}$/nucleon, already near the
curve's shoulder, which is why helium is the fusion product and
not a waystation.
**5.** After two half-lives a quarter remains, and remains
radioactive at a quarter's rate: "gone" never arrives
mathematically, and the statistic speaks of populations, not
individual nuclei, each of which has no age at all.
**6.** Coulomb repulsion grows as proton pairs, the strong force
only as contacts, so above medium mass the ledger prefers
neutrons: lead needs $126$ neutrons against $82$ protons, and the
N-Z drift past bismuth is why no superheavy isotope is stable.
**7.** Iron sits at binding energy's peak: fusing past it or
fissioning down from it *costs* energy on J3's ledger, so iron
cores can only cool and collapse, which is why supernovae must
supply the heavier elements by spending, not harvesting.
**8.** J3's $E = \Delta m\,c^2$ supplies fission's and fusion's
energy (the mass defect cashed); K5's tunnelling exponential
supplies decay's timescale: one law for the energy, another for
the when, and the half-life table is the second law's printout.

</div>
</details>

:::

## Worked Example: The Museum's Wooden Case

**Problem.** A museum's wooden case shows $6.25\%$ of the
atmospheric carbon-14 ratio. Compute its age, the uncertainty from
a $\pm 2\%$ ratio measurement, and decide whether the case could
plausibly predate the artefacts it holds (which are dated
$28{,}000$ years old).

**Solution.** $6.25\% = 1/16$ is four half-lives:

$$
t = 4 \times 5730 = 22{,}920\,\text{years}
$$

The measurement uncertainty: $\pm 2\%$ of ratio near $1/16$ maps
through the logarithm to roughly $\pm \ln(1.02)/\lambda \approx
\pm 160$ years per the ratio's direct translation, with
contamination and calibration dominating at this depth: quote
$\pm 400$ years honest. The case at $22{,}920$ years is younger
than the $28{,}000$-year artefacts, so a museum-age mismatch is
implausible by six millennia: the case is a modern fake, or the
artefact's dating is wrong, and carbon arithmetic referees. The
same exponential that dates Tutankhamun's furniture dates
forgeries, and the referee's rulebook is one line: half the
remaining sample per $5730$ years. $\blacksquare$

## Common Pitfalls

- **Reading half-life as a countdown.** Individual nuclei have no
  age and no alarm clock: the exponential is a population's
  survival curve, and "this atom is due" has no meaning.
- **Assuming chemistry can touch decay rates.** Decay constants are
  nuclear; temperature, pressure, bonding, and ionization change
  nothing measurable (electron-capture decays are the tiny,
  known exception).
- **Applying carbon dating outside its range.** Fifty thousand
  years is the practical edge; dinosaur bones go to uranium-lead
  and potassium-argon clocks, and picking the wrong isotope is the
  field's classic blunder.
- **Confusing activity with dose.** Activity (decays per second)
  is the source's property; dose depends on energy, absorption, and
  distance, and the two are related by arithmetic that runs through
  the body's geometry.

## Cross-References

- **[J3: E = mc²](/course/j3-relativistic-energy/)**: the mass defect
  that powers fission and fusion.
- **[K5: The Uncertainty Principle](/course/k5-the-uncertainty-principle/)**:
  the tunnelling that sets decay's clock.
- **[L2: Spin and Pauli](/course/l2-spin-and-the-pauli-principle/)**:
  the nucleons' quantum states inside the well.
- **[L4: The Standard Model](/course/l4-particles-and-the-standard-model/)**:
  the weak force's carrier, and the deeper inventory.
