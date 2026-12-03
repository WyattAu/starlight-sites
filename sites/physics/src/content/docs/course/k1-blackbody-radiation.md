---
title: "K1: Blackbody Radiation: the Ultraviolet Catastrophe"
description: "Kirchhoff's 1859 challenge, Wien's displacement law, Rayleigh's classical answer that diverged to infinity, Planck's December 1900 act of desperation with quantized energy, and the constant that started quantum mechanics."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-k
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
    {"name": "Stage K", "url": "https://physics.wyattau.com/course/"},
    {"name": "K1: Blackbody Radiation", "url": "https://physics.wyattau.com/course/k1-blackbody-radiation/"}
  ]
}
</script>

**Recall prompts.** Before reading: what colour does a hot iron glow?
What is a blackbody? What went wrong with the classical theory at
high frequencies? Failure to answer is the signal to read closely.

**The Defect.** Quantum mechanics is introduced through wave-particle
duality slogans before the experiment that forced it. The physics:
classical physics made one firm, wrong prediction about hot objects'
glow, the energy radiated at high frequencies diverging to infinity
(the "ultraviolet catastrophe"), and Planck's fix, energy exchanged
in packets $E = hf$, was so reluctant that he called it an act of
desperation. The second defect: the story is told as Planck's lone
genius, when Kirchhoff posed the problem in 1859, Wien nearly solved
it, and Planck was trying to explain Wien's law, not to found a
revolution.

**The One-Line Reveal.** A hot body radiates a universal spectrum
depending only on temperature; classical counting predicts infinite
power at high frequency, and Planck's quantum $E = hf$ truncates it:
the universe exchanges energy in packets, and the packet size is
frequency's business.

**History.** Gustav Kirchhoff defined the blackbody in 1859 (a
perfect absorber emits a universal spectrum depending only on
temperature) and challenged physics to compute it: a thirty-year
project. Josef Stefan's 1879 law measured total power $\propto
T^4$, Wilhelm Wien's 1896 formula fit the shape beautifully, and
Lummer and Pringsheim's precision spectra (1900) showed Wien failing
in the infrared. Lord Rayleigh's classical counting (1900, corrected
by Jeans 1905) assigned each electromagnetic mode $\tfrac{1}{2}kT$
of energy (F3's equipartition), giving spectral energy growing with
frequency without bound: infinite total power, the ultraviolet
catastrophe Ehrenfest later named. Max Planck, reluctant revolutionary
and respectable professor, found in December 1900 that a formula
fitting the data emerged from allowing energy exchange in packets
$hf$, "an act of desperation," as he wrote to a colleague: he
believed quantization was a property of the *walls*, not of light.
Einstein's 1905 photoelectric paper (K2) made the quantum light's
own property.

## 1. The Spectrum, and the Classical Catastrophe

A blackbody's spectrum rises from zero at low frequency, peaks at a
frequency set by temperature, and falls again: the stove glows red,
the filament white, the star blue. Classical physics counted modes
(the cavity's standing waves, more per frequency band as frequency
rose) and assigned each $kT$ of average energy, so the power per
band grew as frequency squared without end:

$$
u(f) \propto \frac{8\pi f^2}{c^3}\,kT \quad\rightarrow\quad
\infty
$$

total radiated power infinite, every object should have blasted its
energy away in ultraviolet light instantly: a catastrophe of
arithmetic, and the clearest failure classical physics ever
produced. The universe disagreed.

## 2. Planck's Quantum, and What It Costs

Planck allowed energy to be exchanged only in packets:

$$
E = hf, \qquad h = 6.626\times10^{-34}\,\text{J}\,\text{s}
$$

so high-frequency modes (needing packets of many $hf$) are too
expensive for thermal kicks and sit empty: the divergence truncates,
and the spectrum peaks and falls, matching reality. Wien's
displacement law falls out: the peak frequency scales with
temperature ($f_\text{peak} \propto T$, or wavelength $\lambda_\text{peak}
T = 2.9\,\text{mm}\,\text{K}$), which is why hot iron turns red
then white as its peak sweeps visible. Stefan's total power also
follows: $P/A = \sigma T^4$ with $\sigma = 5.67\times10^{-8}\,
\text{W/(m}^2\text{K}^4)$. The cost was classical physics itself:
energy became a countable quantity, and Planck spent years trying
to undo his own hypothesis.

**Ponder (attempt the counting).** Attempt the classical mode
count yourself: standing waves in a box, more wavelengths fitting at
higher frequency, energy $kT$ each by equipartition. Then attempt
Planck's cut: at what frequency does $hf = kT$ at room temperature,
and why does the catastrophe live above that line?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The mode count grows as $f^2$ (more waves fit in each octave of
frequency), and equipartition gives each $kT$: the product diverges.
Planck's cut: $hf = kT$ at $f = kT/h \approx (1.38\times10^{-23}
\times 300)/6.626\times10^{-34} \approx 6\times10^{12}\,\text{Hz}$,
mid-infrared, about $50\,\mu\text{m}$ wavelength. Below it, packets
are cheap and classical counting works; above it, thermal energy
cannot afford even one packet, modes freeze out, and the spectrum
collapses: the peak sits near the crossover, which is Wien's law
rederived. The catastrophe was real; the quantum was its cure, and
the crossover frequency is the border between classical and quantum
behaviour at any temperature.

