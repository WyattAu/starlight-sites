---
title: "I3: Diffraction and Resolution Limits"
description: "Grimaldi's 1665 edge-bending, Fraunhofer's 1821 gratings, Rayleigh's 1.22 lambda over D criterion that caps every telescope and eye, Abbe's lambda over 2 barrier that ruled microscopy for 140 years until the 2014 Nobel broke it."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-i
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
    {"name": "Stage I", "url": "https://physics.wyattau.com/course/"},
    {"name": "I3: Diffraction", "url": "https://physics.wyattau.com/course/i3-diffraction-and-resolution/"}
  ]
}
</script>

**Recall prompts.** Before reading: why do stars twinkle into discs in
telescopes? What limits how well two close objects can be told
apart? Can a perfect lens see anything smaller than half a
wavelength? Failure to answer is the signal to read closely.

**The Defect.** Diffraction is taught as "light bends around
obstacles," a phrase true and useless. The physics: an aperture
*never* produces a sharp copy of itself; the outgoing beam spreads
with an angular width $\lambda/D$, and every image is the aperture's
diffraction pattern smeared over the object. Resolution is therefore
not an optical craft skill but a wave property: two points closer
than roughly $\lambda/2$ in angle are one point, whatever the glass.
The second defect is the false wall: Abbe's diffraction limit ruled
microscopy from 1873 until 2000s chemistry (single-molecule
localization and stimulated depletion) broke it, earning the 2014
Nobel, a reminder that "impossible" often means "impossible with
this one trick."

**The One-Line Reveal.** A wave through an aperture spreads by
$\theta \approx \lambda/D$, so resolving power is aperture size
divided by wavelength; the single slit's minima sit at $a\sin\theta =
m\lambda$, and the Rayleigh criterion declares two points resolved
when one peak falls on the other's first zero.

**History.** Francesco Maria Grimaldi coined *diffraction* in his
1665 book, having watched light spread into a shadow's edge; Newton
fought the observation into his corpuscular framework with "inflections," and it survived as the wave theory's quiet clue. Young's
1803 single-slit analysis gave the minima; Joseph von Fraunhofer's
1821 gratings turned diffraction into spectroscopy's ruler (his
letter lines, Stage L's subject, were measured through them). Lord
Rayleigh's 1879 criterion, two peaks resolved when the first
dark ring of one lands on the other's peak, gave telescopes their
law; Ernst Abbe's 1873 limit, resolution capped near $\lambda/2$,
ruled microscopy for 140 years until Stefan Hell's stimulated
emission depletion, Eric Betzig's and William Moerner's single-
molecule localization shared the 2014 Nobel for beating it by an
order of magnitude.

## 1. The Single Slit and the Circular Aperture

Light through a slit of width $a$ spreads, with destructive
interference where

$$
a\sin\theta = m\lambda, \qquad m = \pm 1, \pm 2, \ldots
$$

so the central bright band is twice as wide as the side bands, and
*narrowing the slit widens the pattern*: the reciprocity between
confinement and spread, E5's Fourier coin at work. A circular
aperture of diameter $D$ gives a disc with angular radius

$$
\theta = 1.22\frac{\lambda}{D}
$$

the "1.22" from the Bessel function's first zero, and this number is
the resolution law of every telescope, microscope, eye, and radio
array: two point sources are resolved when their separation exceeds
about this angle.

## 2. The Limits That Ruled, and the One That Fell

Your eye's pupil ($D \approx 3\,\text{mm}$) resolves about $50$
arcseconds, roughly $0.07\,\text{mm}$ at reading distance: closer
than that and text blurs, which is the diffraction limit speaking.
The Hubble Space Telescope ($D = 2.4\,\text{m}$) resolves $0.06$
arcseconds, enough to read a newspaper at a kilometre. Radio
interferometry spans continents (the Event Horizon Telescope's
effective $D$ is Earth-sized), pushing resolution to microarcseconds
and photographing a black hole's shadow. Abbe's $\lambda/2$ barred
visible-light microscopes from resolving viruses; the 2014
super-resolution methods bypassed it by *switching* molecules on and
off so they never diffract simultaneously, localizing each to
nanometres: the limit was a statement about simultaneous waves, not
about nature.

