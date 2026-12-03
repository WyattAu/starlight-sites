---
title: "I4: Polarisation: the Transverse Clue"
description: "Huygens' calcite mystery that defeated longitudinal waves for 130 years, Malus's 1808 sunset discovery through a Paris window, Brewster's fully-polarized glare angle, the three-filter puzzle that revives light by inserting glass, and the sky's hidden compass."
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
    {"name": "I4: Polarisation", "url": "https://physics.wyattau.com/course/i4-polarisation-the-transverse-clue/"}
  ]
}
</script>

**Recall prompts.** Before reading: can sound be polarized? What does
a polarizing filter pass? At what angle does reflected glare become
fully polarized? Failure to answer is the signal to read closely.

**The Defect.** Polarization is taught as "filtering light," and the
fact that makes it profound is dropped: *only transverse waves can
be polarized*. Polarization is therefore the experimental proof that
light's oscillation is sideways, perpendicular to travel, and it
is the clue that forced Huygens' successors to a transverse wave in
a medium that had to behave like an elastic solid, the contradiction
that Stage J eventually dissolved. The second drop is the sky: the
blue overhead is partially polarized by scattering, a compass bees
read and humans ignore.

**The One-Line Reveal.** Polarization is the direction the electric
field oscillates in, and because light is transverse, that direction
can be sorted: filters pass one orientation with $I = I_0\cos^2
\theta$, reflection polarizes fully at Brewster's angle, and crossed
filters annihilate what no longitudinal wave could ever do.

**History.** Christiaan Huygens discovered double refraction in
Iceland spar (calcite) while writing his *Traité* (1690): one ray
splitting into two, one of which behaved differently when a second
crystal was rotated. His longitudinal waves could not explain it,
and Newton's corpuscles gained temporary ground from the puzzle.
Étienne-Louis Malus, an engineer officer, stumbled on the effect in
1808 while playing with a calcite crystal against the sunset
reflecting off the Luxembourg Palace windows: the reflected light
varied with crystal orientation, and he coined *polarization*,
deriving his law $I = I_0\cos^2\theta$ two years later. David
Brewster found the complete-polarization angle in 1815. Fresnel's
1821 answer, transverse waves, scandalized mechanics (an aether that
resists sideways shear must be a solid, yet planets sail through it
freely), a contradiction that stood until relativity retired the
aether altogether. William Nicol's 1828 prism made polarimetry an
instrument, and sugar solutions' optical rotation became chemistry's
first chiral probe.

## 1. Sorting the Sideways Field

Unpolarized light carries all transverse orientations; a polarizer
passes one. Two filters at relative angle $\theta$ transmit

