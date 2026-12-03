---
title: "I1: Reflection, Refraction, and Fermat's Principle"
description: "The law of reflection from Hero of Alexandria, Snell's law from a 1621 manuscript found only in 1703, Fermat's least-time principle that derives both from one sentence, and why the pool looks shallower than it is."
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
    {"name": "I1: Reflection and Refraction", "url": "https://physics.wyattau.com/course/i1-reflection-refraction/"}
  ]
}
</script>

**Recall prompts.** Before reading: what stays equal in reflection?
What changes at a boundary between media? Why does a straw look bent
in a glass of water? Failure to answer is the signal to read closely.

**The Defect.** Reflection and refraction are taught as two laws to
memorise, with the refractive index as a table lookup. The deeper
structure is missing: both laws are consequences of one variational
sentence, Fermat's principle, that light takes the path of least
time, and the index of refraction is not a mere constant but the
ratio $c/v$, the wave's slowness *inside matter*, which is why
refraction bends, prisms split, and a pond lies about its depth.
Huygens' wave construction shows *why* the wave bends: each point on
a wavefront is a source of new wavelets, and the front turns because
one side of it walks slower.

**The One-Line Reveal.** Light takes the path of least time, and that
one sentence generates equal angles in reflection, Snell's
$\sin\theta_1/v_1 = \sin\theta_2/v_2$ in refraction, and total
internal reflection past the critical angle: geometry as
economy.

**History.** Hero of Alexandria proved the equal-angles law around
AD 60 by noting that the least-distance path makes equal angles.
Ptolemy measured refraction angles and failed to find the linear law;
Ibn Sahl in Baghdad got the correct relation in 984, and Willebrord
Snellius rediscovered it around 1621 in a manuscript that was never
published, surfacing only in 1703, which is why Dutch speakers say
Snellius and French speakers say Descartes (who published his own
derivation in 1637, from a (wrong) particle model that nonetheless
got the ratio right). Pierre de Fermat's least-time principle (1662)
unified reflection and refraction in one sentence and provoked a
century's fight over whether nature "chooses" purposes: the
teleology objection Leibniz and Maupertuis turned into least-action,
Stage C's grandchild. Huygens' *Traité* (1690) built refraction from
wavelets and explained the $v < c$ slowness a century before anyone
measured it.

## 1. The Two Laws

Reflection at a smooth surface: the angle of incidence equals the
angle of reflection, both measured from the normal. Refraction at a
boundary between media with indices $n_1$ and $n_2$:

$$
n_1\sin\theta_1 = n_2\sin\theta_2, \qquad n = \frac{c}{v}
$$