**Ponder (attempt the narrowness paradox).** Attempt to predict what
happens to a laser spot's width when you narrow the aperture that
makes it, then check against $a\sin\theta = \lambda$: which way does
the spot move, and what does the answer say about focusing?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Narrowing the aperture *widens* the far-field spot: with $a$
smaller, the first minimum $\sin\theta = \lambda/a$ moves outward.
The reciprocity is Fourier's: confinement in position demands spread
in momentum, E5's eigenfunctions wearing optics. Focusing tighter
therefore needs wider apertures, which is why microscope objectives
are fat, why telescope mirrors want diameter not polish alone, and
why a pinhole camera is sharp-edged but soft-imaged: every
attempt to localize light finely costs spread somewhere.

</div>
</details>

**Ponder (attempt the bypass).** Abbe's limit says two molecules
closer than $\lambda/2$ cannot be resolved *if they glow
simultaneously*. Attempt to design a way around it without new
physics, and check your design against the 2014 Nobel's two
families.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Make them glow one at a time: if only a few molecules fluoresce in
any instant, their diffraction spots never overlap, and each spot's
*centre* can be localized to a few nanometres by fitting (far
better than its width). Repeating across the sample builds a map
molecule by molecule: PALM and STORM, Betzig's family. The other
route switches molecules off optically: a donut-shaped depletion
beam silences the periphery of each spot, leaving an effective
emitter squeezed below the diffraction width: STED, Hell's family.
Both use standard waves; both cheat simultaneity, which is what
Abbe's limit actually assumed.

</div>
</details>

:::note[Quick check]

1. (E) Compute the angular resolution of a $100\,\text{mm}$ binocular at
   $550\,\text{nm}$, in arcseconds.
2. (E) A single slit of width $0.05\,\text{mm}$ is lit by
   $600\,\text{nm}$. Compute the first minimum's angle and the
   central band's full width on a $2\,\text{m}$ screen.
3. (M) State Rayleigh's criterion in words, and why the factor is 1.22
   for circles and absent for slits.
4. (M) Compute the diffraction-limited resolution of a $2.4\,\text{m}$
   telescope at $550\,\text{nm}$, and the smallest crater it could
   resolve on the Moon ($3.8\times10^8\,\text{m}$ away).
5. (M) Trap: "a bigger magnification resolves more detail." Decide what
   magnification cannot buy, and what actually raises resolution.
6. (M) Compute the human eye's diffraction limit ($D = 3\,\text{mm}$)
   and compare with the $0.1\,\text{mm}$ cones' spacing at the
   fovea: which limit are you living under?
7. (H) A grating has $600$ lines per millimetre. Compute the first-order
   angle for $550\,\text{nm}$, and state what makes gratings better
   dispersers than prisms.
8. (H) Synthesise with E5 and I2: state the Fourier reciprocity between
   aperture and spread, and what interference and diffraction share
   (phase bookkeeping) that reflection lacks.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\theta = 1.22 \times 5.5\times10^{-7}/0.1 = 6.7\times10^{-6}$
