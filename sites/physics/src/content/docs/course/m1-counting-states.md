---
title: "M1: Counting States: Microstates and Multiplicity"
description: "Boltzmann's 1877 combinatorics that founded statistical mechanics: microstates versus macrostates, the binomial peak that makes the even split inevitable, fluctuations that scale as root-N, and the fundamental postulate everything rests on."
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
    {"name": "M1: Counting States", "url": "https://physics.wyattau.com/course/m1-counting-states/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is the difference between a
microstate and a macrostate? Why does a shuffled deck never unshuffle?
How big must a system be before fluctuations vanish? Failure to
answer is the signal to read closely.

**The Defect.** Thermodynamics describes; it does not explain. The
second law's "entropy increases" was a law without a mechanism, and
the mechanism is arithmetic: count the microscopic arrangements
consistent with each macroscopic description, and the biggest count
wins. The defect is that the counting is skipped, so entropy stays
abstract and the resolution of F5's paradoxes (why irreversibility,
why fluctuations, why the arrow) stays hidden.

**The One-Line Reveal.** A macrostate is a summary; a microstate is a
complete arrangement, and the multiplicity (the number of
microstates per macrostate) is astronomically larger for the
mixed, spread, thermal states: systems wander to the biggest
count, and irreversibility is that wandering seen from outside.

**History.** Ludwig Boltzmann founded the discipline in 1877 with
"On the Relation of the Second Law of the Mechanical Theory of Heat
to Probability Theory," proposing that entropy measures the number
of microscopic arrangements, $\ln \Omega$, and spending the rest of
his career defending it against Ernst Mach's positivism ("see atoms?
you never will"), Wilhelm Ostwald's energetics, and Josef
Loschmidt's reversibility objection (F5's paradox). The 1898
*Vorlesungen über Gastheorie* laid the formal base; Boltzmann died
in 1906, two years before Perrin's Brownian motion measurements
made his atoms real and took the 1926 Nobel for the vindication.
The constant $k$ in $S = k\ln\Omega$ was named for him, and the
formula is carved on his Vienna gravestone, the epitaph of a man
who won his fight after he left it.

## 1. Macrostates, Microstates, and the Fundamental Postulate

A **macrostate** is what you measure (pressure, temperature, "50
heads"); a **microstate** is one complete arrangement (which
particle is where, with what energy). Each macrostate contains a
multiplicity $\Omega$ of microstates, and the **fundamental
postulate** of statistical mechanics assigns *equal probability to
every accessible microstate*: no arrangement is preferred. The
consequences follow immediately. Probabilities of macrostates
proportional to their multiplicities; the largest-multiplicity
macrostate dominates at large $N$; and entropy (F5's $S = k\ln
\Omega$) is the log of the count. For $N$ coins, the all-heads
macrostate has $\Omega = 1$; the even split has $\Omega =
\binom{N}{N/2} \approx 2^N\sqrt{2/(\pi N)}$, and at $N = 100$ the
even split's probability is about $8\%$ against all-heads'
$10^{-30}$: the largest count wins by construction, and the win is
overwhelming precisely when systems are large.

## 2. Fluctuations, and When Statistics Is Visible

The peak's *width* scales as $\sqrt{N}$: relative fluctuations in
density or energy go as $1/\sqrt{N}$, so a mole's fluctuations are
one part in $10^{12}$ (invisible), while a pollen grain's Brownian
jitter (F3, Perrin) is plainly visible because $N$ is small. This
is the discipline's boundary line: statistical mechanics becomes
thermodynamics exactly when systems are big, and visible
fluctuations are the signature of small systems, the regime where
Brownian motion, shot noise, and quantum measurement live.

**Ponder (attempt the peak).** Attempt the multiplicity calculation
for $20$ coins: how many microstates favour the $10$-$10$ split,
what probability does that macrostate carry, and how far below it
sits the $15$-$5$ split? Then attempt $100$ coins, and state what
happens to the peak's dominance as $N$ grows.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$20$ coins: total microstates $2^{20} = 1{,}048{,}576$; the
$10$-$10$ macrostate holds $\binom{20}{10} = 184{,}756$ of them,
probability $17.6\%$; the $15$-$5$ macrostate holds $\binom{20}{5}
= 15{,}504$, probability $1.5\%$: ten times rarer, twelvefold less
likely. At $100$ coins: even split holds $\binom{100}{50} \approx
10^{29}$ of $2^{100} \approx 10^{30}$ microstates, probability
$\approx 8\%$, while all-heads is $10^{-30}$: the peak dominates
not because other states are impossible but because its count is
astronomically larger, and the ratio grows with every coin added.
Dominance is a large-$N$ phenomenon, which is why a single grain
jitters and a lake does not.

</div>
</details>

**Ponder (attempt the boundary).** Attempt to decide when statistical
fluctuations matter: compute the relative density fluctuation
($1/\sqrt{N}$) for a mole of gas, a micron-sized droplet, and a
pollen grain's air pocket, and state where thermodynamics' smooth
laws break into visible noise.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A mole: $1/\sqrt{6\times10^{23}} \approx 4\times10^{-12}$, utterly
smooth. A micron droplet ($\sim 10^{13}$ molecules): $3\times
10^{-7}$, tiny but measurable in scattered light. A pollen grain's
air pocket ($\sim 10^4$ molecules): $1\%$, plainly visible as
jitter, Perrin's microscope subject. Thermodynamics' smooth laws
are large-$N$ statements; the noise floor rises as systems shrink,
which is why nanofluidics, small-channel electronics, and every
single-molecule experiment live in the noisy regime and why
thermodynamics' textbooks quietly assume you never look too
closely.

