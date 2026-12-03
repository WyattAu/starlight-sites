---
title: "F5: The Second Law: Entropy and the Arrow of Time"
description: "Carnot's 1824 insight built on the wrong theory and survived it: entropy from Clausius and Boltzmann's tombstone formula, Maxwell's demon and the price of information, the cooling cup's bookkeeping, and why the arrow of time is statistical rather than mechanical."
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
    {"name": "F5: The Second Law", "url": "https://physics.wyattau.com/course/f5-the-second-law/"}
  ]
}
</script>

**Recall prompts.** Before reading: why does heat flow from hot to
cold and never the reverse? Can entropy decrease anywhere? What is
"the arrow of time" and what makes it point? Failure to answer is the
signal to read closely.

**The Defect.** The second law is taught as a slogan, "entropy always
increases," with entropy left as a word. Three defects follow. The
slogan's domain, *isolated* systems, is dropped, so refrigerators look
like violations. Entropy as "disorder" imports a pop cliché that fails
on real cases (crystals, protein folding, oil droplets). And the law's
deepest claim, that it is *statistical* rather than mechanical, is
omitted, so students never meet the question that made Boltzmann's
life hard: how does irreversibility emerge from reversible laws?

**The One-Line Reveal.** Entropy counts microstates, $S = k\ln W$:
isolated systems evolve toward the macrostate with the most
microstates, never reliably away from it, and that one-sidedness, not
any force, is the arrow of time.

**History.** Sadi Carnot published *Réflexions sur la puissance
motrice du feu* in 1824, sixteen years before the first law, and his
efficiency bound was derived using the caloric theory: the insight
survived the physics it was built on, a rare trophy. Rudolf Clausius
put the law on its modern footing in 1850 and coined *entropy* in
1865, deliberately mixing energy's root with the Greek for
transformation; his formulation, "heat does not spontaneously flow
from cold to hot," is the law's cleanest sentence. Maxwell imagined
his demon in 1867, a molecular gatekeeper that seemed to cheat the
law. Ludwig Boltzmann gave entropy its meaning in 1877, $S = k\ln W$,
the formula carved on his Vienna gravestone after his 1906 suicide;
Loschmidt's 1876 reversibility objection had made his case hard, and
the fight with Ernst Mach's positivism made it harder. The demon's
settlement came from Landauer's 1961 principle: erasing information
costs $kT\ln 2$ per bit, so the demon's memory is where the entropy
bill lands.

## 1. The Law's Two Faces

**Clausius's statement:** no process's sole result is heat flowing
from a colder body to a hotter one. **Kelvin's statement:** no cycle's
sole result is converting heat entirely into work. They are
equivalent, and both are consequences of one statistical fact: heat
flows to cold because the combined macrostate of a hot body and a
cold body has *fewer* microstates than the mixed state, so the mixed
state is where the system goes. The quantitative law:

$$
\Delta S = \int \frac{\delta Q_\text{rev}}{T}, \qquad
S = k\ln W
$$

with $W$ the number of microstates consistent with the macrostate.
Entropy has units of $\text{J/K}$, and its molecular meaning is the
logarithm of the count.

## 2. What Increases, What May Decrease

The second law applies to **isolated** systems. Everything else is
bookkeeping across a boundary: a refrigerator decreases the entropy
of its interior by pumping heat outward, and the heat it dumps plus
the work it consumes more than compensates. The "disorder" cliché
fails precisely here: crystallisation, freezing, and protein folding
all decrease entropy locally while the surroundings' gains exceed the
loss. The honest statement is about totals, and computing totals is
where the physics lives. Consider a cup cooling: the water loses
entropy, the room gains more, and the sum rises, always, by exactly
the mechanism Loschmidt's paradox demanded: the final state
corresponds to vastly more molecular arrangements.

**Ponder (attempt the demon).** A demon at a tiny gate sorts fast
molecules to one side and slow ones to the other, building a
temperature difference without work. Attempt the violation, then
attempt its audit: what does the demon *do*, and where does the
entropy bill arrive?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The demon must *measure* each molecule's speed, store the verdict,
and open or close the gate: measurement and memory are physical acts.
Finite memory fills, and erasing it is the irreversible step:
Landauer's principle prices erasure at $kT\ln 2$ per bit dissipated
as heat, and the demon's erasures generate at least as much entropy
as its sorting removes. Smoluchowski saw the fluctuation problem in
1912 (the demon itself is jostled by thermal noise); Bennett's 1982
analysis fixed the memory account. The second law survives because
*information is physical*: the demon is a refrigerator whose
compressor is its memory.

