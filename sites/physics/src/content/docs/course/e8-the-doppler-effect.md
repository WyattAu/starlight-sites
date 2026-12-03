---
title: "E8: The Doppler Effect"
description: "A moving source crams its wavefronts ahead and stretches them behind; a moving observer counts them faster or slower; the asymmetry between the two, Buys Ballot's trumpeters on a train, and the redshift that turned a sound effect into the universe's history."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-e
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
    {"name": "Stage E", "url": "https://physics.wyattau.com/course/"},
    {"name": "E8: The Doppler Effect", "url": "https://physics.wyattau.com/course/e8-the-doppler-effect/"}
  ]
}
</script>

**Recall prompts.** Before reading: why does an ambulance's siren drop
in pitch as it passes? Does a moving observer hear the same shift as a
moving source at the same speed? What does a galaxy's redshift mean?
Failure to answer is the signal to read closely.

**The Defect.** The Doppler effect is taught as two formulas with a
sign convention to memorise, $f' = f(v \pm v_o)/v$ and $f' =
fv/(v \mp v_s)$, and the signs are exactly the part students cannot
reconstruct. The physical asymmetry between the two cases is skipped: a
moving source physically changes the wavelength in the medium, cramming
crests ahead of it and stretching them behind, while a moving observer
changes only the rate at which crests are intercepted. Missing that,
the effect reads as a trick of relative velocity, which it is not: the
two formulas agree only to first order in the speeds, and for light,
where no medium exists, the whole rule changes and relativity takes
over. The second defect is passive: the effect is taught as sound's
curiosity, when the same arithmetic is the ruler that measured the
expanding universe.

**The One-Line Reveal.** Observed frequency is emitted frequency
corrected by whatever changes the crest-counting rate: a source
moving toward you shortens the wavelength it leaves behind in your
direction, an observer moving toward the source shortens the
wavelength they swim through, and for light no medium exists, so the
shift is time dilation plus the changing distance.

**History.** Christian Doppler presented the effect in 1842, in
*Über das farbige Licht der Doppelsterne*, arguing that a binary
star's colour should shift with its motion toward or away from us;
the proposal was received as speculation about whether stars could
even be "seen moving." The acoustic version was tested in 1845 by
Christophorus Buys Ballot, who put trumpeters on an open railway
carriage near Utrecht and had observers with trained ears report the
pitch as the train passed: the shift measured, the formulas checked,
the effect promoted from paper to platform. Hippolyte Fizeau extended
the law to light in 1848 (the reason French literature says
"Doppler-Fizeau"), and in the twentieth century the redshift became
cosmology's central datum: Vesto Slipher's 1912 galaxy shifts, Edwin
Hubble's 1929 velocity-distance relation, and the cosmic microwave
background's dipole, Earth's motion measured as a $0.1\%$ sky
asymmetry.

## 1. The Moving Source: Wavelength, Changed

A source emitting frequency $f$ and moving at $v_s$ toward an
observer emits one crest every $T = 1/f$, but it advances $v_s T$
between crests, so crests ahead are crowded into

$$
\lambda' = \frac{v - v_s}{f}
$$

and the observer, stationary in the medium, receives

$$
f' = \frac{v}{\lambda'} = f\,\frac{v}{v - v_s}
$$

toward the source, and $v/(v + v_s)$ away from it. Approaching raises
the pitch, receding lowers it, and the change is continuous through
the pass: the crossing is where the wavelength in your direction
flips from shortened to stretched, and the siren's drop is the
instant of that flip.

## 2. The Moving Observer: Crests, Counted Faster

A source at rest leaves wavelength $\lambda = v/f$ untouched. An
observer running toward it at $v_o$ sweeps crests at $v + v_o$ per
second:

$$
f' = \frac{v + v_o}{\lambda} = f\,\frac{v + v_o}{v}
$$

and $f(v - v_o)/v$ running away. To first order in the speeds the two
cases agree, which is why the ambulance works in both descriptions;
they differ at second order, $f' \approx f(1 + u/v + u^2/v^2 + \cdots)$
for the source versus $f' \approx f(1 + u/v)$ for the observer, and
the difference is measurable: sound's shift is asymmetric because the
medium defines a preferred frame, and the wind can restore symmetry
by carrying the crests.

## 3. Light: No Medium, Relativity's Rule

