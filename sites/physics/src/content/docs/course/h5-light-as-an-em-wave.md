---
title: "H5: Light as an Electromagnetic Wave"
description: "Maxwell's prediction stretched across eighteen orders of magnitude: Herschel's infrared thermometer past the red, Ritter's ultraviolet, Rontgen's hand photograph, Marconi's transatlantic spark - and the polarization that proves the wave is transverse."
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
    {"name": "H5: Light as an EM Wave", "url": "https://physics.wyattau.com/course/h5-light-as-an-em-wave/"}
  ]
}
</script>

**Recall prompts.** Before reading: what oscillates in a light wave?
Are all electromagnetic waves the same speed? What does polarizing
sunglasses block? Failure to answer is the signal to read closely.

**The Defect.** Light is taught as rays in optics and as a wave in
physics, and the connection to Maxwell's fields stays invisible: the
student cannot say what oscillates, why the wave is transverse, or
why radio and gamma rays are the same phenomenon at different
wavelengths. The deeper defect is the spectrum's history: the
infrared, ultraviolet, X-rays, and radio were each discovered by
different methods in different centuries, and the discovery that
they are *one substance* at different frequencies is Maxwell's, made
from two constants and confirmed twenty-two years later.

**The One-Line Reveal.** Light is a transverse electromagnetic wave:
$\mathbf{E}$ and $\mathbf{B}$ perpendicular to each other and to the
travel direction, oscillating in phase at speed $c$, carrying energy
$\tfrac{1}{2}\varepsilon_0 E^2 + B^2/2\mu_0$ per cubic metre, and the
entire spectrum, radio to gamma, is the same wave with wavelength
traded for frequency.

**History.** The spectrum was assembled piecewise before anyone knew
it was one object. William Herschel, in 1800, moved a thermometer
past the red end of a prism's spectrum and found warmth where no
light was: infrared. Johann Wilhelm Ritter, in 1801, found silver
chloride darkening past the violet: ultraviolet. James Clerk
Maxwell's 1865 theory said any frequency should propagate, and
Heinrich Hertz's 1887 sparks produced microwaves-scale waves in the
laboratory. Wilhelm Röntgen's December 1895 discovery of X-rays
(fluorescing a screen across the room from a Crookes tube) produced
the first medical image, his wife Anna Bertha's hand with its
wedding ring, and she said she had "seen her death"; he took the
first Nobel Prize in Physics in 1901. Paul Villard added gamma rays
in 1900, and Guglielmo Marconi's 1901 transatlantic spark closed the
radio half of the spectrum. The unity was Maxwell's; the pieces were
everyone's.

## 1. The Wave and Its Energy

The wave's anatomy, from H4: $\mathbf{E}$ and $\mathbf{B}$
perpendicular to each other and to the propagation direction, in
phase, with $B = E/c$. The energy density is

$$
u = \tfrac{1}{2}\varepsilon_0 E^2 + \frac{B^2}{2\mu_0}
= \varepsilon_0 E^2
$$

(the two halves are equal), and it streams forward at $c$: the
intensity, in $\text{W/m}^2$, is $I = \tfrac{1}{2}c\varepsilon_0
E_0^2$ for amplitude $E_0$. Sunlight at Earth's orbit carries
$I = 1361\,\text{W/m}^2$, which corresponds to electric amplitudes
near $1000\,\text{V/m}$: the quiet hum of the field is comparable to
household wiring's voltage scale, oscillating $5\times10^{14}$ times
per second.

## 2. The Spectrum: One Substance, Eighteen Decades of Scale

| Band | Wavelength | Discovery | Typical source |
|---|---|---|---|
| Radio | $> 1\,\text{m}$ | Hertz 1887, Marconi 1901 | antennas |
| Microwave | $1\,\text{mm}$-$1\,\text{m}$ | 1930s radar | magnetrons |
| Infrared | $700\,\text{nm}$-$1\,\text{mm}$ | Herschel 1800 | warm bodies |
| Visible | $400$-$700\,\text{nm}$ | all of history | $5{,}800\,\text{K}$ surfaces |
| Ultraviolet | $10$-$400\,\text{nm}$ | Ritter 1801 | the Sun |
| X-ray | $0.01$-$10\,\text{nm}$ | Röntgen 1895 | fast electrons on metal |
| Gamma | $< 0.01\,\text{nm}$ | Villard 1900 | nuclei |