</div>
</details>

:::note[Quick check]

1. (E) Define microstate, macrostate, and multiplicity, with one
   example each for a gas in a box.
2. (E) Compute the number of microstates of $10$ distinguishable coins,
   and the multiplicity of the $5$-$5$ split.
3. (M) State the fundamental postulate, and what it makes equally
   likely.
4. (M) Compute the entropy change of F5's free expansion ($1$ mole into
   doubled volume) from the multiplicity ratio, and compare with
   the answer there.
5. (M) Trap: "the most probable macrostate is the only state the system
   can be in." Decide what large $N$ actually guarantees, and what
   fluctuations do to the claim.
6. (M) Compute the relative energy fluctuation of a system of $10^{18}$
   particles, and state the experimental regime it describes.
7. (H) Decide why irreversibility strengthens with system size, from
   the multiplicity ratio's scaling.
8. (H) Synthesise with F5 and C5: state what M1's counting supplies
   that F5's thermodynamic entropy lacked, and which conservation
   law the wandering respects while it explores.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Microstate: every molecule's position and momentum listed
(the complete specification). Macrostate: "pressure $P$,
temperature $T$" (the summary). Multiplicity: the number of
microstates consistent with the summary, e.g. $\binom{N}{N/2}$
for the even split.
**2.** $2^{10} = 1024$ microstates; $\binom{10}{5} = 252$ for the
even split, probability $24.6\%$: visible but not overwhelming at
$N = 10$, which is why small systems fluctuate and casinos stay in
business at large $N$.
**3.** Every accessible microstate of an isolated system has equal
probability: the postulate that turns counting into prediction,
with "accessible" meaning consistent with total energy and
particle number.
**4.** Each molecule doubles its available volume, so
$\Omega' = 2^N \Omega$, and $\Delta S = k\ln 2^N = Nk\ln 2 =
8.314 \times \ln 2 \approx 5.8\,\text{J/K}$ per mole: matching F5's
$nR\ln 2$ exactly, the counting and the thermodynamics agreeing to
the decimal.
**5.** Large $N$ makes the peak's *probability* approach one as a
practical matter, not a certainty: fluctuations of relative size
$1/\sqrt{N}$ persist forever, and Poincaré recurrence (F5) still
exists at absurd timescales. The guarantee is statistical, and
stating it otherwise is the trap.
**6.** $1/\sqrt{10^{18}} = 10^{-9}$: parts per billion, the regime
of precision shot-noise measurements and gravitational-wave
detectors, where thermodynamics' smoothness is still perfect but
the noise floor is the experiment.
**7.** The multiplicity ratio between mixed and unmixed macrostates
grows as $2^N$: the probability of spontaneous unmixing falls as
$2^{-N}$, so doubling the system doubles the exponent and halves
the chance's log again: irreversibility is a size amplifier.
**8.** The counting supplies entropy's *mechanism* (F5 had the
law, M1 has the why: more arrangements win), and the wandering
respects energy conservation throughout: every explored microstate
has the same total energy, and C5's angular momentum conserved
alongside: statistics inside a fixed energy shell.

</div>
</details>

:::

## Worked Example: The Two-State Solid

**Problem.** A model solid has $100$ distinguishable sites, each
holding energy $0$ or $\varepsilon$. Compute the multiplicity of
the macrostate with exactly $50$ excitations, the total number of
microstates, the entropy of the $50$-$50$ state, and the probability
of finding $70$ excitations instead.

**Solution.** Multiplicity of the $50$-excitation macrostate:

$$
\Omega(50) = \binom{100}{50} \approx 1.01\times10^{29}
$$

Total microstates: $2^{100} \approx 1.27\times10^{30}$, so the
$50$-$50$ macrostate carries about $8\%$ of the probability. Its
entropy:

$$
S = k\ln\Omega = 1.381\times10^{-23} \times \ln(1.01\times10^{29})
\approx 9.2\times10^{-22}\,\text{J/K}
$$

The $70$-excitation macrostate holds $\binom{100}{70} \approx 2.9
\times10^{25}$ microstates, probability about $2.3\times10^{-5}$:
four thousand times rarer than the peak. The model is statistical
mechanics' first exercise because the entropy is *computable* from
counting, the most probable energy distribution emerges from pure
arithmetic, and temperature (M2's arrival) will be read off the
slope of $S$ against energy: the discipline's whole machinery in
one hundred sites. $\blacksquare$

## Common Pitfalls

- **Confusing the two states' levels.** Microstates are complete
  arrangements; macrostates are summaries, and the multiplicity is
  a property of the summary, not of any single arrangement.
- **Reading the most probable macrostate as mandatory.** Large $N$
  makes other macrostates rare, never impossible; fluctuation theorems
  exist precisely because small systems visit rare states.
- **Forgetting distinguishability.** Coin flips distinguish sites;
  quantum particles of the same species do not (L2's statistics),
  and M4's Bose and Fermi counting changes the arithmetic.
- **Dropping the postulate.** Equal a priori probability is the
  discipline's axiom; everything downstream (M2's temperature, M3's
  partition function) inherits it, and its justification is the
  ergodic hypothesis's hard problem.

## Cross-References

- **[F5: The Second Law](/course/f5-the-second-law/)**: the law whose
  mechanism this counting supplies.
- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: the molecular
  reality whose arrangements are counted.
- **[M2: Boltzmann's Entropy](/course/m2-boltzmanns-entropy-and-temperature/)**:
  the temperature read from the counting's slope.
- **[M4: Quantum Statistics](/course/m4-quantum-statistics/)**: the
  counting redone for indistinguishable particles.