Light bends *toward* the normal entering a slower medium (air into
water: $n = 1.00$ to $1.33$) and away leaving it. Past the critical
angle $\theta_c = \arcsin(n_2/n_1)$, light cannot leave at all and
reflects totally, the fibre optic's whole trick: a glass thread
guiding light around corners by keeping every strike above the
critical angle. Prisms disperse because $n$ varies slightly with
wavelength (C3's argon chemistry, in effect), fanning white light
into its components: the rainbow is water droplets running the same
dispersion with internal reflection.

## 2. Fermat's Principle, and Huygens' Construction

Fermat: of all paths from $A$ to $B$, light takes the one minimizing
travel time. In one medium, least time equals least distance: equal
angles, Hero's result. Across a boundary, the straight line is slow
(some of it in the slow medium) and the bent line is fast, and
minimizing $t = (L_1/v_1 + L_2/v_2)$ by calculus spits out Snell's
law. Huygens' construction makes the mechanism visible: each point
on a wavefront emits a wavelet after $dt$, and the new front is
their envelope; entering a slower medium, the wavelets on one side
advance less, the front rotates, and the bend is automatic. The two
pictures are equivalent, one variational, one constructive, and the
modern statement of both lives in quantum electrodynamics' path
integrals, which are Fermat's least-time with all paths summed.

**Ponder (attempt the lifeguard).** A lifeguard runs on sand
($5\,\text{m/s}$) and swims in water ($1.5\,\text{m/s}$) toward a
drowning swimmer. Attempt to find the path that arrives soonest,
and verify that the crossover point obeys Snell's law with
"indices" $n_\text{sand}/n_\text{water} = v_\text{swim}/v_\text{run}$.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The straight line is not fastest: running farther on fast sand and
entering the water closer to the swimmer wins, with the entry point
settling where a small shift changes nothing. Minimizing
$t = \sqrt{a^2 + x^2}/v_1 + \sqrt{b^2 + (D-x)^2}/v_2$ over the
entry distance $x$ gives $\sin\theta_1/v_1 = \sin\theta_2/v_2$:
Snell's law with the slow medium playing the "high index." The
lifeguard bends exactly as light does, which is Fermat's principle
made human: neither the guard nor the light aims at the target, and
the fastest path *looks* aimed.

</div>
</details>

**Ponder (attempt the lie).** Attempt to explain the apparent depth
of a pool: why does the floor look at about three-quarters of its
real depth, from Snell's law at small angles, and what happens to
the illusion as you move your head?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A ray from the floor refracts away from the normal leaving the water,
and the eye back-projects the ray along its final direction, placing
the floor's image on a shallower ray: for small angles,
apparent depth $= d/n_\text{water} = d/1.33 \approx 0.75d$. The
illusion is geometry, not decoration: every ray from the floor bends
at the surface, and the brain's straight-line assumption reassembles
them into a virtual image three-quarters deep. Move your head far
enough and rays arrive at wide angles, where the exact Snell relation
is no longer linear and the image stretches: the pool lies less
convincingly from the side.

</div>
</details>

:::note[Quick check]

1. (E) Compute the speed of light in water ($n = 1.33$) and in glass
   ($n = 1.5$).
2. (E) A ray hits an air-glass boundary at $40^\circ$. Compute the
   refraction angle ($n_\text{glass} = 1.5$).
3. (M) Compute the critical angle for water-to-air, and state what the
   underwater swimmer sees looking up at wide angles.
4. (M) Derive Snell's law from Fermat's principle for a flat boundary.
5. (M) Trap: "light bends because it speeds up entering glass." Decide
   the error and the correct sign.
6. (M) A prism splits white light because $n$ varies with wavelength.
   State which colour bends most for typical glass, and why.
7. (H) State why optical fibres keep light inside with no mirrors, and
   what the critical-angle condition is doing along the length.
8. (H) Synthesise with H5 and C3: state what the refractive index
   measures about the wave inside matter, and how dispersion is a
   resonance story (the response of electrons at different
   frequencies).


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Water: $v = 3\times10^8/1.33 \approx 2.26\times10^8\,
\text{m/s}$; glass: $2.0\times10^8\,\text{m/s}$: a quarter to a
third slower, which is the entire mechanism of bending. The tempting shortcut is treating the ray as the whole story with no wave reasoning; the error is that Snell's laws descend from wavefront continuity, and total internal reflection is where the ray picture's index rule bites.
**2.** $1\sin 40^\circ = 1.5\sin\theta_2$, so $\sin\theta_2 =
0.643/1.5 = 0.428$ and $\theta_2 \approx 25.4^\circ$: bent toward
the normal, as every air-to-glass ray is. **3.** $\theta_c =
\arcsin(1/1.33) \approx 48.8^\circ$; beyond that angle from the
vertical, light reflects totally off the surface, so the swimmer
sees a bright mirror-like sheet outside a cone of sky: the
underwater "Snell's window." **4.** Minimize
$t = \sqrt{a^2+x^2}/v_1 + \sqrt{b^2+(D-x)^2}/v_2$; setting
$dt/dx = 0$ gives $x/(v_1 L_1) = (D-x)/(v_2 L_2)$, and reading the
sines off the geometry gives $\sin\theta_1/v_1 = \sin\theta_2/v_2$:
the least-time condition *is* Snell's law. **5.** Glass has $n >
1$, so light is *slower* inside; entering from air it bends toward
the normal, and the bend direction is set by the speed change, not
by any acceleration: the wave's front pivots, nothing accelerates
along the path. **6.** Blue/violet bends most, because $n$ rises as
wavelength falls (normal dispersion): shorter waves interact more
strongly with the glass's electronic resonances, fanning the
colours apart in the order the rainbow repeats.
**7.** Each strike at the wall exceeds $\theta_c$, so total
internal reflection returns it to the core; the fibre is a pipeline
of collisions that never leak, and its "no mirrors" claim is really
"a mirror at every graze, free of charge."
**8.** $n = c/v$ measures how much the wave is slowed by matter's
polarizable electrons, and dispersion measures how that slowing
varies with frequency near resonances: C3's potentials at optical
frequencies, H5's wave answering matter.

</div>
</details>

:::

## Worked Example: Snell's Window

**Problem.** An underwater diver looks upward from just below the
surface. Compute the half-angle of the bright cone through which the
sky is visible ($n_\text{water} = 1.33$), and what lies outside it.

**Solution.** Rays from above refract into the water within a cone
whose edge corresponds to grazing incidence from below,
$\theta_\text{water} = \theta_c$:

$$
\theta_c = \arcsin\frac{n_\text{air}}{n_\text{water}} =
\arcsin\frac{1.00}{1.33} \approx 48.8^\circ
$$

Inside a $97.6^\circ$ cone (half-angle $48.8^\circ$ from the
vertical) the diver sees the entire sky, compressed: the whole
$180^\circ$ hemisphere of sky is squeezed into the cone by
refraction, with objects near the horizon appearing near the cone's
rim. Outside the cone, total internal reflection turns the surface
into a silvered mirror showing the underwater world's own reflection:
a bright circular window and a mirror filling the rest of the sky.
The effect needs no special optics, only the critical angle, and
every snorkeller has seen it without naming it. $\blacksquare$

## Common Pitfalls

- **Measuring angles from the surface.** Both laws use the normal:
  angles from the surface double-count the geometry and flip the
  sign of the error.
- **Bending the wrong way.** Entering a slower medium (higher $n$),
  light bends toward the normal; leaving it, away. The straw's
  apparent bend is the eye's back-projection, not the ray's.
- **Forgetting dispersion's cause.** The index's wavelength
  dependence is matter's frequency response, which is why prisms and
  rainbows fan violet farther than red.
- **Confusing Fermat's principle with aiming.** Light does not know
  the destination; least time is what survives the interference of
  all paths, and the "purpose" language is a seventeenth-century
  fossil.

## Cross-References

- **[H5: Light as an EM Wave](/course/h5-light-as-an-em-wave/)**: the
  wave that bends.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the resonance language behind dispersion.
- **[I2: Interference](/course/i2-interference-youngs-experiment/)**:
  where the ray picture breaks.
- **[I5: Lenses and Mirrors](/course/i5-lenses-and-mirrors/)**: the
  laws aimed at image formation.
