---
title: "I2: Interference: Young's Experiment"
description: "The 1801 double slit that relaunched the wave theory against Newton's shadow, Brougham's ridicule, Poisson's spot argued as absurd and measured as real, fringe arithmetic, and the quarter-wave coating on every lens you own."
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
    {"name": "I2: Interference", "url": "https://physics.wyattau.com/course/i2-interference-youngs-experiment/"}
  ]
}
</script>

**Recall prompts.** Before reading: what pattern does light make
through two narrow slits? What decides the spacing of the fringes?
Can a single photon interfere? Failure to answer is the signal to
read closely.

**The Defect.** Interference is taught with the double-slit formula
$d\sin\theta = m\lambda$, and the concept that makes the formula
meaningful is skipped: interference is *path-phase* bookkeeping,
amplitudes adding before intensities do, so two beams can cancel
where each alone would shine. The second defect is historical:
Young's 1801 result was ridiculed by the Newtonian establishment and
only won after Fresnel's mathematics, a fifteen-year delay driven by
authority, and Poisson's "absurd" bright spot behind a circular
obstacle remains physics' best story about reductios that backfire.

**The One-Line Reveal.** Where two coherent paths of light meet, the
*amplitudes* add with their phase difference, and the intensity is
the squared sum: paths differing by a whole wavelength brighten,
half a wavelength cancel, and $d\sin\theta = m\lambda$ marks where
each happens.

**History.** Thomas Young, physician and polymath, presented the
wave theory and the double-slit experiment in his 1801-1804
Bakerian Lectures at the Royal Society, deriving the wavelength of
red light (about $0.7\,\mu\text{m}$) from fringe spacing, the first
measurement. The reception: Henry Brougham's Edinburgh Review
articles called Young's papers "destitute of every species of
merit," and the Newtonian corpuscular consensus buried the work for
a decade. Augustin-Jean Fresnel's 1818 prize memoir to the French
Academy supplied the mathematics; judge Siméon Denis Poisson
deduced a consequence he considered absurd, a bright spot at the
centre of the shadow of a circular disc, where corpuscular theory
allowed nothing; Dominique-François-Jean Arago performed the
experiment and the spot was there, brilliant and dead centre. The
"Poisson spot" is named for its attempted executioner, and the
wave theory never looked back. Newton's own rings (1717) had
whispered the same interference all along.

## 1. Path Difference, Phase, and Fringes

Two slits illuminated by the same wave act as two coherent sources.
At a point on a distant screen, the paths differ by $\Delta L = d
\sin\theta$ (slit separation $d$, angle $\theta$ from the centre).
Constructive interference requires the path difference to be a whole
number of wavelengths:

$$
d\sin\theta = m\lambda, \qquad m = 0, \pm 1, \pm 2, \ldots
$$

destructive interference requires half-integers. On a screen at
distance $L$, the bright fringes sit spaced

$$
\Delta y = \frac{\lambda L}{d}
$$

with red spread wider than blue, white light producing a white
centre fringe edged with colour. Every interference technology, from
Newton's rings to holography to LIGO's kilometres-long arms, is this
arithmetic: measure a fringe shift, measure a path difference a
thousandth of a wavelength wide.

## 2. Thin Films, Coatings, and the Quarter Wave

A soap bubble's colours come from interference between light
reflected off its top and bottom surfaces, with the path difference
$2nt$ (film thickness $t$, index $n$) plus any phase flip at
reflection. Lens designers exploit the arithmetic: coat a lens with
a quarter-wave layer whose reflections from front and back surfaces
arrive half a wavelength apart and cancel, cutting reflection from
four per cent to under one:

$$
t = \frac{\lambda}{4n_\text{coat}}
$$

for green light and magnesium fluoride ($n = 1.38$), the coating is
about $100\,\text{nm}$ thick: a tenth of a wavelength of
unglassable fizz, and every multi-element camera lens wears it.

**Ponder (attempt the single photon).** Young's experiment works
with a beam. Attempt to predict what a beam attenuated to *one
photon at a time* does: where does each photon land, and what does
the accumulated pattern show? Then attempt to say what "interferes
with what" in that experiment.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Each photon lands as a single dot, apparently at random; accumulate
thousands of dots and the interference fringes emerge, bright bands
where the wave amplitude said likely and dark bands where it said
forbidden. No photon interferes with another: the fringes build even
when photons arrive minutes apart, so *each photon interferes with
itself*, its two-path amplitudes adding before its single dot is
chosen probabilistically. The experiment is Stage K's door: the
amplitude is a wave, the arrival is a particle, and Young's fringes
are the interference of possibility, measured.

</div>
</details>

**Ponder (attempt the spot).** Poisson argued that Fresnel's theory
demands a bright spot at the centre of a disc's shadow, and called
it absurd. Attempt the reductio's logic, then the experimental
outcome, and decide what the episode says about calling consequences
absurd.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The argument: waves diffract around every edge, and paths grazing
the disc's rim to the shadow's centre are all exactly equal length,
so they arrive in phase and interfere constructively: a bright spot
exactly behind the centre. Poisson intended the absurdity to sink
the wave theory; Arago's experiment found the spot, real and bright,
and the absurd consequence was the theory's confirmation. The
episode's lesson is A3's: a consequence's strangeness is not
evidence against it, and the judge who derives the opponent's
prediction and tests it does more for science than either side's
rhetoric.

</div>
</details>

:::note[Quick check]

1. (E) Two slits $0.20\,\text{mm}$ apart, screen at $1.5\,\text{m}$,
   green $550\,\text{nm}$: compute the fringe spacing, and the
   third-order bright angle.