Light's Doppler shift cannot be described as motion through a medium,
because no rest frame for light exists. The relativistic result for a
source receding at speed $u$:

$$
1 + z = \sqrt{\frac{1 + u/c}{1 - u/c}}
$$

combining the changing distance with time dilation: a moving clock
runs slow, so the moving source emits at a slower rate as measured in
the observer's frame, deepening the recession shift. Galaxies'
redshifts are this shift measured in spectra, and Hubble's 1929
finding that redshift grows with distance is the expansion of space
stated as an observation. The cosmic microwave background's dipole
shift, hotter by a part in a thousand in the direction of Earth's
motion, is the same formula applied to the universe's oldest light.

**Ponder (attempt the asymmetry).** A $600\,\text{Hz}$ source moves at
$34.3\,\text{m/s}$ (a tenth of sound's speed) toward a listener, and
then the listener moves at $34.3\,\text{m/s}$ toward the source.
Attempt both shifts, compare, and explain why they differ and which
one the wind can undo.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Moving source: $f' = 600 \times 343/(343 - 34.3) \approx
666.7\,\text{Hz}$. Moving observer: $f' = 600(343 + 34.3)/343 \approx
660\,\text{Hz}$. The source's motion changed the wavelength physically:
crests are bunched in the medium, so any observer ahead reads the
bunched value; the observer's motion changed only their own crest
rate, leaving the medium's wavelength at $343/600$ metres. A wind
blowing from source to listener at $34.3\,\text{m/s}$ carries the
crests, cancelling the observer's motion exactly (both at rest in the
air) while barely touching the source's bunching: the asymmetry is
the medium's fingerprint, and it is why acoustics has a preferred
frame and light does not.

</div>
</details>

**Ponder (attempt the redshift's meaning).** A galaxy's spectral lines
arrive at $z = 0.1$, ten per cent long. Attempt to interpret this
twice: once as the galaxy speeding away through space, once as space
itself stretching the wavelength in transit, and decide what
distinguishes the readings.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Through-space motion gives the same first-order shift as stretching
space, so the local measurement alone cannot separate them; the
distinguishing test is the distance-redshift relation and the
microwave background: in an expanding universe every photon stretches
by the factor by which the universe grew while it travelled, and the
redshift-distance relation that Hubble measured matches that
interpretation across billions of years. The cosmological redshift is
closer to "the light stretched in transit" than "the galaxy ran
away," though at nearby distances the two descriptions are the same
arithmetic in different costumes.

</div>
</details>

:::note[Quick check]

1. (E) A $1200\,\text{Hz}$ siren moves at $30\,\text{m/s}$. Compute the
   frequency heard approaching and receding, and the pitch jump at
   the pass.
2. (E) Derive the moving-source formula from wavefront spacing, and state
   why the source's speed cannot exceed the wave speed without the
   formula failing.
3. (M) An observer at $20\,\text{m/s}$ approaches a stationary
   $500\,\text{Hz}$ horn. Compute the heard frequency, and compare
   with the same relative motion but source-driven.
4. (M) Compute the relativistic redshift for $u = 0.1c$, and compare with
   the sound-like first-order guess.
5. (M) Trap: "the siren's frequency changes when the ambulance passes."
   Decide what changes and what does not, at the source.
6. (M) Radar at $10.5\,\text{GHz}$ reflects from a car approaching at
   $30\,\text{m/s}$. Compute the beat between transmitted and
   received waves, and decide why the gun needs gigahertz carriers.
7. (H) A galaxy's $z = 1$: its lines arrive at double their emitted
   wavelength. Compute the recession speed under the simple
   interpretation, and state what the relativistic formula gives.
8. (H) Synthesise with E4: a stationary siren and its receding echo beat
   against each other. Compute the beat rate for a wall receding at
   $5\,\text{m/s}$ from a $400\,\text{Hz}$ source, and identify the
   setup as an interference measurement of speed.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Approaching: $1200 \times 343/313 \approx 1315\,\text{Hz}$;
receding: $1200 \times 343/373 \approx 1103\,\text{Hz}$; the jump is
about $212\,\text{Hz}$, a major third's worth, heard as the siren's
characteristic drop. **2.** Crests ahead bunch into
$\lambda' = (v - v_s)/f$, so $f' = fv/(v - v_s)$; as $v_s \to v$ the
denominator vanishes because the source keeps pace with its own
wavefronts: no finite frequency, the sonic shock. **3.** Observer:
$500(343+20)/343 \approx 529\,\text{Hz}$; source at $20\,\text{m/s}$:
$500 \times 343/323 \approx 531\,\text{Hz}$. Same to first order,
differing by the second-order term. **4.** $1 + z =
\sqrt{1.1/0.9} = \sqrt{1.222} \approx 1.1056$, so $z \approx
10.6\%$; the naive $u/c = 10\%$ is close, with the extra half per
cent from time dilation, which is why precision cosmology needs the
relativistic formula at even modest speeds. **5.** The source emits
$1200\,\text{Hz}$ throughout; what changes is the wavelength in the
listener's direction, flipping from bunched to stretched at the
pass. "The siren changes" is a bookkeeping error at the source and a
real effect in the medium. **6.** Doppler beat $\Delta f \approx
2fv/c = 2 \times 10.5\times10^9 \times 30/(3\times10^8) \approx
2100\,\text{Hz}$, an audible tone whose count gives the speed
directly; the carrier must be fast so that $2fv/c$ lands in a range
electronics can count and out of the clutter's low frequencies.
**7.** $z = 1$ under the naive reading gives $u = c$, which the
relativistic formula forbids; the correct formula inverts to
$u/c = (z^2 + 2z)/(z^2 + 2z + 2) = 3/6 = 0.5$: half light speed,
recycling length, not the emitter's velocity alone. **8.** The echo
of a wall receding at $u$ is Doppler-shifted twice:
$f_\text{echo} = f(v - u)/(v + u)$; at $u = 5$: $400 \times
338/348 \approx 388.5\,\text{Hz}$, so source and echo beat at about
$11.5\,\text{Hz}$. Radar, ultrasound, and laser velocimetry are all
this setup, interference turning a velocity into a countable beat.

</div>
</details>

:::

## Worked Example: The Passing Train

**Problem.** A train's horn sounds $370\,\text{Hz}$ (the standard
European locomotive tone) while the train approaches at
$100\,\text{km/h}$ and passes a stationary listener. Compute the
approach and recede frequencies, and the moment the listener hears
"true pitch."

