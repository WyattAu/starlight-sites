---
title: "E3: Waves: the Travelling Disturbance"
description: "A wave moves the pattern, not the medium: speed as elasticity over inertia, Newton's 16 percent sound-speed error and Laplace's adiabatic fix, why deep-water waves are dispersive, and what a surfer actually rides."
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
    {"name": "E3: Waves", "url": "https://physics.wyattau.com/course/e3-waves/"}
  ]
}
</script>

**Recall prompts.** Before reading: what actually travels in a wave, the
medium or something else? What two properties of a medium set the wave
speed? Does a wave carry matter? Energy? Failure to answer is the signal
to read closely.

**The Defect.** Waves are introduced through the rope picture and the
formula $y(x,t) = A\sin(kx - \omega t)$, and three defects hide under
both. Students read the formula as the medium moving, when the rope's
pieces oscillate about fixed positions and only the *pattern* travels.
Wave speed is presented as a lookup, when it follows from one ratio,
restoring force over inertia, that the student could compute for any
medium. And the difference between wave speed and particle speed, the
error that produces "the wave carries the water with it," is never
stated, so surfers ride a mystery.

**The One-Line Reveal.** A wave is a pattern that propagates through a
medium at speed $v = \sqrt{\text{elasticity}/\text{inertia}}$, carrying
energy and momentum but no matter, and every piece of the medium merely
oscillates about its own home.

**History.** Newton computed sound's speed in the *Principia* from the
compressibility of air and got about $280\,\text{m/s}$ against a
measured $331$: sixteen per cent slow, and the discrepancy stood for
130 years. Pierre-Simon Laplace resolved it in 1816: sound's
compressions happen thousands of times per second, too fast for heat to
flow, so the compression is adiabatic and the air is *stiffer* by the
ratio of specific heats $\gamma = 1.4$, which is exactly the missing
sixteen per cent. The wave nature of light was Newton's corpuscles
against Huygens' *Traité de la Lumière* (1690), a controversy that ran
until Thomas Young's 1801 interference demonstration and Augustin-Jean
Fresnel's wave mathematics settled it, a story that belongs to the
light stage. Meanwhile the speed of a string wave, measured by
Mersenne in the 1630s and explained by the same elasticity-over-inertia
ratio, was already the standard for tuning instruments: Vincenzo
Galilei, Galileo's father, had argued about string tension and pitch
decades before Newton was born.

## 1. Two Speeds, Two Roles

A pulse on a rope travels at $v$; a marked point on the rope moves up
and down with speed $\partial y/\partial t$ at its own fixed $x$.
The wave speed is set by the medium and is the same for every pulse;
the particle speed varies through the cycle and is largest where the
displacement passes zero. Confusing them produces the classic claim
that a wave "sweeps material along": place a cork on water and watch
it bob in place while the ripple passes. The wave transports *energy*
(proportional to amplitude squared) and *momentum*, and it returns the
medium to rest behind it.

## 2. Speed from the Medium: Elasticity over Inertia

**String.** A string element of length $dx$ and mass $\mu\,dx$ is
pulled back by the tension's curvature effect; Newton's second law on
the element gives

$$
v = \sqrt{\frac{T}{\mu}}
$$

tension is the elasticity, mass per length the inertia. Tighter is
faster, heavier is slower.

**Sound.** A pressure disturbance in air propagates at

$$
v = \sqrt{\frac{\gamma p}{\rho}}
$$

where $\gamma p$ is the adiabatic bulk stiffness and $\rho$ the
inertia. At $20^\circ\text{C}$ this is $343\,\text{m/s}$; Newton's
isothermal version, missing the $\gamma$, gave $299\,\text{m/s}$
under the same conditions: the famous sixteen per cent.

**Deep water.** Gravity is the restoring force and the speed depends
on wavelength,

$$
v = \sqrt{\frac{g\lambda}{2\pi}}
$$

Long waves travel faster than short ones, so water is *dispersive*: a
storm's swell arrives sorted, long-period swells first, which is why
surfers speak of a "groundswell" as a clean, sorted train and a
"wind chop" as a mess of mixed speeds.

## 3. Anatomy and Carrying

With wavelength $\lambda$ and period $T$, every wave satisfies
$v = f\lambda$, and the intensity carried is proportional to $A^2$,
so quadrupling the loudness of a sound needs doubling its pressure
amplitude, and decibels compress the enormous range into a log scale.
The wave's momentum, small but real, is what pushes a solar sail and
what a microphone's diaphragm actually feels.

