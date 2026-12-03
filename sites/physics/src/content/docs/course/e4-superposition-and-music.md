---
title: "E4: Superposition, Standing Waves, and Music"
description: "Waves pass through each other and add: beats as the difference frequency, standing waves as two travellers in opposite directions, instruments as resonators with harmonic recipes, and the Pythagorean comma that forced equal temperament."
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
    {"name": "E4: Superposition and Music", "url": "https://physics.wyattau.com/course/e4-superposition-and-music/"}
  ]
}
</script>

**Recall prompts.** Before reading: what happens when two waves occupy
the same place at the same time? What is a standing wave, and where are
its nodes? Why does a stopped organ pipe sound an octave lower than an
open one of the same length? Failure to answer is the signal to read
closely.

**The Defect.** Interference is taught with formulas and standing waves
with diagrams, and the principle under both is left implicit: waves add
where they overlap because the wave equation is linear. Students then
picture waves "colliding" and destroying each other, cannot say where
destructive interference's energy went, and treat a standing wave as a
pattern in place of an explanation. Music compounds the deficit: the
scale's twelve equal semitones are taught as convention, when they are
the unique compromise between integer frequency ratios that refuse to
close into a circle, a fact Pythagoras' school found with a single
string twenty-five centuries ago.

**The One-Line Reveal.** Overlapping waves sum point by point; two
travelling waves of equal frequency in opposite directions form a
standing wave whose allowed wavelengths are the ones that fit the
boundary, and the whole of musical instruments and scales is that
statement plus a tuning compromise.

**History.** Pythagoras' school, around the sixth century BC, built
music theory on the monochord: halve the string for the octave (2:1),
take two-thirds for the perfect fifth (3:2), and stack twelve fifths to
find that the stack overshoots seven octaves by a small interval, the
**Pythagorean comma** (about $23.5$ cents, a quarter of a semitone).
The mismatch is mathematics, not craftsmanship: $(3/2)^{12} \approx
129.7$ against $2^7 = 128$. Marin Mersenne's *Harmonie universelle*
(1636) measured frequencies and string laws for the first time;
Joseph Sauveur coined "acoustics" in 1701 and named the harmonics;
and Hermann von Helmholtz's *On the Sensations of Tone* (1863)
explained timbre as a recipe of harmonics, verifying it with
resonators. The temperament dispute, how to spend the comma, ran for
two centuries: well temperaments bent different fifths by different
amounts (Bach's *Well-Tempered Clavier*, 1722, plays in every key on
one instrument), and equal temperament, twelve identical semitones of
$2^{1/12}$, became the industrial standard as fixed-pitch keyboards
spread.

## 1. Superposition and Interference

When two waves overlap, the displacement is the *sum* of the separate
displacements:

$$
y = y_1 + y_2
$$

and after crossing, each wave continues as though the other never
existed. Where crests meet crests the sum is large (constructive);
where crest meets trough the sum cancels (destructive). Two speakers
driven in phase produce loud and silent bands separated by half a
wavelength, and noise-cancelling headphones synthesize the trough for
every crest the world sends. The trap is energy: destructive
interference destroys *nothing*, the cancelled energy reappears where
the pattern is constructive. Superposition redistributes; conservation
still balances.

## 2. Beats

Two tones of $f_1$ and $f_2$ near each other add to a wave whose
frequency is the average and whose amplitude pulses at the difference:

$$
\cos(2\pi f_1 t) + \cos(2\pi f_2 t) = 2\cos\left(\pi(f_1 - f_2)t\right)
\cos\left(\pi(f_1 + f_2)t\right)
$$

Piano tuners listen for the beat's disappearance: unison reached when
the pulse stops. The beat is also a measurement instrument, converting
a small frequency difference into a countable slow pulse.

## 3. Standing Waves: Two Travellers, Opposite Ways

Reflect a travelling wave from a wall and the incident and reflected
waves superpose into a pattern that no longer travels: fixed nodes
where the two always cancel, antinodes where they always add. The
boundary conditions select the wavelengths that fit, and for a string
of length $L$ fixed at both ends,

