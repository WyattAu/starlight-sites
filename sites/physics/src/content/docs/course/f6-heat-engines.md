---
title: "F6: Heat Engines and Carnot's Bound"
description: "The engine that tamed fire: Carnot's 1824 bound derived before the first law existed, the reversible cycle that no engine can beat, why heat pumps beat resistance heating, and the arithmetic that caps every power plant on Earth."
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
    {"name": "F6: Heat Engines", "url": "https://physics.wyattau.com/course/f6-heat-engines/"}
  ]
}
</script>

**Recall prompts.** Before reading: why can no engine convert heat
entirely into work? What does an engine *have* to do with its waste
heat? Can a machine move heat uphill for free? Failure to answer is
the signal to read closely.

**The Defect.** Efficiency is taught as a definition, $\eta = W/Q_h$,
with Carnot's limit attached as a fact to memorise. The derivation
that makes the limit *inevitable* is skipped, so students cannot say
why reversibility maximises efficiency, why the limit depends only on
two temperatures, or why the fraction of the world's fuel that must
be dumped as low-grade heat is not an engineering failure but a law
of nature. The second defect is the reversed engine: the refrigerator
and the heat pump are the same cycle running backward, and the
arithmetic that makes a heat pump deliver three joules of heat per
joule of work is the same arithmetic that caps the power plant.

**The One-Line Reveal.** Any engine working between temperatures
$T_h$ and $T_c$ has efficiency at most $\eta = 1 - T_c/T_h$: the
bound is set by the *temperatures alone*, not by the fuel, the
materials, or the engineers, because waste heat is the entropy tax
that must be paid somewhere.

**History.** The Industrial Revolution ran ahead of its physics:
Thomas Newcomen's atmospheric engine (1712) drained mines with
roughly $0.5\%$ efficiency, and James Watt's separate condenser
(1769) quadrupled it by the simple insight of keeping the cylinder
hot and the condenser cold. Sadi Carnot, son of a revolutionary
minister and an artillery officer, published *Réflexions* in 1824
asking the question that engine builders had answered only by
practice: is there a limit to the motive power of heat, independent
of the working substance? His answer, the bound, was derived with
caloric theory and remained true when the theory fell. Robert
Stirling's hot-air engine (1816) predates Carnot's analysis; Rudolf
Diesel's 1893 patent chased the bound with compression ignition and
landed near $26\%$ in his era, above $50\%$ today. The modern
combined-cycle gas plant, gas turbine plus steam bottoming cycle,
reaches about $62\%$, the highest efficiency of any heat engine, and
it is still under Carnot's arithmetic.

## 1. The Engine Model and the Bound

An engine absorbs $Q_h$ from a hot reservoir at $T_h$, dumps $Q_c$
into a cold reservoir at $T_c$, and delivers $W = Q_h - Q_c$ per
cycle. Efficiency is $\eta = 1 - Q_c/Q_h$. The second law (F5)
requires the total entropy change per cycle to be non-negative:

$$
\frac{Q_c}{T_c} - \frac{Q_h}{T_h} \ge 0 \quad\Longrightarrow\quad
\frac{Q_c}{Q_h} \ge \frac{T_c}{T_h}
$$

$$
\eta \le 1 - \frac{T_c}{T_h}
$$

with equality for a **reversible** engine. The Carnot cycle achieves
the bound with two isotherms (heat exchange at the reservoirs'
temperatures) and two adiabats (no entropy generated), and no engine
between the same temperatures can beat it, because beating it would
run the second law backward. The bound is arithmetic on the two
temperatures: a plant burning fuel at $800\,\text{K}$ rejecting to
$300\,\text{K}$ tops out at $\eta = 1 - 300/800 = 62.5\%$, and the
$40\%$ real plants pay the rest in friction, turbulence, and
irreversible heat transfer.

## 2. The Reversed Engine: Refrigerators and Heat Pumps

Run the cycle backward and the machine absorbs $Q_c$ from the cold
side and delivers $Q_h$ to the hot side, at the cost of work $W$. Its
figures of merit are

$$
\text{COP}_\text{fridge} = \frac{Q_c}{W} \le \frac{T_c}{T_h - T_c},
\qquad
\text{COP}_\text{pump} = \frac{Q_h}{W} \le \frac{T_h}{T_h - T_c}
$$

