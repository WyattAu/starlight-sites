---
title: "K2: The Photoelectric Effect: Light as Quanta"
description: "Hertz's accidental sparks, Lenard's impossible 1902 thresholds, Einstein's 1905 light quanta, and Millikan's decade-long attempt to disprove the photon that ended by measuring h - the experiment the Nobel committee actually cited."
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
    {"name": "K2: The Photoelectric Effect", "url": "https://physics.wyattau.com/course/k2-photoelectric-effect/"}
  ]
}
</script>

**Recall prompts.** Before reading: does brighter light eject faster
electrons? Is there a frequency below which nothing is ejected? How
long does the ejection wait after the light arrives? Failure to
answer is the signal to read closely.

**The Defect.** The photoelectric effect is summarized as "light is
particles," which overstates and understates at once. The physics:
the experiment's three features (a threshold frequency, electron
energy independent of intensity, ejection without measurable delay)
contradict wave theory's specific predictions, and Einstein's
quantum explanation, $hf = K_\text{max} + \phi$, nailed all three
with one sentence. The effect does not prove light "is" particles;
it proves energy exchange with matter is quantized, and the wave's
interference behaviour survives untouched, which is why "wave-
particle duality" means one object with two behaviours, not two
objects taking turns.

**The One-Line Reveal.** Light delivers energy in packets of $hf$:
one packet ejects one electron, paying the surface's work function
$\phi$ and leaving $K_\text{max} = hf - \phi$, so below the
threshold frequency nothing happens regardless of brightness, and
above it brightness buys quantity, never speed.

**History.** Heinrich Hertz noticed the effect in 1887 while
demonstrating radio waves: sparks jumped more readily between
electrodes lit by ultraviolet, an unplanned discovery inside his
planned one. Wilhelm Hallwachs (1888) showed the illuminated plate
charges; Philipp Lenard's 1902 measurement found the ejecta's energy
*independent of intensity* and set by frequency alone, with a sharp
threshold: exactly what wave theory forbade, since a wave should
accumulate energy with brightness and exposure time. Einstein's
1905 paper made Planck's packets into light quanta and wrote the
equation this chapter owns. Robert Millikan, who distrusted the
theory, spent a decade (1905-1916) building a meticulous experiment
to refute it: the measurements confirmed Einstein's equation
exactly, delivered the best value of $h$, and turned Millikan into
the photon's chief experimental witness (his Nobel citation, 1923,
said so). Even Planck and Bohr resisted photons until Arthur
Compton's 1923 X-ray scattering (photon-electron billiards) settled
it; scepticism lasted eighteen years, and the sceptics were the
best.

## 1. The Equation and Its Three Predictions

One electron absorbs one quantum:

$$
hf = K_\text{max} + \phi
$$

with $\phi$ the **work function**, the minimum energy to free an
electron from the surface (sodium $2.3\,\text{eV}$, zinc
$4.3\,\text{eV}$). Three predictions follow, each opposite to wave
theory. **Threshold:** below $f_0 = \phi/h$, no ejection at any
brightness. **Intensity buys count, not speed:** doubling brightness
doubles ejected electrons, leaving $K_\text{max}$ alone.
**No delay:** the first electron leaves within nanoseconds, even in
feeble light, because the packet arrives whole; a wave would need
minutes to concentrate enough energy on one atom. The stopping
potential experiment reads $K_\text{max}$ as a voltage:
$eV_s = hf - \phi$, so a plot of $V_s$ against frequency is a
straight line whose slope is $h/e$, Millikan's measurement.

**Ponder (attempt the classical failure).** Attempt the wave theory's
predictions honestly: where does the energy come from for an electron
that leaves instantly in dim light, why should intensity change the
speed, and why should no threshold exist? Then attempt Lenard's data
against each.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Wave theory: the electron accumulates energy from the field, so dim
light needs minutes (no: ejection is immediate at any brightness);
brighter fields should drive faster electrons (no: $K_\text{max}$
never moved with intensity); any frequency should work given enough
time (no: below threshold, eternity ejects nothing). All three
predictions fail together, which is the signature of a wrong
mechanism rather than a wrong parameter: the packets solve all
three at once, one quantum, one electron, no accumulation stage
existing to wait through.

</div>
</details>

**Ponder (attempt the irony).** Attempt to reconstruct Millikan's
case against Einstein: what did wave theory's successes (I2's
interference, E3's dispersion) make him expect, and how did his
disproof-by-measurement become the theory's best evidence?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Millikan knew light's wave credentials were unbeatable: fringes,
dispersion, diffraction, all measured by better methods than any
particle model offered, and Einstein's quanta looked like
regression to Newton's corpuscles. His experiment measured the
stopping potential across frequencies for sodium, lithium, and
potassium; the lines were straight, parallel, with slopes equal to
$h/e$ to within half a per cent, the prediction of a paper he had
called reckless. He reported it and moved on: the data decided,
and the moral is I2's Poisson spot again, the disproof attempt
becoming the confirmation when the arithmetic refuses to flatter.

</div>
</details>

:::note[Quick check]

1. (E) Compute the threshold wavelength for sodium ($\phi = 2.3\,
   \text{eV}$), and state which band it sits in.
2. (E) Light at $400\,\text{nm}$ hits sodium. Compute $K_\text{max}$ and
   the stopping potential.
3. (M) The same light at double intensity: compute $K_\text{max}$, the
   electron count rate, and which changed.
4. (M) State the three wave-theory predictions the effect contradicts,
   and the packet mechanism behind each correction.