</div>
</details>

**Ponder (attempt the temperature read).** Attempt to read a star's
temperature from its colour using Wien's law: the Sun peaks near
$500\,\text{nm}$, Sirius at $240\,\text{nm}$. Compute both
temperatures, and state what the cosmic microwave background's
$1.06\,\text{mm}$ peak says about the universe.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Wien: $T = 2.9\,\text{mm}\,\text{K}/\lambda_\text{peak}$. Sun:
$2.9\times10^{-3}/5\times10^{-7} \approx 5800\,\text{K}$, the
$5{,}800\,\text{K}$ blackbody whose spectrum Stage I painted.
Sirius: $12{,}000\,\text{K}$, a blue-white furnace. The CMB:
$2.9\times10^{-3}/1.06\times10^{-3} \approx 2.7\,\text{K}$, the
universe's own blackbody, a $2.7\,\text{K}$ glow filling all space:
the temperature read from colour is astronomy's thermometer, and
the coldest reading ever taken is the afterglow of Stage L's hot
beginning.

</div>
</details>

:::note[Quick check]

1. (E) Compute the peak wavelength of a $300\,\text{K}$ body, and state
   what band it lives in.
2. (E) Compute the total power radiated by $1\,\text{m}^2$ at
   $1000\,\text{K}$ (blackbody), and at $2000\,\text{K}$: state the
   factor the doubling bought.
3. (M) Compute the photon energy $hf$ for $f = 5\times10^{14}\,\text{Hz}$
   (green light), in joules and electron-volts.
4. (M) State Kirchhoff's definition of a blackbody, and why a cavity
   with a small hole approximates one.
5. (M) Trap: "Planck quantized light, founding quantum theory in one
   stroke." Decide what Planck actually quantized, and who made the
   quantum light's own.
6. (M) Compute the energy of the most energetic thermal photon in the
   cosmic microwave background (peak at $1.06\,\text{mm}$), and its
   temperature equivalent.
7. (H) State why the ultraviolet catastrophe is a counting problem, not
   a force problem, and which law of F3 the fix violates.
8. (H) Synthesise with H5 and F6: state what the blackbody spectrum
   owes to H5's wave picture, and why incandescent bulbs (peak
   infrared) waste their watts.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\lambda = 2.9\,\text{mm}\,\text{K}/300\,\text{K} \approx