A heat pump moving heat from a $5^\circ\text{C}$ garden into a
$20^\circ\text{C}$ house has a reversible COP of
$293/15 \approx 20$: twenty joules delivered per joule of work, in
principle, and three to four in practice, still far above the $1.0$
of a resistance heater, which turns work directly into heat. The
distinction is moving heat against making it, and the second law
prices exactly that.

**Ponder (attempt the bound).** Attempt to see why irreversibility
must lower an engine's efficiency: take a Carnot engine and degrade
one leg by letting heat flow through a finite temperature drop, then
account where the lost work went.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Let heat $Q_h$ drop from $T_h$ to a slightly cooler $T_h'$ before
entering the engine. The entropy generated in that drop is $Q_h(1/T_h'
- 1/T_h) > 0$, entropy the engine did not convert to work; the engine
itself now runs between $T_h'$ and $T_c$, with a lower bound. The
lost work is exactly $T_c$ times the entropy generated, $W_\text{lost}
= T_c\,\Delta S_\text{gen}$: the Gouy-Stodola theorem. Every
irreversibility, friction, finite-difference heat transfer, mixing,
has this price tag, and the bill is always payable only in waste heat
at $T_c$. That is why reversibility maximises efficiency: reversible
means $\Delta S_\text{gen} = 0$, the tax bill at zero.

</div>
</details>

**Ponder (attempt the heater).** Attempt to decide, from the second
law alone, whether a heater should convert electricity to heat
directly or run a heat pump, and at what outdoor temperature the
heat pump's advantage vanishes.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Direct resistance heating turns one joule of work into one joule of
heat at $T_h$: COP $= 1$. A reversible heat pump between $T_c$ and
$T_h$ turns one joule into $T_h/(T_h - T_c)$ joules. The advantage
vanishes as $T_c \to T_h$ (nothing to lift) and inverts never: the
COP exceeds $1$ whenever $T_c < T_h$, which is always. In practice
frost, compressor losses, and the Carnot gap drag real COPs from $20$
to about $3$, and the vanishing is economic rather than legal: when
the lift is small the capital cost dominates. The second law's
verdict: moving heat is always cheaper than making it, in
principle.

</div>
</details>

:::note[Quick check]

1. (E) An engine absorbs $900\,\text{J}$ at $600\,\text{K}$ and rejects
   $400\,\text{J}$ at $300\,\text{K}$. Compute its efficiency, its
   total entropy change, and whether it is possible.
2. (E) Compute the Carnot efficiency for a steam turbine with steam at
   $810\,\text{K}$ rejecting to $300\,\text{K}$, and compare with a
   real plant's $40\%$.
3. (M) State why the bound depends only on temperatures, in one sentence,
   and what quantity the temperatures price.
4. (M) A refrigerator holds $4^\circ\text{C}$ against a
   $25^\circ\text{C}$ kitchen. Compute the maximum COP, and the
   minimum work to remove $1\,\text{kJ}$.
5. (M) Trap: "a Carnot engine with $T_h = T_c$ still delivers work if
   the cycle is run very slowly." Decide the error.
6. (M) The Stirling engine's regenerator stores heat internally. Decide
   whether it can beat Carnot, and what its real efficiency limit
   is.
7. (H) A coal plant produces $1\,\text{GW}$ electric at $40\%$
   efficiency. Compute the heat rejected per second, and the river's
   temperature rise if cooled by $50\,\text{m}^3/\text{s}$ of water.
8. (H) Synthesise with F5 and F4: state where entropy is generated in an
   Otto cycle, what the exhaust's temperature says about the
   irreversible loss, and which law caps the plant that F4's
   processes run.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\eta = 500/900 \approx 55.6\%$; entropy change