Every band travels at $c$ in vacuum; what changes with wavelength is
*how matter answers*. Microwaves rotate polar molecules (the oven);
infrared jiggles bonds (the heat lamp); visible drives electron
transitions (colour); UV strips electrons (sunburn); X-rays and
gammas penetrate electron shells and read nuclei (the radiograph).
The interactions differ; the vacuum travel does not.

**Ponder (attempt the polarization).** Sound waves are longitudinal
compressions and cannot be polarized; light can be. Attempt the
argument from transversality: what does a polarizing filter select,
why does a second filter at $90^\circ$ kill the beam completely, and
what does two filters at $45^\circ$ let through?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A polarizing filter passes the field component parallel to its axis:
it selects one transverse direction out of the wave's possible
orientations. Two filters at $90^\circ$ pass orthogonal components,
so the second receives nothing: darkness, total, which longitudinal
sound could never exhibit and which proves light's transversality.
Two filters at $45^\circ$: the first passes half the intensity, the
second passes half of that, and the counterintuitive fact is that
*inserting* a middle filter revives light between two crossed ones,
because the middle filter rotates the polarization into a direction
the final filter can pass. Malus's law, $I = I_0\cos^2\theta$, is
the arithmetic of all three cases.

</div>
</details>

**Ponder (attempt the unity).** Attempt to explain how the same
travelling field can cook dinner, read bones, and paint sunsets:
what changes with wavelength in the *interaction*, and what stays
fixed in the *travelling*?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Fixed: speed, transversality, the energy-density formulas, the
reflection and refraction rules. Changed: the resonances matter
responds with. At microwave wavelengths, water molecules rotate; at
infrared, molecular bonds stretch; at visible, electron energy
levels tick (and the sky's blue is scattering with a wavelength
dependence, Stage I's subject); at X-ray, the wave ignores electron
clouds and scatters off the atom's electron shells and lattice,
which is how bones cast shadows and crystals read their own
structure. One wave, many doors: the door chosen depends on which
of matter's timescales the wave's frequency matches.

</div>
</details>

:::note[Quick check]

1. (E) Compute the frequency of green light ($\lambda = 550\,\text{nm}$),
   and the period in femtoseconds.
2. (E) Compute the electric and magnetic amplitudes of sunlight with
   $I = 1361\,\text{W/m}^2$.
3. (M) State the phase relation of $\mathbf{E}$ and $\mathbf{B}$ in a
   plane wave, and the two perpendicularity rules.
4. (M) Compute the intensity of a wave with $E_0 = 100\,\text{V/m}$, and
   compare with a phone's Wi-Fi exposure.
5. (M) Trap: "X-rays are more dangerous than radio because they are
   stronger waves." Decide the two errors in the sentence.
6. (M) Compute the wavelength range of visible light in frequency, and
   state why vision sits where the Sun's output peaks.
7. (H) A polarizer passes $50\%$ of unpolarized light. Compute the
   transmission through a second at $60^\circ$, using Malus's law.
8. (H) Synthesise with H4 and E3: state what the wave's speed owes to
   $\varepsilon_0$ and $\mu_0$, and what a radio wave and a green
   photon share that a sound wave and a water wave do not.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $f = c/\lambda = 3\times10^8/5.5\times10^{-7} \approx
5.5\times10^{14}\,\text{Hz}$; period $\approx 1.8\,\text{fs}$: a
full oscillation between the ticks of molecular vibrations. The tempting shortcut is reading light speed from the vacuum constants as coincidence; the error is that c = 1 over the root of mu-naught epsilon-naught is the derivation, and Maxwell's equations predict the very wave they sustain.
**2.** $E_0 = \sqrt{2I/(c\varepsilon_0)} = \sqrt{2722/(2.66\times
10^{-3})} \approx 1012\,\text{V/m}$; $B_0 = E_0/c \approx 3.4\,
\mu\text{T}$, comparable to Earth's field but oscillating half a
million million times per second. **3.** In phase: they peak
together; each perpendicular to the other and both perpendicular to
the travel direction: a fully transverse wave. **4.** $I = \tfrac{1}{2}c\varepsilon_0 E_0^2 = \tfrac{1}{2}(3\times
10^8)(8.85\times10^{-12})(10^4) \approx 13\,\text{W/m}^2$, against
Wi-Fi's typical milliwatt-scale exposures: a bulb, not a beam.
**5.** Error one: "stronger" is not a property of the band; X-rays
carry similar per-photon energies *per photon* far above radio's,
which is what makes them ionizing. Error two: danger comes from
*interaction with tissue*, and a radio wave deposits its energy as
warmth while an X-ray photon can strip an electron from DNA: the
band's mechanism, not its amplitude, is the hazard.
**6.** $400$-$700\,\text{nm}$ corresponds to
$4.3$-$7.5\times10^{14}\,\text{Hz}$; vision sits near the solar
spectrum's peak because eyes that tuned there saw most: evolutionary
economics on a physical optimum. **7.** First polarizer: $50\%$
(unpolarized). Second: $I = I_0\cos^2 60^\circ = I_0/4$ of the
polarized beam, so $12.5\%$ overall: quarter-scale, per Malus.
**8.** The speed is set by the vacuum's two constants alone, $c =
1/\sqrt{\varepsilon_0\mu_0}$, so all electromagnetic waves share it;
what radio and green light share and sound and water do not is
*being the same field structure at different frequencies*, with no
medium required and vacuum travel built into the equations.

</div>
</details>

:::

## Worked Example: The Sunlight Audit

**Problem.** Sunlight arrives at Earth's orbit with intensity
$1361\,\text{W/m}^2$. Compute the average electric amplitude, the
magnetic amplitude, the energy in one cubic metre of the beam, and
the force on a $100\,\text{m}^2$ solar sail that absorbs it all.

**Solution.** The electric amplitude:

$$
E_0 = \sqrt{\frac{2I}{c\varepsilon_0}} = \sqrt{\frac{2 \times 1361}
{(3.00\times10^8)(8.854\times10^{-12})}} \approx 1.0\times10^3\,
\text{V/m}
$$

with $B_0 = E_0/c \approx 3.4\,\mu\text{T}$. The energy in a cubic
metre is $u = I/c \approx 1361/(3\times10^8) \approx 4.5\,\mu\text{J}$,
thin as a beam but relentless. Radiation pressure on a perfect
absorber is $P = I/c \approx 4.5\,\mu\text{Pa}$, so the sail feels

$$
F = PA = 4.5\times10^{-6} \times 100 \approx 4.5\times10^{-4}\,
\text{N}
$$

half a millinewton, a paperclip's weight pushed by sunlight. On a
spacecraft where gravity is absent and weeks are long, that
millinewton accumulates: solar sails fly on Maxwell's energy
density, the same arithmetic as the camera flash's $9\,\text{J}$,
streaming at $c$. $\blacksquare$

## Common Pitfalls

- **Imagining light as a physical wiggle of a medium.** Nothing
  material oscillates; the fields themselves are the disturbance,
  and vacuum propagation is built into the equations.
- **Confusing frequency with danger or strength.** Per-photon energy
  scales with frequency (Stage K's $E = hf$), but wave intensity is
  a separate dial; a radio transmitter out-delivers a dim UV lamp in
  watts while being the safer spectrum neighbour.
- **Forgetting the transversality.** Polarization experiments,
  Malus's law, and antenna orientation all depend on it, and
  longitudinal intuition (sound) misleads at every turn.
- **Reading the spectrum bands as different substances.** They differ
  in wavelength and in how matter answers; the vacuum bookkeeping is
  identical, which is the unity Maxwell saw from two constants.

## Cross-References

- **[H4: Maxwell's Synthesis](/course/h4-maxwells-synthesis/)**: the
  prediction this chapter spreads across the spectrum.
- **[E3: Waves](/course/e3-waves/)**: the anatomy the light wave
  shares with every disturbance.
- **[Stage I: Optics](/hub/)**: reflection, refraction, lenses, and
  the ray limit.
- **[Stage K: Quantum Foundations](/hub/)**: the photon energy $hf$
  that frequency secretly encodes.