**Ponder (attempt Laplace's fix).** Newton assumed air compresses and
rarefies at constant temperature. Attempt to see why that assumption
fails for sound specifically: how fast is the compression, how far
does heat travel in that time, and what does the air do instead?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A $1\,\text{kHz}$ sound compresses each parcel in a quarter
millisecond. Heat diffuses a distance of order
$\sqrt{\alpha t}$ with thermal diffusivity $\alpha \approx
2\times10^{-5}\,\text{m}^2/\text{s}$, giving about $2\,\mu\text{m}$
in that time, far less than the millimetre scale of a sound
wavelength: the heat has nowhere to go on time. The parcel therefore
compresses without exchanging heat, it warms as it compresses and
cools as it expands, and the warming raises the pressure more than
isothermal compression would: the gas is stiffer by the factor
$\gamma = C_p/C_v \approx 1.4$, which multiplies Newton's speed by
$\sqrt{1.4} \approx 1.18$, exactly the missing sixteen per cent.

</div>
</details>

**Ponder (attempt the surfer).** A surfer glides at the wave's speed
for hundreds of metres. Attempt to reconcile this with "waves carry no
matter": what is the water doing under the wave, what does the surfer
actually ride, and why does a wave break at the beach?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Under a deep-water wave each parcel moves in a nearly closed circular
orbit, forward at the crest and backward at the trough: the water
*oscillates* while the pattern runs. A surfer is lifted and pushed
forward by the orbital motion at the crest, then released, trading
height for speed; the forward push is real but brief, and the
surfer's sustained ride comes from staying on the wave's steep face,
falling along it under gravity as the wave pattern moves under the
board. The wave breaks when the depth becomes comparable to the
wavelength: the bottom's drag slows the base of the wave while the
crest continues at full speed, the wave steepens, and the crest
topples. Riding a wave is riding a moving pattern of orbital motion,
which is why the ride ends where the pattern dies.

</div>
</details>

:::note[Quick check]

1. (E) Compute the wave speed on a string with $T = 100\,\text{N}$ and
   $\mu = 4\,\text{g/m}$, and the frequency of a $0.70\,\text{m}$
   length's fundamental.
2. (E) A wave has $f = 500\,\text{Hz}$ in air. Compute its wavelength,
   and compare with a $5\,\text{MHz}$ medical ultrasound wavelength.
3. (M) Derive $v = f\lambda$ from the wave's definition, and state why it
   is not a derivation of the speed itself.
4. (M) A storm generates $15\,\text{s}$ swells. Compute the deep-water
   wavelength and speed, and the arrival time for a coast
   $2000\,\text{km}$ away.
5. (M) Trap: "sound travels faster in humid air because water molecules
   are lighter." Decide what is right, what is incomplete, and what
   the humidity really changes.
6. (M) A shout across a canyon returns in $1.2\,\text{s}$. Compute the
   wall's distance, and decide why temperature matters more than
   wind for the answer's accuracy.
7. (H) Decide why a cracked bell's pitch goes dull and muddy, in terms of
   the modes this chapter's speed relation supports.
8. (H) Synthesise with E1 and E2: a wave is a chain of coupled
   oscillators. Decide which properties of each oscillator set $v$,
   and what a chain of low-Q oscillators does to a pulse travelling
   through it.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $v = \sqrt{100/0.004} = \sqrt{25000} = 158\,\text{m/s}$;
fundamental $f = v/(2L) = 158/1.40 \approx 113\,\text{Hz}$. The tempting shortcut is following the crest and calling that matter transport; the error is that the medium oscillates about fixed points while the pattern moves, so wave speed and particle speed are different quantities.
**2.** $\lambda = v/f = 343/500 \approx 0.69\,\text{m}$; ultrasound in
tissue ($\approx 1540\,\text{m/s}$): $\lambda \approx 1540/5\times10^6
\approx 0.31\,\text{mm}$, small enough to resolve millimetre
structures. **3.** One wavelength passes a point per period, so
$v = \lambda/T = f\lambda$. It relates the wave's own quantities; the
speed's value comes from the medium, and the relation holds whatever
the medium. **4.** $\lambda = gT^2/2\pi = 9.81 \times 225/6.283
\approx 351\,\text{m}$; $v = \lambda/T \approx 23.4\,\text{m/s}$
$\approx 84\,\text{km/h}$; travel time $2\times10^6/23.4 \approx
8.6\times10^4\,\text{s}$, about a day. Long swells outrun the storm,
which is why surfers watch the horizon before the weather arrives.
**5.** Right: humid air is *less dense* (water vapour displaces
heavier N$_2$/O$_2$), which raises the speed. Incomplete: the
stiffness changes little; the effect is mostly through $\rho$, a few
metres per second at most, which is why the correction matters for
precision acoustics and not for shouting. **6.** $d = vt/2 =
343 \times 0.6 \approx 206\,\text{m}$; a $10^\circ\text{C}$ change
alters $v$ by about $6\,\text{m/s}$ ($1.7\%$), while even a strong
$10\,\text{m/s}$ crosswind changes the travel time by well under
$0.1\%$: temperature dominates because $v \propto \sqrt{\text{absolute}
\,T}$. **7.** A crack couples modes that should be independent, so
energy leaks between modes and the sharp modal frequencies smear:
the bell's partials broaden and beat against each other, which the
ear hears as dullness. The pitch's machinery, this chapter's $v =
\sqrt{T/\mu}$ per mode, is intact; the coupling destroys the Q.
**8.** Each oscillator's stiffness gives the restoring force and its
mass the inertia, so $v = \sqrt{\text{stiffness}/\text{mass}}$ per
link; a low-Q chain damps the pulse as it passes, broadening it and
bleeding its amplitude: the reason sound fades across a field and
why the body's tissues attenuate ultrasound in centimetres.

</div>
</details>

:::

## Worked Example: The Guitar's G String

**Problem.** A classical guitar's third string is $65\,\text{cm}$
long from nut to bridge, carries tension $80\,\text{N}$, and has mass
$1.2\,\text{g}$ per metre. Compute the wave speed, the fundamental
frequency, and decide what the player changes by tightening the tuning
peg.

**Solution.** The linear density is $\mu = 1.2\times10^{-3}\,
\text{kg/m}$, so

$$
v = \sqrt{\frac{T}{\mu}} = \sqrt{\frac{80}{1.2\times10^{-3}}}
\approx 258\,\text{m/s}
$$

The fundamental (E4's standing wave with one antinode) is

$$
f_1 = \frac{v}{2L} = \frac{258}{1.30} \approx 199\,\text{Hz}
$$

close to the G string's written $196\,\text{Hz}$. Tuning the peg
changes $T$, and since $v \propto \sqrt{T}$, a $2\%$ rise in tension
raises the pitch by $1\%$, about $17$ cents, a sixth of a semitone:
tension is the coarse knob. Stopping the string against a fret is the
fine knob, shortening $L$ at fixed $v$, and the fret spacing shrinks
geometrically because pitch requires length, not length subtracted
linearly: the instrument's geometry is $1/2^n$ all the way up the
neck. $\blacksquare$

## Common Pitfalls

- **Thinking the medium travels with the wave.** The medium oscillates
  about fixed positions; only the pattern propagates, which is why a
  cork bobs and a surfer is not swept to sea with the water.
- **Confusing wave speed with particle speed.** One is set by the
  medium, the other by the phase of oscillation; a wave's crest can
  move at $23\,\text{m/s}$ while its water moves at $1\,\text{m/s}$ in
  circles.
- **Assuming all waves are non-dispersive.** Sound and string waves
  are nearly so; water waves are not, and dispersion is what sorts
  ocean swell and spreads a pulse in a cable.
- **Forgetting the amplitude's square.** Energy and intensity go as
  $A^2$, so a loudness of "twice the amplitude" is four times the
  energy, and the decibel scale exists because the linear numbers
  span eight orders of magnitude.

## Cross-References

- **[E1: Oscillators](/course/e1-oscillators/)**: the single oscillator
  whose coupled chain becomes the wave.
- **[E4: Superposition and Music](/course/e4-superposition-and-music/)**:
  what happens when two waves share a medium.
- **[E5: The Wave Equation](/course/e5-the-wave-equation/)**: the
  derivation behind this chapter's speeds.
- **[E8: The Doppler Effect](/course/e8-the-doppler-effect/)**: what a
  moving source or listener does to the observed frequency.