9.7\,\mu\text{m}$, mid-infrared: you glow in the dark, which is
why thermal cameras see you and why the greenhouse effect catches
the Earth's own emission.
**2.** $P = \sigma T^4$: $5.67\times10^{-8} \times 10^{12} \approx
56.7\,\text{kW/m}^2$ at $1000\,\text{K}$, sixteen times more
($T^4$) at $2000\,\text{K}$, about $907\,\text{kW/m}^2$: doubling
temperature buys sixteen-fold power, the fourth power's tyranny
that makes filament design a temperature compromise.
**3.** $E = 6.626\times10^{-34} \times 5\times10^{14} = 3.3\times
10^{-19}\,\text{J} \approx 2.1\,\text{eV}$: green light's quantum,
the energy that kicks electrons in the photoelectric effect (K2).
**4.** Absorbs everything incident, reflects nothing; a cavity's
small hole is a light trap, since entering rays bounce until
absorbed: the hole radiates the universal spectrum, which is why
furnace peepholes and the cosmic background are the same object.
**5.** Planck quantized the *exchange* between matter and radiation
(and privately thought it was a wall property); Einstein's 1905
photoelectric paper made the quantum belong to light itself: the
founding was Planck's hypothesis plus Einstein's courage, and the
distinction is why the Nobel committee cited the photoelectric
effect.
**6.** $E = hf = 6.626\times10^{-34} \times (3\times10^8/1.06\times
10^{-3}) \approx 1.9\times10^{-22}\,\text{J} \approx 1.2\,\text{meV}$,
thermal-energy scale (about $kT$ at $2.7\,\text{K}$): the universe's
warmth, after cooling, is millielectronvolts.
**7.** The divergence comes from *counting* modes (finitely many
per band, each demanding $kT$), not from any force's failure; the
fix violates F3's equipartition, denying each mode its $kT$ when
$hf > kT$: the quantum is the exception clause classical statistics
never had.
**8.** The spectrum is the mode structure H5's cavity waves
provide, dressed in Planck's occupancy law; incandescent bulbs at
$2700\,\text{K}$ peak near $1.1\,\mu\text{m}$ (infrared), so most
of their watts leave as heat light eyes cannot use: the quantum's
counting is why lighting efficiency has a classical ceiling and
why LEDs won.

</div>
</details>

:::

## Worked Example: The Furnace Peephole

**Problem.** A furnace cavity at $1500\,\text{K}$ has a peephole of
area $2\,\text{cm}^2$. Compute the radiated power through the hole,
the peak wavelength, and the photon energy there, and decide why the
hole approximates a blackbody better than any surface paint.

**Solution.** Total power:

$$
P = \sigma A T^4 = 5.67\times10^{-8} \times 2\times10^{-4} \times
(1500)^4 \approx 57\,\text{W}
$$

Peak wavelength: $\lambda = 2.9\times10^{-3}/1500 \approx
1.9\,\mu\text{m}$ (near-infrared, the glow just past red). The
photon energy at the peak:

$$
E = hf = \frac{hc}{\lambda} = \frac{6.626\times10^{-34} \times
3\times10^8}{1.9\times10^{-6}} \approx 1.0\times10^{-19}\,\text{J}
\approx 0.65\,\text{eV}
$$

about $kT/4$ per photon, the thermal energy's own currency. The
hole beats paint because a ray entering bounces inside until
absorbed: absorptivity approaching one by geometry rather than
material, which is why calibration laboratories use cavities and
why the universe's background radiation, filtered through the same
physics, is the most perfect blackbody spectrum ever measured.
$\blacksquare$

## Common Pitfalls

- **Thinking the catastrophe predicted anything observable.** It
  predicted infinite power: a mathematical contradiction, not a
  marginal error, and its cure had to be total.
- **Attributing quantization to light in 1900.** Planck quantized
  matter-radiation exchange; K2's photoelectric effect is where the
  quantum becomes light's own property.
- **Confusing Wien's and Stefan's laws.** One locates the peak
  (wavelength $\times$ temperature), the other totals the power
  ($T^4$): temperature's signature and temperature's bill.
- **Forgetting $h$'s smallness.** $6.6\times10^{-34}\,\text{J}\,
  \text{s}$ means quantum grain is invisible at human energy scales,
  which is why the classical world emerged for three centuries
  before anyone noticed the grain.

## Cross-References

- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: the
  equipartition whose violation started the quantum.
- **[H5: Light as an EM Wave](/course/h5-light-as-an-em-wave/)**: the
  modes being counted.
- **[K2: The Photoelectric Effect](/course/k2-photoelectric-effect/)**:
  where the quantum becomes light's own.
- **[Stage M: Statistical Mechanics](/hub/)**: the Bose-Einstein
  counting that generalizes Planck's law.