$400/300 - 900/600 = 1.333 - 1.5 = -0.167\,\text{J/K}$ per cycle,
negative, so the engine is impossible: it would run the second law
backward. A reversible engine there absorbs at most $600\,\text{J}$
from the hot side for the same output. The tempting shortcut is computing efficiency from temperatures without checking reversibility; the error is that only the Carnot bound uses absolute temperatures, and irreversibility strictly lowers the ratio. **2.** $\eta = 1 - 300/810
\approx 63\%$; real plants convert about $40\%$, the gap spent on
turbine blade losses, boiler irreversibility, and condenser transfer,
all $T_c\Delta S_\text{gen}$ by the Gouy-Stodola accounting.
**3.** Because the bound is the entropy balance written in
temperatures: the reservoirs' entropy changes are $Q/T$, and
temperatures are the exchange rates of entropy with heat, the only
properties the law sees. **4.** $\text{COP}_\text{max} = T_c/(T_h -
T_c) = 277/21 \approx 13.2$; minimum work $1000/13.2 \approx
76\,\text{J}$ per kilojoule removed, against roughly $300\,\text{J}$
for a real unit. **5.** With $T_h = T_c$ the bound is $\eta = 0$:
there is no entropy gradient to spend, and slowness only reduces
irreversible losses, which cannot lift a zero. The error is reading
reversibility as a substitute for the temperature difference.
**6.** No: Carnot's bound is universal. The Stirling cycle with a
perfect regenerator *reaches* the bound (its heat exchange is
internal and reversible), which is its elegance; real regenerators
leak and mix, so Stirling engines run well below Carnot, chasing
bound they cannot cross. **7.** Input heat $1000/0.4 = 2.5\,\text{GW}$
thermal, rejection $1.5\,\text{GW}$; $\Delta T = 1.5\times10^9/
(50\times10^3 \times 4186) \approx 7.2\,\text{K}$, a river warmed
seven degrees, the thermal pollution that cooling towers exist to
avoid. **8.** Entropy is generated in combustion (fuel and air
mixing at high $T$), across the exhaust valve's pressure drop, and
in every heat transfer at a finite difference; the exhaust's
$700$-$900\,\text{K}$ temperature is the unconverted work, worth
$T_c\Delta S_\text{gen}$ exactly; and F6's engines run on F4's
processes capped by F5's inequality, with Carnot as the bridge
between them.

</div>
</details>

:::

## Worked Example: The Power Plant's Honest Ledger

**Problem.** A coal plant burns fuel releasing $2.4\,\text{GW}$
thermal, produces $960\,\text{MW}$ electric, and rejects the rest to
a cooling tower at $300\,\text{K}$. Steam enters the turbine at
$810\,\text{K}$. Compute the plant's efficiency, its Carnot bound,
the entropy generated per joule of fuel, and the revenue lost to
irreversibility.

**Solution.** Efficiency: $\eta = 960/2400 = 40\%$. The Carnot bound:

$$
\eta_\text{Carnot} = 1 - \frac{300}{810} = 62.96\%
$$

A reversible plant between those temperatures would produce
$0.6296 \times 2400 = 1511\,\text{MW}$, so $551\,\text{MW}$ of
potential work is destroyed. The entropy generated, per the
Gouy-Stodola accounting:

$$
\Delta S_\text{gen} = \frac{W_\text{lost}}{T_c} =
\frac{5.51\times10^8}{300} \approx 1.84\times10^6\,\text{J/K}
$$

per second: nearly two megajoules per kelvin flowing to waste, every
second, in boiler transfer drops, turbine blade friction, and the
exhaust stack. The numbers are why combined cycles stack a second
engine on the exhaust: the gas turbine's rejection at $800\,\text{K}$
is another engine's fuel, and stacking is the only legal way past
$40\%$, since no single cycle between $810$ and $300\,\text{K}$ can
exceed $63\%$ and $40\%$ is what honest irreversibility costs.
$\blacksquare$

## Common Pitfalls

- **Reading the bound as an engineering challenge.** $\eta \le 1 -
  T_c/T_h$ is not a target to out-engineer; it is the second law
  written as an efficiency, and beating it would run time backward.
- **Forgetting the absolute temperatures.** $\eta = 1 - T_c/T_h$
  needs kelvin: a $20^\circ\text{C}$ to $100^\circ\text{C}$ engine is
  not $1 - 20/100 = 80\%$ but $1 - 293/373 \approx 21\%$.
- **Calling heat pumps a violation.** They move heat and pay with
  work; the second law requires the payment, and the COP's ceiling is
  the same Carnot arithmetic.
- **Chasing the bound with the wrong lever.** Efficiency improves by
  raising $T_h$ (hotter materials, combined cycles) or lowering
  $T_c$ (bigger cooling towers, colder rivers), not by cleverer
  piston design inside the same two temperatures.

## Cross-References

- **[F4: The First Law](/course/f4-the-first-law/)**: the processes
  engines are assembled from.
- **[F5: The Second Law](/course/f5-the-second-law/)**: the
  inequality this chapter converts into engineering.
- **[F2: The Ideal Gas](/course/f2-the-ideal-gas/)**: the working
  substance of the Carnot and Stirling cycles.
- **[Stage L: Nuclei](/hub/)**: the nuclear steam supply whose
  thermodynamic tail this chapter's arithmetic caps.