$$
\lambda_n = \frac{2L}{n}, \qquad f_n = \frac{nv}{2L}, \quad n = 1, 2, 3, \ldots
$$

a ladder of harmonics, all integer multiples of the fundamental. An
open pipe supports the same ladder with $v/(2L)$; a pipe closed at
one end admits only odd harmonics, $f_n = nv/(4L)$ with $n$ odd, and
its fundamental is an octave below the open pipe of the same length.
Timbre is the recipe: a flute plays nearly pure fundamental plus weak
harmonics, a clarinet emphasises odd harmonics, a bowed string carries
a bright spread, and the ear identifies the instrument by the recipe,
not the pitch.

**Ponder (attempt the comma).** Attempt to build a twelve-note scale
from pure fifths (3:2) and pure octaves (2:1), and discover the
overshoot. Then attempt to decide what a keyboard builder must give
up, and what Bach's well temperament spent the comma on.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Twelve stacked fifths give $(3/2)^{12} = 129.75$ times the starting
frequency; seven octaves give $2^7 = 128$. The fifths overshoot by
$1.36\%$, about $23.5$ cents: the circle of fifths does not close.
Any fixed-fret or fixed-key instrument must spend the comma somewhere:
shrink one fifth (the "wolf"), spread the error across all fifths
(equal temperament, each fifth at $2^{19/12} \approx 1.4983$ instead
of $1.5$, about $2$ cents flat), or tune each key beautifully and
others badly (meantone and well temperaments). Bach's well temperament
spent the comma unevenly so that every key plays in tune and each key
keeps its own colour, which is the point of a collection of preludes
and fugues in all twenty-four keys.

</div>
</details>

**Ponder (attempt the recipe).** A flute and a clarinet play the same
written note at the same loudness. Attempt to explain how the ear
distinguishes them instantly, using the harmonic ladders of open and
closed pipes, and predict what a pure sine tone would sound like.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Pitch comes from the fundamental; timbre comes from the ladder above
it. The flute is nearly an open pipe: a strong fundamental with
weaker even and odd harmonics. The clarinet behaves like a stopped
pipe: odd harmonics dominate, and the missing evens give the hollow
colour. The ear analyses the recipe, not the note. A pure sine tone,
one frequency only, sounds like a whistle: featureless, hard to
identify, faintly electronic. Every "instrumental" sound a listener
recognises is harmonic content, which is why synthesis engines build
instruments from the same ladders Helmholtz measured.

</div>
</details>

:::note[Quick check]

1. (E) Two speakers in phase emit $686\,\text{Hz}$. Compute the spacing of
   loud and silent bands along a line $2\,\text{m}$ away, and state
   what happens to the cancelled energy.
2. (E) A piano tuner hears $2$ beats per second between a $440\,\text{Hz}$
   fork and a string. State the string's two possible frequencies.
3. (M) Derive the standing-wave condition $L = n\lambda/2$ for a string
   fixed at both ends, and compute the first four frequencies for
   $L = 0.70\,\text{m}$, $v = 158\,\text{m/s}$.
4. (M) Compute the fundamental of a $1.32\,\text{m}$ stopped pipe, and
   compare with the same-length open pipe.
5. (M) Trap: "in destructive interference the two waves annihilate and
   their energy vanishes." Decide the error and where the energy is.
6. (M) A guitar string's second harmonic is $220\,\text{Hz}$. Compute the
   fundamental, and state what the player changed to reach it.
7. (H) Compute the size of equal temperament's fifth in cents above the
   pure fifth, and decide why orchestras accept it.
8. (H) Synthesise with E2: a flute note near $600\,\text{Hz}$ can be
   blown into its second mode by mistake. Decide, with resonance
   language, why the note jumps, and what the player's breath pressure
   does to the ladder.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\lambda = 343/686 = 0.50\,\text{m}$, so loud and silent bands