rad $\approx 1.4$ arcsec: sharper than the eye's $46$ arcsec, which
is why binoculars show detail your naked eye cannot, before
magnification even enters. The tempting shortcut is reading resolution as a lens-quality issue; the error is that diffraction sets the aperture's floor, and no polishing beats the wavelength limit. **2.** $\sin\theta = \lambda/a =
6\times10^{-7}/5\times10^{-5} = 0.012$, $\theta \approx 0.69^\circ$;
full width $2\theta L \approx 4.8\,\text{cm}$: a half-millimetre
slit fanning to five centimetres. **3.** Two point sources are
resolved when one's peak sits at the other's first zero; the 1.22
comes from the circular aperture's Bessel-function zero, and slits
have their first zero at plain $\lambda/a$, hence no factor.
**4.** $\theta = 1.22 \times 5.5\times10^{-7}/2.4 \approx 2.8\times
10^{-7}$ rad; at lunar distance that is $2.8\times10^{-7} \times
3.8\times10^8 \approx 106\,\text{m}$: Hubble reads Moon craters but
not Apollo footprints (which need centimetres, and radar or orbiters
instead). **5.** Magnification enlarges the diffraction blur; it
buys comfort, not information. Resolution rises with aperture
diameter, shorter wavelength, or (post-2014) tricks that defeat
simultaneity: bigger glass, bluer light, or smarter chemistry.
**6.** Eye limit $\theta = 1.22 \times 5.5\times10^{-7}/3\times
10^{-3} \approx 2.2\times10^{-4}$ rad $\approx 0.06\,\text{mm}$ at
$25\,\text{cm}$; foveal cones sample every $0.0025\,\text{mm}$: the
diffraction limit is twenty times coarser than the retina's wiring,
so you live under the wave's law, and evolution built retina finer
than optics need. **7.** $d\sin\theta = m\lambda$ with $d =
1/600\,\text{mm} = 1.67\,\mu\text{m}$: $\sin\theta = 0.55/1.67 =
0.33$, $\theta \approx 19.3^\circ$; gratings disperse by *interference*
between thousands of slits, giving resolving power proportional to
the line count, orders of magnitude beyond a prism's material
dispersion. **8.** Confinement and spread trade as Fourier pairs:
narrow apertures fan wide, wide apertures focus tight. Diffraction
and interference are the same phase bookkeeping (paths adding with
their phases), and reflection, which reverses without splitting,
has no such ledger.

</div>
</details>

:::

## Worked Example: The Eye Against the Instrument

**Problem.** Compare the diffraction-limited resolution of the naked
eye ($D = 3\,\text{mm}$), a $100\,\text{mm}$ amateur telescope, and
the Keck $10\,\text{m}$ telescope at $550\,\text{nm}$, in arcseconds,
then compute what each can resolve on the Moon.

**Solution.** Angular limits:

$$
\theta_\text{eye} = 1.22\frac{5.5\times10^{-7}}{3\times10^{-3}}
\approx 2.2\times10^{-4}\,\text{rad} \approx 46''
$$

$$
\theta_{100\,\text{mm}} \approx 1.4'', \qquad \theta_\text{Keck}
\approx 0.014''
$$

On the Moon ($3.8\times10^8\,\text{m}$), the linear resolutions
follow: the eye, $\sim 8\,\text{km}$ ( maria, not craters ); the
$100\,\text{mm}$ scope, $\sim 260\,\text{m}$ ( large craters );
Keck, $\sim 5\,\text{m}$ ( lander hardware, seen in pulses between
atmospheric shimmer unless adaptive optics closes the loop). The
ratio is exactly the aperture ratio, because resolution is aperture
divided by wavelength: the sky's detail is a negotiation between
your glass's diameter and the wave's length, and every telescope
ever built is that fraction made of money. $\blacksquare$

## Common Pitfalls

- **Blaming optics for diffraction.** A perfect mirror still blurs:
  the spread is the wave's, and the aperture's diameter is the only
  handle short of shorter wavelengths.
- **Thinking magnification resolves.** It enlarges whatever blur
  exists; resolution is set by $\lambda/D$ before the eyepiece
  enters.
- **Forgetting the slit-aperture distinction.** Slits give factor-
  1 minima and doubled central bands; circles give 1.22 discs. The
  shapes differ; the law's logic is one.
- **Treating Abbe's limit as nature's.** It is a statement about
  simultaneously glowing emitters; switching, structuring, or
  counting individually defeats it, as the 2014 chemistry did.

## Cross-References

- **[I2: Interference](/course/i2-interference-youngs-experiment/)**:
  the phase bookkeeping diffraction runs on.
- **[E5: The Wave Equation](/course/e5-the-wave-equation/)**: the
  Fourier reciprocity behind aperture-spread.
- **[I5: Lenses and Mirrors](/course/i5-lenses-and-mirrors/)**: the
  image machinery the limit caps.
- **[Stage N: Condensed Matter](/hub/)**: X-ray diffraction reading
  crystal lattices at the same arithmetic.