$$
I = I_0\cos^2\theta \quad (\text{Malus's law})
$$

crossed ($90^\circ$) give darkness, and the three-filter puzzle
shows the strangeness: with two crossed filters blocking all light,
*inserting* a third at $45^\circ$ between them revives the beam to
one eighth of its original brightness, because the middle filter
rotates the polarization into a direction the last can pass. Light
also polarizes by reflection (glare off water and roads at Brewster's
angle $\tan\theta_B = n_2/n_1$, about $53^\circ$ off water), by
scattering (the blue sky, maximally polarized at $90^\circ$ from the
Sun), and by passing through sugar solutions, which rotate the
plane proportionally to concentration and chirality.

**Ponder (attempt the calcite).** Attempt to explain double
refraction with longitudinal waves, and find where it fails: what
would a compression wave do entering calcite, and what did the two
images' differing behaviour demand?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A longitudinal wave has only one orientation available (along its
travel), so a crystal can offer it no directions to sort: the two
refracted images would behave identically under rotation, which
they do not. One image's brightness varied with the second
crystal's angle while the other's did not, demanding that the wave
carry a *sideways* arrow the crystal could select on. The
observation outran the theory for 130 years: Huygens recorded it
honestly, Newton made an ad hoc corpuscle with "sides," and only
Fresnel's transverse wave closed the account. The clue was
experimental; the theory arrived late, and the delay is the price
of a wrong default assumption.

</div>
</details>

**Ponder (attempt Brewster).** Attempt to derive Brewster's angle
geometrically: at what incidence angle is the reflected ray exactly
perpendicular to the refracted ray, and why does that geometry make
the reflected light fully polarized?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Set $\theta_r = \theta_1 + \theta_2 = 90^\circ$ (reflected and
refracted rays at right angles). Snell's law then gives
$n_1\sin\theta_1 = n_2\sin\theta_2 = n_2\cos\theta_1$, so
$\tan\theta_1 = n_2/n_1$: Brewster's angle, $53^\circ$ off water,
$56^\circ$ off glass. At that geometry the reflected ray's electric
field can only oscillate in the one direction (perpendicular to the
plane containing all three rays), because in-plane oscillation would
require the field to point along the ray's own direction of travel,
which transversality forbids: the reflection is completely
polarized, which is why polarizing sunglasses at the right angle
kill water glare while barely dimming the scene.

</div>
</details>

:::note[Quick check]

1. (E) State what oscillates in polarized light, and the two
   perpendicularities that define transversality.
2. (E) Unpolarized light passes a polarizer. Compute the transmitted
   intensity, and the result after a second at $30^\circ$.
3. (M) Compute Brewster's angle for glass ($n = 1.5$) and for water.
4. (M) The three-filter puzzle: compute the final intensity with all
   three at $45^\circ$ steps, and compare with two crossed filters.
5. (M) Trap: "polarizing sunglasses make images dimmer, so they must be
   coloured filters." Decide what they actually select.
6. (M) Compute the maximum polarization of skylight by single scattering,
   and state where in the sky it peaks.
7. (H) Decide why LCD screens have polarizers at both faces, and what
   the liquid crystal layer does between them.
8. (H) Synthesise with I3 and Stage K: state what polarization proves
   about light's oscillation, and what the single-photon
   polarization experiment (a photon "passing" a polarizer) prepares
   the quantum stages for.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The electric field's direction, perpendicular to travel and
(to linear polarization) lying in one fixed plane; transversality
is the two perpendicularities, wave direction and field direction. The tempting shortcut is trying to polarise sound waves; the mistake is that polarisation requires transverse oscillation, and its absence in sound is the clue that sound is longitudinal.
**2.** First filter: $50\%$ (unpolarized input, average of
$\cos^2$). Second at $30^\circ$: $0.5 \times \cos^2 30^\circ =
0.5 \times 0.75 = 37.5\%$. **3.** Glass: $\arctan 1.5 \approx
56.3^\circ$; water: $\arctan 1.33 \approx 53.1^\circ$, the fisherman's
glare angle. **4.** Step one: $I_0/2$; step two: $(I_0/2)\cos^2 45
= I_0/4$; step three: $(I_0/4)\cos^2 45 = I_0/8$: inserting the
middle filter changes $0$ to $I_0/8$, the experiment that proves
filters rotate states rather than merely subtract. **5.** They
select orientation, not colour: glare (horizontally polarized by
reflection) is rejected while diffusely lit scenes, weakly
polarized, pass. The slight tint comes from coating choices, not
from colour filtering. **6.** Up to $100\%$ for single Rayleigh
scattering at $90^\circ$ from the Sun, peaking in a ring around the
antisolar point at $90^\circ$ elevation: bees exploit it, humans
need two polarizing films to notice. **7.** The back polarizer
defines one allowed exit direction; the liquid crystal layer rotates
the polarization of each pixel by an electrically controlled amount,
so the front polarizer passes a chosen fraction: voltage painting
with rotation, the flat screen's whole trick. **8.** Polarization
proves the oscillation is transverse, sideways, sortable by
orientation; a single photon meeting a polarizer passes with
probability $\cos^2\theta$ and emerges with its polarization reset
along the axis: Malus's law as probability, the quantum stages'
front door.

</div>
</details>

:::

## Worked Example: The Revived Beam

**Problem.** Unpolarized light of intensity $I_0$ meets three
polarizers: the first vertical, the second at $45^\circ$, the third
horizontal. Compute the final intensity with and without the middle
filter, and decide what the middle filter physically does.

**Solution.** Without the middle filter, vertical meets horizontal:
the transmission is exactly zero, $\cos^2 90^\circ = 0$ on top of
the first filter's $50\%$: darkness. With the middle filter:

$$
I_1 = \tfrac{1}{2}I_0, \quad I_2 = \tfrac{1}{2}I_0\cos^2 45^\circ =
\tfrac{1}{4}I_0, \quad I_3 = \tfrac{1}{4}I_0\cos^2 45^\circ =
\tfrac{1}{8}I_0
$$

One eighth of the beam survives, where without the insert *none*
did: adding glass brightened the system. The middle filter's action
is projection: it collapses each photon's polarization onto its own
axis with probability $\cos^2 45^\circ$, producing photons *aligned
at $45^\circ$*, of which the horizontal filter then passes half.
The paradox is only paradoxical if filters subtract; they actually
*project*, and sequential projections can revive what a single
projection would kill: the mathematics Stage K's measurement
postulate will generalize word for word. $\blacksquare$

## Common Pitfalls

- **Applying Malus's law to unpolarized light directly.** Average
  first: an unpolarized beam loses half in the first polarizer,
  whatever its axis.
- **Calling polarization a colour effect.** It is an orientation
  effect; sunglasses tint by coating, and select by angle.
- **Forgetting reflection and scattering as polarizers.** Glare,
  sky, and rainbows arrive pre-polarized, which is why the angle of
  your head changes what sunglasses do.
- **Treating crossed filters as absolute erasers.** Insert a rotated
  filter between them and light returns: filters project states,
  they do not absorb "all of it forever," and that sentence is
  quantum mechanics in optical costume.

## Cross-References

- **[H5: Light as an EM Wave](/course/h5-light-as-an-em-wave/)**:
  the transverse wave being sorted.
- **[I2: Interference](/course/i2-interference-youngs-experiment/)**:
  the amplitude bookkeeping the projections obey.
- **[I5: Lenses and Mirrors](/course/i5-lenses-and-mirrors/)**: the
  imaging stack the filters join.
- **[Stage K: Quantum Foundations](/hub/)**: the measurement
  postulate this chapter's arithmetic foreshadows.