**Solution.** $100\,\text{km/h} = 27.8\,\text{m/s}$. Approaching:

$$
f' = 370 \times \frac{343}{343 - 27.8} = 370 \times 1.088
\approx 403\,\text{Hz}
$$

Receding:

$$
f' = 370 \times \frac{343}{343 + 27.8} = 370 \times 0.925
\approx 342\,\text{Hz}
$$

a swing of $61\,\text{Hz}$, over a fifth of the tone's value, heard as
the horn's slide. The emitted $370\,\text{Hz}$ is heard at the
instant of closest approach, when the source's velocity is
perpendicular to the listener's line of sight: the radial component,
which is all the Doppler shift ever sees, is zero there. Police
radar, medical ultrasound, and every radial-velocity measurement in
astronomy inherit the same geometry: the shift measures the motion
*along the line of sight*, and nothing else. $\blacksquare$

## Common Pitfalls

- **Sign errors from memorised formulas.** Reconstruct from the
  physics: a source moving toward you bunches crests (shorter
  wavelength, higher pitch); a source receding stretches them; an
  observer approaching counts faster.
- **Attributing the shift to the source.** The source emits a fixed
  frequency; the shift lives in the wavelength between crests and in
  the observer's counting rate.
- **Assuming source and observer shifts are identical.** They agree
  only to first order; the difference is the medium's preferred
  frame, and for light the whole structure changes to relativity's
  formula.
- **Reading redshift as "the star is red."** Redshift is the
  stretching of spectral lines, measured against known lines, and it
  says nothing about the star's surface temperature, which shows up
  in the continuum's shape.

## Cross-References

- **[E3: Waves](/course/e3-waves/)**: the crests whose spacing the
  effect changes.
- **[E4: Superposition and Music](/course/e4-superposition-and-music/)**:
  the beats that turn a shift into a countable tone.
- **[Stage G: Light](/hub/)**: the spectra whose lines the cosmic
  redshift stretches.
- **[Stage J: Special Relativity](/hub/)**: the time dilation that
  deepens light's shift beyond sound's.