</div>
</details>

**Ponder (attempt the tombstone).** A shuffled deck of cards is
sorted or not; a gas is mixed or not. Attempt to apply $S = k\ln W$
to two boxes of gas, one vacuum and one full, connected by an opened
tap: compute which macrostate wins and by what margin, and decide
why the gas never re-becomes "all in one box."

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

With $N$ molecules and two boxes, the "all in the left box" state has
exactly $1$ arrangement; the evenly split state has
$\binom{N}{N/2}$ arrangements, roughly $2^N/N$ for large $N$. For a
mole, $W_\text{even}/W_\text{all} \sim 2^{N_A}$, and
$k\ln(2^{N_A}) = N_A k\ln 2 \approx 5.8\,\text{J/K}$ of entropy
favour the spread state: free expansion's entropy gain. The gas never
returns because no physical process favours a single arrangement
among $2^{N_A}$: the probability, at one shuffle per molecular
collision, would be $1$ in $10^{10^{23}}$, a number that dwarfs the
age of the universe squared. Not impossible; unbeatable, which is
what "statistical law" means.

</div>
</details>

:::note[Quick check]

1. (E) Compute the entropy change when $1\,\text{kg}$ of ice melts at
   $0^\circ\text{C}$ ($L = 334\,\text{kJ/kg}$), and state why the
   answer is exact despite ice being a solid.
2. (E) A cup of $0.30\,\text{kg}$ water cools from $95^\circ\text{C}$ to
   $25^\circ\text{C}$ in a room at $25^\circ\text{C}$. Compute the
   water's $\Delta S$, the room's, and the total.
3. (M) State the Clausius and Kelvin forms, and show why violating one
   violates the other.
4. (M) Compute the entropy gained when a mole of ideal gas doubles its
   volume freely, and decide where the "heat" came from.
5. (M) Trap: "entropy is disorder, so crystals forming must violate the
   second law." Decide the two errors.
6. (M) Landauer's principle: compute the minimum energy to erase one bit
   at room temperature, and decide why present-day chips dissipate
   millions of times more per operation.
7. (H) A heat pump moves $5\,\text{kJ}$ from $5^\circ\text{C}$ outdoors
   into $20^\circ\text{C}$ indoors. Compute the entropy change of
   (a) the transfer if done reversibly and (b) the total including
   the compressor's $1\,\text{kJ}$ of work dumped indoors.
8. (H) Synthesise with C5 and F3: the Earth receives low-entropy sunlight
   and radiates high-entropy infrared. Decide why life's local
   ordering is no violation, and which conservation/inequality laws
   the biosphere's ledger uses.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Delta S = mL/T = 334000/273.15 \approx 1223\,\text{J/K}$;