5. (M) Trap: "the photoelectric effect proves light is not a wave."
   Decide the precise claim the effect makes.
6. (M) Compute the work function from a stopping-potential slope of
   $4.1\times10^{-15}\,\text{V}\,\text{s}$ ( volts per hertz), and
   the metal's identity if $\phi = 2.3\,\text{eV}$.
7. (H) Decide why photocells at supermarket doors use near-infrared and
   alkali metals, from the threshold arithmetic.
8. (H) Synthesise with K1 and I2: state what Planck quantized versus
   what Einstein quantized, and what interference behaviour survives
   the packets untouched.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\lambda_0 = hc/\phi = 1240\,\text{eV}\,\text{nm}/2.3\,
\text{eV} \approx 539\,\text{nm}$: green light, just on the visible
edge, which is why alkali photocells respond to the whole visible
band and why sodium street lamps glow where they do. The tempting shortcut is waiting for intensity to eject electrons below threshold; the error is that frequency sets the quantum, and intensity only counts the quanta, so dim blue light wins where bright red fails.
**2.** Photon energy $1240/400 = 3.1\,\text{eV}$; $K_\text{max} =
3.1 - 2.3 = 0.8\,\text{eV}$, stopping potential $0.8\,\text{V}$:
measurable with a student electrometer, the experiment's classroom
scale. **3.** $K_\text{max}$ unchanged at $0.8\,\text{eV}$; the
ejection rate doubles: intensity is a photon *count*, and the
energy per packet depends on frequency alone. **4.** Threshold
(one packet must clear $\phi$, so $hf \ge \phi$), intensity-blind
speed (the packet's energy is $hf$, independent of how many arrive),
no delay (the packet arrives whole, no accumulation): three
failures, one sentence. **5.** It shows light's *energy exchange
with matter is quantized* in packets $hf$; interference (I2)
simultaneously shows propagation is wave-like: one object, wave in
flight, packet in exchange, and the effect is half of that
sentence. **6.** Slope $= h/e = 4.1\times10^{-15}\,\text{V}\,
\text{s}$ gives $h = 4.1\times10^{-15} \times 1.602\times10^{-19}
\approx 6.6\times10^{-34}\,\text{J}\,\text{s}$, Planck's constant,
and $\phi = 2.3\,\text{eV}$ marks sodium: Millikan's plot, with the
intercept reading the metal and the slope reading the universe.
**7.** Alkali metals have $\phi$ near $2$-$2.5\,\text{eV}$, so their
thresholds sit at red-to-green wavelengths: near-infrared LEDs and
visible light both clear the bar, while daylight's abundant photons
keep them armed: threshold arithmetic as product engineering.
**8.** Planck quantized the energy *exchange* (wall to field);
Einstein quantized *light itself*, each packet travelling whole.
What survives untouched: I2's interference and I3's diffraction,
the wave behaviour of propagation, which is why the modern
statement is one object with frequency-dependent packet exchange,
not two objects on schedule.

</div>
</details>

:::

## Worked Example: The Sodium Photocell

**Problem.** A vacuum photocell has a sodium cathode ($\phi = 2.28\,
\text{eV}$). Light of wavelength $400\,\text{nm}$ illuminates it,
and the anode is swept negative until the photocurrent stops at
$V_s$. Compute $K_\text{max}$, $V_s$, the threshold wavelength, and
what the current does when the wavelength stretches to $600\,\text{nm}$.

**Solution.** The photon energy:

$$
hf = \frac{1240\,\text{eV}\,\text{nm}}{400\,\text{nm}} = 3.10\,
\text{eV}
$$

$$
K_\text{max} = hf - \phi = 3.10 - 2.28 = 0.82\,\text{eV}, \qquad
V_s = \frac{K_\text{max}}{e} = 0.82\,\text{V}
$$

The threshold: $\lambda_0 = 1240/2.28 \approx 544\,\text{nm}$,
green. At $600\,\text{nm}$ (orange), each photon carries only
$2.07\,\text{eV}$, less than sodium's work function, and the current
is *exactly zero*: not dimmed, not reduced, gone. Brightness cannot
argue with a threshold; only wavelength can, and that sentence,
written by Lenard's data and explained by Einstein's packets, is
the experiment the Nobel committee cited when it gave Einstein the
1921 prize. $\blacksquare$

## Common Pitfalls

- **Doubling brightness to speed electrons.** Intensity is a count
  of packets; speed is set by frequency. The two dials are
  independent, and the experiment proves it.
- **Summarizing as "light is particles."** The precise claim is
  quantized energy exchange; interference runs simultaneously, and
  K3's matter-wave story will complete the pairing.
- **Forgetting the work function's material dependence.** $\phi$ is
  the surface's property: the same light ejects from cesium and not
  from platinum, and thresholds are materials science.
- **Ignoring contact potentials in real cells.** The measured
  stopping potential includes the cell's internal contact
  difference; precision work corrects it, which is why Millikan's
  decade was longer than the physics.

## Cross-References

- **[K1: Blackbody Radiation](/course/k1-blackbody-radiation/)**: the
  quantization Planck started.
- **[H5: Light as an EM Wave](/course/h5-light-as-an-em-wave/)**: the
  wave whose packets these are.
- **[G4: Potential](/course/g4-potential-and-energy/)**: the
  electron-volt as the native unit of $\phi$.
- **[K3: Matter Waves](/course/k3-matter-waves-and-the-double-slit/)**:
  the reverse exchange: electrons behaving as waves.