2. (E) The same apparatus with white light: describe the centre fringe
   and the first few orders.
3. (M) State the condition for destructive interference in path
   difference, and what happens to the *energy* at the dark fringes.
4. (M) Compute the thickness of a quarter-wave $\text{MgF}_2$ coating
   ($n = 1.38$) designed for $550\,\text{nm}$.
5. (M) Trap: "the dark fringes show light being absorbed or blocked."
   Decide what actually happens to the photons that would have
   landed there.
6. (M) Newton's rings form between a lens and a flat plate. Compute the
   air-gap thickness at the third dark ring for $550\,\text{nm}$.
7. (H) Two speakers driven in phase emit $686\,\text{Hz}$; state the
   spacing of loud bands two metres away, and the phase of the
   quiet bands.
8. (H) Synthesise with E4 and C1: state what superposition adds (amplitudes
   or intensities), and why the dark fringe's missing energy
   appears in the bright ones, the optical twin of C1's redistribution.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Delta y = \lambda L/d = 5.5\times10^{-7} \times 1.5/2\times
10^{-4} \approx 4.1\,\text{mm}$; third order at $\sin\theta =
3\lambda/d = 8.25\times10^{-3}$, $\theta \approx 0.47^\circ$: the
fringes crowd the centre, which is why $d$ must be tiny for visible
spacing. The tempting shortcut is expecting fringes from any two slits; the mistake is that coherence is the requirement, and two independent sources give steady brightness, not fringes. **2.** The centre is white (all wavelengths constructive at
$m = 0$); each order's edges are blue near centre and red outward,
with orders overlapping into smeared colour after a few: white light
interference is a few clean fringes then mush. **3.** Path
difference of $(m + \tfrac{1}{2})\lambda$; the energy is not
absorbed but redirected to the bright fringes, where the cancelled
amplitudes of one place reappear as reinforced ones of another:
superposition moves energy, never destroys it. **4.** $t = \lambda
/(4n) = 550/(4\times1.38) \approx 100\,\text{nm}$: the coating that
makes lenses dark-eyed. **5.** Nothing is blocked: the two path
amplitudes cancel there, and the photons that "would have" landed
arrive elsewhere, in the bright bands. The dark fringe is where the
probability is zero, which is C1's redistribution wearing quantum
amplitudes. **6.** Dark rings satisfy $2t = m\lambda$, so
$t = m\lambda/2 = 3 \times 275\,\text{nm} = 825\,\text{nm}$ at the
third: a lens curvature measured in air-gap nanometres, Newton's
optical gauge. **7.** $\lambda = 343/686 = 0.5\,\text{m}$, loud
bands every $0.25\,\text{m}$; quiet bands are where the arriving
waves are half a cycle apart, each cancellation mirrored by a
reinforcement elsewhere. **8.** Amplitudes add (with sign), then
squares: the sum can be less than either part. Dark fringes have no
absorbed energy; their share sits in the bright fringes, exactly as
C1's collision redistributed momentum without a loss ledger: the
conservation laws run underneath the interference everywhere.

</div>
</details>

:::

## Worked Example: The Camera's Anti-Glare Coat

**Problem.** A lens surface reflects $4\%$ per surface in air.
Design a single-layer anti-reflection coating for $550\,\text{nm}$:
choose a coating material by index, compute its thickness, and
estimate the residual reflection at the design wavelength and why
the coating looks magenta by eye.

**Solution.** The coating's two reflections (air-to-coat and
coat-to-glass) must arrive half a wavelength apart in phase to
cancel. With coat index $n_c$ between air and glass, the thickness
for green:

$$
t = \frac{\lambda}{4n_c} = \frac{550\,\text{nm}}{4 \times 1.38}
\approx 100\,\text{nm}
$$

At exactly $550\,\text{nm}$ the two reflected amplitudes cancel and
reflection drops below $1\%$; at red and blue ends the cancellation
is incomplete, and the residual reflection peaks at those ends,
which the eye mixes as magenta: the characteristic tint of every
coated lens. Multilayer stacks (alternating high and low indices)
flatten the curve across the visible, but each layer is this same
quarter-wave arithmetic at its design wavelength: interference
engineering, one nanometre at a time. $\blacksquare$

## Common Pitfalls

- **Adding intensities instead of amplitudes.** Interference is
  amplitude bookkeeping: two $1\,\text{W}$ beams can make $4\,\text{W}$
  or zero, depending on phase, and only the total over all fringes
  is conserved.
- **Forgetting coherence.** Two independent lamps do not fringe:
  without a fixed phase relation, the pattern averages away.
  Interference demands *one* source split in two.
- **Applying $d\sin\theta = m\lambda$ without the small-angle check.**
  At large angles the screen spacing formula $\Delta y = \lambda L/d$
  distorts, and orders crowd the edges.
- **Calling the dark fringe "blocked."** Nothing blocks: the
  cancellation is real and the energy is elsewhere, which is why
  inserting a middle polarizer revives light between crossed ones.

## Cross-References

- **[E4: Superposition and Music](/course/e4-superposition-and-music/)**:
  the addition rule in sound's costume.
- **[I1: Reflection and Refraction](/course/i1-reflection-refraction/)**:
  the boundary behaviour the coatings exploit.
- **[I3: Diffraction](/course/i3-diffraction-and-resolution/)**: the
  single-slit twin, and why telescopes have resolution limits.
- **[Stage K: Quantum Foundations](/hub/)**: the single-photon
  interference that made the amplitude a probability.