exact because the phase change is isothermal, so the integral's
$1/T$ is constant: the cleanest case in the chapter. The tempting shortcut is reconciling a heat engine's waste heat as an engineering flaw; the error is that the Kelvin statement forbids full conversion, and entropy bookkeeping makes complete conversion impossible, not merely hard.
**2.** Water: $\Delta S = mc\ln(T_2/T_1) = 0.30 \times 4186 \times
\ln(298/368) = 1256 \times (-0.2113) \approx -265\,\text{J/K}$. Room:
the same energy enters at $298\,\text{K}$: $Q/T = 0.30 \times 4186
\times 70/298 \approx 295\,\text{J/K}$. Total: $+30\,\text{J/K}$,
positive, the arrow of time in a coffee cup. **3.** Clausius: no
process's sole result is heat from cold to hot. Kelvin: no cycle's
sole result is heat entirely into work. A Kelvin violation (one
reservoir, full conversion) could drive a refrigerator that violates
Clausius with its output: the two statements fail together.
**4.** $\Delta S = nR\ln 2 \approx 5.8\,\text{J/K}$; no heat entered
(free expansion, $Q = 0$): the entropy rose because the *state
count* rose, which is why the definition needs reversible heat only
as a measuring device, not as the mechanism. **5.** Error one: the
law governs isolated totals, and crystallisation dumps latent heat
into surroundings whose entropy rises more. Error two: "disorder" is
a metaphor, and the honest quantity counts microstates; a crystal's
ordered lattice can be the largest-count macrostate at its
temperature, which is why proteins fold and salts solidify without
appeals.
**6.** $E = kT\ln 2 = 1.381\times10^{-23} \times 300 \times 0.693
\approx 2.9\times10^{-21}\,\text{J}$ per bit; a modern CMOS gate
switching spends femtojoules to attojoules, thousands to millions of
times the Landauer floor, because the floor is a *minimum* and
engineering overheads dominate.
**7.** (a) Reversible transfer: $5000/293 - 5000/278 = 17.06 -
17.99 = -0.92\,\text{J/K}$, slightly negative, which is the
violation a reversible heat pump from cold to hot would commit;
real pumps dump compressor work indoors. (b) With $1\,\text{kJ}$ of
work also delivered indoors: $6000/293 - 5000/278 = 20.48 - 17.99 =
+2.5\,\text{J/K}$: the compressor's wage pays the second law, which
is why heat pumps need input work and cannot run on their own
temperature difference.
**8.** The biosphere is not isolated: it sits between a hot photon
source and a cold radiative sink, so its local decreases are paid
for by the sunlight-to-infrared entropy export, roughly $10^{14}\,\text{W}$
of throughput. The ledger uses C5's angular momentum-free energy
accounting, F4's first law for the balances, and F5's second law for
the direction: no conservation law forbids order, only isolation
does.

</div>
</details>

:::

## Worked Example: The Cooling Cup

**Problem.** $0.25\,\text{kg}$ of coffee (treat as water,
$c = 4186\,\text{J/(kg}\,\text{K)}$) cools from $85^\circ\text{C}$ to
room temperature, $22^\circ\text{C}$. Compute the coffee's entropy
change, the room's, and the total, and decide where the arrow of
time lives in the arithmetic.

**Solution.** The coffee's entropy change:

$$
\Delta S_\text{coffee} = mc\ln\frac{T_2}{T_1} = 0.25 \times 4186
\times \ln\frac{295.15}{358.15} = 1046.5 \times (-0.1943)
\approx -203\,\text{J/K}
$$

The same heat energy, $Q = mc\Delta T = 0.25 \times 4186 \times 63
\approx 65.9\,\text{kJ}$, enters the room at $295\,\text{K}$:

$$
\Delta S_\text{room} = \frac{Q}{T_\text{room}} = \frac{65930}{295.15}
\approx +223\,\text{J/K}
$$

The room's gain exceeds the coffee's loss by $21\,\text{J/K}$: the
total rises, always. The arrow of time is not in either term alone;
it is in the inequality between them. A cup that warmed itself back
up would need the room's thermal energy to sort itself into the
cup's direction, and $S = k\ln W$ prices that sorting at a number of
microstates so large the universe cannot afford it: the coffee
cools, the room warms, and nothing in Newton's laws, all reversible,
forced the direction. $\blacksquare$

## Common Pitfalls

- **Dropping "isolated."** Every refrigerator, heat pump, and living
  cell decreases its own entropy; the law's content is that the
  surroundings' increase exceeds the local decrease.
- **Using "disorder" as a definition.** The count of microstates is
  the definition; disorder is a rough translation that fails for
  crystals, folded proteins, and phase separations.
- **Expecting entropy to forbid local decrease.** It forbids *net*
  decrease in isolation, a weaker and stranger statement than the
  pop version, and a much more useful one.
- **Reading the arrow of time as a force.** Nothing pushes the future;
  the future is the direction where more microstates lie, and the
  laws are symmetric while the statistics are not.

## Cross-References

- **[F4: The First Law](/course/f4-the-first-law/)**: the ledger the
  second law constrains.
- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: Loschmidt's
  paradox, answered by this chapter's statistics.
- **[F6: Heat Engines](/course/f6-heat-engines/)**: Carnot's bound,
  the law's engineering face.
- **[Stage M: Statistical Mechanics](/hub/)**: $S = k\ln W$ generalised
  to the full machinery Boltzmann built.
