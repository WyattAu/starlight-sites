---
title: "F3: Kinetic Theory: Bridging Micro and Macro"
description: "Temperature is molecular motion made measurable: the wall-momentum derivation of the gas law, Maxwell's 1860 speed distribution, the rms speed that outruns sound, Loschmidt's 1876 paradox of irreversible laws, and Perrin's 1908 proof that atoms are real."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-f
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
    {"name": "Stage F", "url": "https://physics.wyattau.com/course/"},
    {"name": "F3: Kinetic Theory", "url": "https://physics.wyattau.com/course/f3-kinetic-theory/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is temperature, physically?
How fast is a nitrogen molecule moving in this room? Why did it take
until 1908 to prove atoms exist? Failure to answer is the signal to
read closely.

**The Defect.** The gas law of F2 is used with no account of what its
symbols *are*: pressure becomes a number, temperature a setting, and
the molecular reality underneath is skipped, so the student cannot say
why temperature is the same for all gases or why pressure pushes.
The deeper defect is historical: the kinetic picture was proposed
repeatedly (Bernoulli in 1738) and dismissed for over a century,
because "atoms" were speculation and the macroscopic laws were
measured facts; the bridge between them needed statistics, and
statistics needed believers.

**The One-Line Reveal.** Pressure is molecular momentum delivered to
walls per second, and matching that expression to $PV = nRT$ forces
$\tfrac{1}{2}m\langle v^2 \rangle = \tfrac{3}{2}kT$: temperature *is*
the mean kinetic energy per molecule, and the gas law stops being an
empirical formula and becomes a theorem about bouncing points.

**History.** Daniel Bernoulli sketched the bouncing-molecule picture
in *Hydrodynamica* (1738); John Herapath developed a version in 1820
with a numerical slip, and John James Waterstone's 1845 memoir was
rejected by the Royal Society as "nothing but nonsense," sitting
unread until Lord Rayleigh dug it out in 1891. Rudolf Clausius's 1857
paper made the model respectable and introduced the mean free path;
James Clerk Maxwell's 1860 paper derived the speed distribution that
still carries his name, the first statistical law in physics; Ludwig
Boltzmann's 1872 H-theorem proved the distribution's irreversibility
from reversible mechanics, and Josef Loschmidt's 1876 objection
("how can reversibility produce irreversibility?") opened the door
F5 walks through. The endgame was microscopic: Jean Perrin's 1908
experiments on Brownian motion measured Avogadro's number directly,
closing the atom debate and taking the 1926 Nobel.

## 1. Pressure from Bouncing

A molecule of mass $m$ at speed $v_x$ hits a wall and reverses,
delivering $2mv_x$ of momentum. Sum over all molecules in a box and
average over directions ($\langle v_x^2\rangle = \tfrac{1}{3}
\langle v^2\rangle$ by symmetry), and the wall pressure is

$$
P = \tfrac{1}{3}\frac{N}{V}m\langle v^2\rangle
$$

Matching F2's empirical law $PV = NkT$ term by term:

$$
\tfrac{1}{2}m\langle v^2\rangle = \tfrac{3}{2}kT
$$

with $k = R/N_A = 1.381\times10^{-23}\,\text{J/K}$ the Boltzmann
constant. Temperature is now a mechanical quantity: mean kinetic
energy per molecule, three degrees of freedom sharing $\tfrac{1}{2}kT$
each (equipartition). The universality of $R$, which F2 found
puzzling, becomes obvious: any collection of freely moving points,
whatever their mass, carries kinetic energy proportional to $T$,
and the mass-dependence lives in the speed instead.

## 2. How Fast, and Why Faster Than Sound

The root-mean-square speed is

$$
v_\text{rms} = \sqrt{\frac{3RT}{M}}
$$

For nitrogen ($M = 0.028\,\text{kg/mol}$) at $300\,\text{K}$:
$v_\text{rms} \approx 517\,\text{m/s}$, faster than sound's
$343\,\text{m/s}$ and comparable to a rifle bullet. The speeds are
not uniform: Maxwell's distribution,

$$
f(v) = 4\pi \left(\frac{m}{2\pi kT}\right)^{3/2} v^2
e^{-mv^2/2kT}
$$

has a most-probable speed below the mean below the rms, a long tail
toward the fast side, and it is why evaporation cools (the tail's
fastest molecules escape first) and why sound travels slower than
the molecules carrying it: a sound wave is a *pattern* moving through
a swarm, and its speed is set by the medium's stiffness and inertia,
not by the swarm's raw pace.

## 3. Mean Free Path: Why Gases Feel Continuous

Between collisions a molecule travels freely; at atmospheric pressure
the mean free path is about $68\,\text{nm}$, roughly a thousand
molecular diameters, with collision rates near a billion per second.
That gap between step size and scale is why air flows like a
continuous fluid (E6, E7) while remaining mostly empty space: the
molecules occupy about a thousandth of the volume, and the "gas" is
almost entirely nothing, made continuous by speed and collision
statistics. Evacuate to $10^{-6}\,\text{Pa}$ and the mean free path
grows to tens of metres, at which point the fluid picture fails:
vacuum systems, electron microscopes, and satellites live in that
regime.

**Ponder (attempt the resistance).** Kinetic theory was proposed in
1738 and accepted around 1860. Attempt to reconstruct the case
against it: what evidence was missing, what rival theory explained
the same laws, and what finally settled the matter?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Against: no atom had ever been seen, weighed, or counted, and the
caloric theory explained the same gas laws with a pressure-bearing
fluid, so the kinetic picture was machinery without evidence. The
settlement came in pieces: Maxwell's 1860 distribution made testable
predictions (viscosity independent of density, confirmed 1866),
Boltzmann's statistics linked entropy to molecule-counting, and
Perrin's 1908 Brownian motion experiments counted Avogadro's number
from grains' random walks, making the molecular swarm visible through
its noise. The lesson is A1's again: a model wins when its hidden
machinery makes a new prediction, not when it explains the known
laws.

</div>
</details>

**Ponder (attempt Loschmidt's paradox).** Boltzmann's H-theorem
derives that a gas settles toward Maxwell's distribution, never
spontaneously un-settling. But the underlying mechanics is
reversible: reverse every velocity and the film runs backward.
Attempt the paradox: where did irreversibility enter, and what does
the answer demand about probability?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Boltzmann's answer: the H-theorem uses the assumption that molecular
velocities are uncorrelated at collision, a probabilistic postulate
no reversible mechanics contains. With it, overwhelmingly more
microstates correspond to the mixed, equilibrated distribution than
to any sorted one, so a system *typical* of its energy wanders into
equilibrium and stays: irreversibility is not in the laws but in the
counting. Reversed-velocity states exist but are astronomically
atypical, and Poincaré recurrence times for a mole of gas exceed the
age of the universe by hundreds of orders of magnitude. The answer
demands probability as physics, the move that built F5's entropy and
M-stage statistical mechanics, and it is why the second law is
called statistical rather than mechanical.

</div>
</details>

:::note[Quick check]

1. (E) Compute $v_\text{rms}$ for oxygen ($M = 0.032\,\text{kg/mol}$) at
   $300\,\text{K}$, and the corresponding temperature the same speed
   would need for hydrogen ($M = 0.002$).
2. (E) Derive $\langle v_x^2\rangle = \tfrac{1}{3}\langle v^2\rangle$
   from isotropy, and state why the argument fails for a gas with a
   drift wind.
3. (M) Compute the mean kinetic energy of a molecule at $300\,\text{K}$,
   and the total thermal energy of a mole of monatomic gas.
4. (M) Maxwell's distribution: state the ordering of $v_p$, $\bar v$,
   $v_\text{rms}$, and why the tail is the interesting part for
   evaporation.
5. (M) Trap: "temperature is how fast the molecules move." Decide what is
   right, what is incomplete, and what happens to each half of the
   sentence for a mixture of light and heavy gases.
6. (M) Air's mean free path at STP is $68\,\text{nm}$. Compute it at
   $100\,\text{kPa}$ lower pressure, and decide when the fluid
   picture fails for a laboratory apparatus.
7. (H) State what Perrin measured in 1908 and why Brownian motion could
   not be explained without molecules.
8. (H) Synthesise with F2 and E2: the kinetic picture derives $R$ rather
   than measuring it. Decide what the derivation's probabilistic
   input was, and what a low-Q gas of collisions does to sound.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $v_\text{rms} = \sqrt{3 \times 8.314 \times 300/0.032} \approx
484\,\text{m/s}$; hydrogen at the same speed needs
$T = Mv^2/3R = 0.002 \times 484^2/(3 \times 8.314) \approx
18.8\,\text{K}$: light molecules run fast at low temperature, which
is why hydrogen escapes planetary atmospheres first.
**2.** Isotropy gives the three directions equal shares, summing to
$\langle v^2\rangle$; with a drift, add the bulk velocity separately
and the thermal part keeps the isotropic split: temperature measures
the *random* part, which is why a fan does not heat the room it
stirs.
**3.** $\tfrac{3}{2}kT = \tfrac{3}{2}(1.381\times10^{-23})(300)
\approx 6.2\times10^{-21}\,\text{J}$ per molecule; a monatomic mole
carries $\tfrac{3}{2}RT \approx 3.7\,\text{kJ}$, the number that
becomes F4's internal energy.
**4.** $v_p < \bar v < v_\text{rms}$ (about $1 : 1.13 : 1.22$); the
tail matters because evaporation, chemical reactions, and
atmospheric escape all sample the extremes, so the distribution's
shape, not just its average, does physical work.
**5.** Right for an ideal monatomic gas: $T \propto \langle
mv^2\rangle$. Incomplete because it hides the mass: a mixture in
equilibrium has equal mean *energies*, so hydrogen moves faster than
nitrogen at the same temperature; "how fast" without "per mass"
predicts the wrong mixture. And the sentence fails at quantum cold,
where zero-point motion survives at $T = 0$.
**6.** Mean free path scales inversely with density:
$\lambda \propto 1/P$, so at $1\,\text{kPa}$ it grows to about
$6.8\,\mu\text{m}$, and at $10^{-3}\,\text{Pa}$ to metres; the fluid
picture fails when $\lambda$ approaches the apparatus size, the
regime of vacuum pumps and molecular beams.
**7.** Perrin measured the vertical distribution and displacement
statistics of resin grains in water, matching Einstein's 1905
prediction for random walks driven by molecular bombardment, and
extracted $N_A$; without discrete molecules the bombardment averages
to zero and grains would not jitter, so the jitter *was* the
molecules.
**8.** The derivation assumed collision-by-collision randomness
(statistical independence), the same assumption Loschmidt's paradox
pokes at; and a gas's collisions are near-elastic, so sound rides a
low-loss medium, which is why a trumpet carries across a field while
the same note dies in a soft-walled room.

</div>
</details>

:::

## Worked Example: The Room's Swarm

**Problem.** A $50\,\text{m}^3$ room holds air at $20^\circ\text{C}$,
$1\,\text{atm}$. Compute the number of molecules, the total thermal
kinetic energy (air is nearly diatomic, $\tfrac{5}{2}kT$ per
molecule), and the speed a single molecule would need to carry it
all.

**Solution.** Moles: $n = PV/RT = 101325 \times 50/(8.314 \times
293) \approx 2081\,\text{mol}$, so $N \approx 1.25\times10^{27}$
molecules. Thermal energy:

$$
E = \tfrac{5}{2}NkT = \tfrac{5}{2} \times 1.25\times10^{27} \times
1.381\times10^{-23} \times 293 \approx 12.7\,\text{MJ}
$$

One molecule carrying it all would need
$v = \sqrt{2E/m}$ with $m = 4.8\times10^{-26}\,\text{kg}$:
$v \approx \sqrt{2 \times 12.7\times10^6/4.8\times10^{-26}} \approx
2.3\times10^{16}\,\text{m/s}$, eight orders of magnitude past light
speed. The arithmetic is the demonstration: no molecule carries the
room's heat; seven billion trillion trillion of them each carry
about $10^{-20}\,\text{J}$, and the macroscopic quantity is the
*sum*, which is why thermodynamics works with averages and why F5's
entropy, which counts configurations, is the natural language of
heat. $\blacksquare$

## Common Pitfalls

- **Saying temperature is speed.** It is mean kinetic *energy*: light
  and heavy molecules share the energy and differ in speed, and the
  distinction is the difference between a thermometer and a
  speedometer.
- **Forgetting the drift.** Temperature measures random motion; add a
  wind or a jet and the bulk velocity is separate bookkeeping, not
  heat.
- **Treating the Maxwell distribution as a minor correction.** The
  tail runs evaporation, chemistry, and atmospheric escape; averages
  alone miss the processes that live at the extremes.
- **Reading the second law as mechanics.** Loschmidt's paradox shows
  it cannot be: the arrow of time enters through probability and
  counting, the pivot F5 turns.

## Cross-References

- **[F2: The Ideal Gas](/course/f2-the-ideal-gas/)**: the empirical
  law this chapter derives.
- **[F4: The First Law](/course/f4-the-first-law/)**: the internal
  energy whose molecular identity is $\tfrac{1}{2}m\langle v^2\rangle$.
- **[F5: The Second Law](/course/f5-the-second-law/)**: the
  irreversibility Loschmidt's paradox demands.
- **[Stage M: Statistical Mechanics](/hub/)**: the full machinery
  behind equipartition and the Maxwell distribution.