alternate every $0.25\,\text{m}$ (path difference half a wavelength
flips the phase). The cancelled energy appears in the loud bands:
superposition redistributes, conservation holds. The tempting shortcut is adding intensities when waves overlap; the mistake is that superposition adds amplitudes, and interference lives in the cross term that intensities miss. **2.** $438$ or
$442\,\text{Hz}$: the beat rate gives the magnitude of the detuning,
not its sign, which is why tuners check which direction removes the
beats. **3.** Fixed ends are nodes, so an integer number of
half-wavelengths must fit: $L = n\lambda/2$. With $v = 158$: $f_1 =
113$, $f_2 = 226$, $f_3 = 339$, $f_4 = 452\,\text{Hz}$, all multiples
of the fundamental. **4.** Stopped: $f_1 = v/(4L) = 343/5.28 \approx
65\,\text{Hz}$; open: $343/2.64 \approx 130\,\text{Hz}$, an octave
above. **5.** Waves do not annihilate; they add pointwise, and where
they cancel locally the energy is elsewhere in the pattern, at the
constructive bands. The phrase "annihilate" borrows from particle
physics and imports a violation of conservation that never happens.
**6.** $f_1 = 110\,\text{Hz}$; the player shortened the string (fret)
or raised the tension (tuning), either of which scales the whole
ladder. **7.** Equal temperament's fifth is $700$ cents against the
pure $702$: two cents flat, one third of the comma spread across
every fifth. Orchestras accept it because the alternative, pure
fifths, makes some keys unplayable; two cents is under the ear's
discrimination for most listeners in context. **8.** The flute is a
resonator: blowing harder feeds energy at frequencies near the next
mode, and past the lip-note threshold the instrument locks to the
second mode, an octave up, a mode jump. Breath pressure selects which
ladder rung dominates, which is why flute technique is as much
airflow as fingering.

</div>
</details>

:::

## Worked Example: The Organ's Big Pipes

**Problem.** A cathedral organ's lowest pipe plays C2, $65\,\text{Hz}$,
open at both ends. Compute its length, the length of the stopped pipe
that plays the same note, and the wavelength of its third harmonic in
each case.

**Solution.** For the open pipe, $f_1 = v/(2L)$ gives

$$
L = \frac{v}{2f_1} = \frac{343}{130} \approx 2.64\,\text{m}
$$

The stopped pipe plays the same note at half the length:

$$
L = \frac{v}{4f_1} = \frac{343}{260} \approx 1.32\,\text{m}
$$

which is why pedal towers bulge: the open $2.64\,\text{m}$ pipe is the
elegant option, the stopped one fits the case. The open pipe's third
harmonic is $195\,\text{Hz}$ with wavelength $v/f = 343/195 \approx
1.76\,\text{m}$, exactly $2L/3$, the third rung of the ladder. The
stopped pipe's third *sounding* partial is its fifth harmonic
($n = 5$ in $nv/4L$), at $325\,\text{Hz}$: odd numbers only, and the
missing even rungs are the clarinet's hollow colour played by a
cathedral. $\blacksquare$

## Common Pitfalls

- **Thinking waves collide and destroy.** They cross unchanged; the
  sum is momentary and local, and conservation keeps every joule.
- **Drawing standing waves as waves that stopped moving.** Nothing
  travels, but the constituent waves do: the pattern is a sum of two
  travellers, and nodes are the places where they cancel forever.
- **Applying the open-pipe formula to a stopped pipe.** The closed end
  forces a node, admits only odd harmonics, and drops the fundamental
  an octave: use $nv/4L$ with $n$ odd.
- **Teaching the scale as pure convention.** Twelve equal semitones
  solve a mathematical constraint, the non-closing circle of fifths,
  and the solution's two-cent error is why some ears prefer historical
  temperaments.

## Cross-References

- **[E3: Waves](/course/e3-waves/)**: the travelling waves that
  superpose here.
- **[E2: Damping and Resonance](/course/e2-damping-and-resonance/)**:
  the Q that decides how long each mode rings.
- **[E5: The Wave Equation](/course/e5-the-wave-equation/)**: the
  linearity that licenses superposition, made explicit.
- **[E8: The Doppler Effect](/course/e8-the-doppler-effect/)**: what
  relative motion does to these frequencies.
