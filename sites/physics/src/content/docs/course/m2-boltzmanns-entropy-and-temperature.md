---
title: "M2: Boltzmann's Entropy and Temperature"
description: "Temperature as the slope of entropy against energy: the two-state solid's thermometer, the negative temperatures hotter than infinity that lasers"
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-m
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
    {"name": "Stage M", "url": "https://physics.wyattau.com/course/"},
    {"name": "M2: Boltzmann's Entropy and Temperature", "url": "https://physics.wyattau.com/course/m2-boltzmanns-entropy-and-temperature/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is temperature, once the
counting is done? Can a temperature be negative, and what would
that mean? What does heat flow from hot to cold look like in
entropy's language? Failure to answer is the signal to read closely.

**The Defect.** Temperature arrives as "how hot," calibrated by
thermometers, and entropy as "disorder." The physics: temperature is
a *slope*, $1/T = \partial S/\partial E$, the rate at which entropy
grows as energy is added, and once entropy is multiplicity (M1),
temperature becomes a property of the counting. That reading makes
negative temperatures sensible (not colder than zero but *hotter
than infinity*), explains why heat flows the way it does, and gives
temperature its microscopic identity beyond F3's gas-specific
kinetic energy.

**The One-Line Reveal.** Temperature is the inverse of entropy's
slope, $1/T = \partial S/\partial E$: systems where entropy grows
slowly with energy are hot, and a system whose entropy *falls* with
added energy has negative temperature, hotter than any positive
temperature in the sense that heat flows from it to everything.

**History.** The slope definition is Gibbs's and Boltzmann's
jointly: Boltzmann's 1877 counting plus Gibbs's 1902 *Elementary
Principles of Statistical Mechanics* formalized $S$ and its
derivatives, and Planck's constant-fitting gave $k$ its value.
Negative temperatures were understood by the 1950s and realized in
nuclear spin systems (Purcell and Pound, 1951): a spin population
inverted carries a negative absolute temperature, and the concept
stopped being exotic the day the laser (a population-inverted
medium) became engineering. Temperature's slope reading also
clarifies the third law: as $E$ approaches the ground state's
ceiling from above, $\partial S/\partial E$ diverges, so absolute
zero is a limit approached, never crossed.

## 1. The Slope Definition

From M1's counting, entropy is $S(E) = k\ln\Omega(E)$ with $\Omega$
the multiplicity at energy $E$. Define temperature by

$$
\frac{1}{T} = \frac{\partial S}{\partial E}
$$

The reading: adding energy to a cold system (few ways to spend it)
buys lots of new microstates, steep slope, small $T$; adding energy
to a hot system (already spread over many states) buys few, flat
slope, large $T$. Heat flow's direction drops out of the second law
in one line: contact two systems and the combined entropy grows
only if energy moves from steep-slope (cold) to flat-slope (hot),
which is "hot to cold" rewritten in counting. For the ideal gas
this slope reproduces F3's $\tfrac{3}{2}kT$; for other systems it
generalizes, which is the point.

## 2. Negative Temperature: Hotter Than Infinity

A system whose entropy *decreases* as energy is added has negative
$T$. The two-state solid does it: with most sites excited, adding
energy *reduces* the number of arrangements (fewer empty slots
remain), so $\partial S/\partial E < 0$. Population inversion in a
laser's gain medium is the same arithmetic: more atoms in the upper
level than the lower, negative absolute temperature, and the
ordering of temperatures runs

$$
0^+ \; < \; \ldots \; < \; +\infty \; < \; -\infty \; < \; \ldots
\; < \; 0^-
$$

Negative temperatures sit *above* positive infinity on the hotness
scale: heat flows from a $-50\,\text{K}$ spin system to any positive-
temperature body it touches. The catch: negative temperature needs
a bounded spectrum (a maximum energy), which is why gases, whose
kinetic energy is unbounded, never reach it.

**Ponder (attempt the slope).** Attempt to derive heat flow's
direction from the slope definition: two systems at $T_1 < T_2$
exchange energy $\delta E$; write the total entropy change and
decide which way $\delta E$ must run for it to be positive.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Total entropy change: $\delta S = \left(\frac{1}{T_1} -
\frac{1}{T_2}\right)\delta E$ with $\delta E$ the energy *gained by
system 1*. For $T_1 < T_2$, $1/T_1 > 1/T_2$, so $\delta S > 0$
requires $\delta E > 0$: energy flows *into* the colder (steeper)
system. The second law is the slope comparison, and heat flow's
folk direction ("hot to cold") is its consequence, not its
definition. With a negative temperature in the mix, energy flows
from the negative system to every positive one, the slope
comparison's automatic verdict.

</div>
</details>

**Ponder (attempt the inversion).** Attempt to read the temperature
of M1's two-state solid as a function of the excited fraction $f$:
compute $T$ at $f = 10\%$, $50\%$, and $70\%$, and decide what the
laser's population inversion demands.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$S = k\ln\binom{N}{Nf}$ gives, via Stirling, $1/T = (k/\varepsilon)
\ln\left(\frac{1-f}{f}\right)$, so $T = \varepsilon/(k\ln((1-f)/f))$.
At $f = 10\%$: $T = \varepsilon/(k \times 2.20) \approx
0.45\,\varepsilon/k$, cold. At $f = 50\%$: $\ln 1 = 0$,
$T = \infty$, the flattest slope. At $f = 70\%$: $T =
\varepsilon/(k \times (-0.847)) \approx -1.18\,\varepsilon/k$,
negative: the $70\%$ system is hotter than the $50\%$ system,
which is hotter than any finite positive temperature. A laser's
gain medium needs $f > 50\%$ to amplify: pumping past infinity,
the industry's strangest temperature requirement.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) Compute the slope definition's reading for the ideal gas: show
   $1/T = 3Nk/2E$, and recover F3's energy.
2. (E) State which entropy changes when heat flows, and why the second
   law picks the direction.
3. (M) Compute the temperature of M1's two-state solid at $60\%$
   excited fraction, and its sign.
4. (M) State the two conditions negative temperature requires, and why
   an ideal gas can never reach one.
5. (M) Trap: "negative temperature is below absolute zero." Decide the
   ordering on the hotness scale.
6. (M) Compute the entropy of mixing for equal moles of two ideal
   gases, and connect to F5's free-expansion answer.
7. (H) Decide why the third law follows from the slope reading: what
   happens to $\partial S/\partial E$ near the ground state's
   ceiling?
8. (H) Synthesise with F3 and K1: state what F3's kinetic temperature
   is a special case of, and what K1's Planck counting shares with
   M2's slope.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the hotness ordering wraps through infinity; negative temperature dumps heat into every positive system. Slot 8: the two-state solid's slope comparison is M2's temperature definition made visible.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** For an ideal gas $S = Nk\ln(E^{3/2}) + \ldots$, so
$1/T = \partial S/\partial E = 3Nk/2E$, giving $E = \tfrac{3}{2}
NkT$: the kinetic identity derived from counting, not assumed. The tempting shortcut is reading entropy as disorder; the mistake is that multiplicity is the definition, and 'disorder' collapses when microstates outnumber the intuitively messy ones.
**2.** Both entropies change; the total rises when energy leaves
the flatter slope for the steeper one: the direction chosen by
which comparison makes $\delta S$ positive.
**3.** $T = \varepsilon/(k\ln(0.4/0.6)) = \varepsilon/(k \times
(-0.405)) \approx -2.5\,\varepsilon/k$: negative, and hotter than
every positive temperature.
**4.** Negative temperature needs a bounded spectrum (a maximum
energy) and internal equilibrium; the ideal gas's kinetic energy
is unbounded, so its slope never goes negative: gases have no
ceiling to invert against.
**5.** Negative temperatures are *above* positive infinity: they
dump heat into any positive system. "Below zero" reads the wrong
axis; the temperature axis wraps through infinity.
**6.** $\Delta S_\text{mix} = -nR(x_1\ln x_1 + x_2\ln x_2)$, and
for a 50-50 mix per mole pair: $2R\ln 2 \approx 11.5\,\text{J/K}$
per mole of each: the free expansion's $nR\ln 2$ again, mixing
being many small expansions at once.
**7.** Near the ground state, adding energy creates a
disproportionate burst of new arrangements, so the slope
$\partial S/\partial E$ diverges and $T \to 0^+$: absolute zero is
infinite slope, approachable from above, never reached (the third
law as slope arithmetic).
**8.** F3's $\tfrac{3}{2}kT$ kinetic reading is the ideal gas's
special case of the slope definition; K1's Planck counting shares
the exact move (multiply the count, take the log): entropy and
temperature are counting's slope, in every system from spin solid
to star.

The trap is ranking negative temperature below absolute zero: the
mistake is reading the wrong axis, since hotness wraps through
infinity and a population-inverted spectrum, possible only behind a
bounded energy ceiling, dumps heat into every positive-temperature
system.

</div>
</details>

:::

## Worked Example: The Spin System's Thermometer

**Problem.** M1's $100$-site two-state solid sits at $60\%$
excitation. Compute its temperature in units of $\varepsilon/k$,
its entropy, and what happens when it is brought into contact with
a fresh $10\%$-excited solid of equal size.

**Solution.** The temperature:

$$
T = \frac{\varepsilon}{k\ln\left(\frac{1 - f}{f}\right)} =
\frac{\varepsilon}{k\ln(0.4/0.6)} \approx -2.47\,\frac{\varepsilon}{k}
$$

negative, and hotter than any positive-temperature body. Entropy of
the $60$-excitation macrostate: $S = k\ln\binom{100}{60} \approx
k \times 27.0 \approx 3.7\times10^{-22}\,\text{J/K}$. On contact,
the combined system's $100$ sites hold $64$ excitations ($70 + 10$
spread over $200$ sites: $f = 40\%$), which is *positive*
temperature: the inverted solid dumps energy into the fresh one
until both equilibrate at $40\%$, heat flowing from the negative
system to the positive one exactly as the slope comparison demands.
The exercise is a laser's energy accounting in a hundred sites:
population inversion as a negative-temperature thermometer, and
equilibrium as the slope's equalization. $\blacksquare$

## Common Pitfalls

- **Reading negative temperature as "colder."** The hotness scale
  runs through infinity; negative sits above all positive, and
  contact proves it by energy's direction.
- **Assuming temperature equals average kinetic energy everywhere.**
  That identity is ideal-gas specific; spin systems, radiation
  fields, and two-level media have temperatures their kinetic
  energies know nothing about.
- **Forgetting the bounded spectrum requirement.** Negative
  temperature needs a ceiling; unbounded kinetic spectra cannot
  invert, which is why the phenomenon lives in spins, radiation,
  and lasers.
- **Treating the third law as unreachable trivia.** The slope
  diverges near the ground state: absolute zero's unattainability
  is the same arithmetic, with cryogenics' dilution refrigerators
  as the engineering of approaching it.

## Cross-References

- **[M1: Counting States](/course/m1-counting-states/)**: the
  multiplicities whose slope this is.
- **[F5: The Second Law](/course/f5-the-second-law/)**: the law the
  slope comparison restates.
- **[K1: Blackbody Radiation](/course/k1-blackbody-radiation/)**: the
  Planck counting the slope generalizes.
- **[M3: Partition Functions](/course/m3-partition-functions/)**: the
  counting machine that computes $S(E)$ in one integral.
