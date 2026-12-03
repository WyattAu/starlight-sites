---
title: "H6: DC Circuits: Kirchhoff's Laws"
description: "Ohm's mocked 1827 book, Kirchhoff's network rules published at twenty-one, and the two conservation statements behind every circuit: charge at the junctions, energy around the loops, plus the emf and internal resistance that no battery escapes."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-h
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
    {"name": "Stage H", "url": "https://physics.wyattau.com/course/"},
    {"name": "H6: DC Circuits", "url": "https://physics.wyattau.com/course/h6-dc-circuits/"}
  ]
}
</script>

**Recall prompts.** Before reading: does current get used up crossing
a resistor? What do Kirchhoff's two rules each conserve? Why does a
battery's voltage drop under load? Failure to answer is the signal
to read closely.

**The Defect.** Circuits are taught as formulas for series and
parallel, with the laws behind them compressed into gestures. The
deep defect is that circuit analysis *is* conservation, twice over:
Kirchhoff's junction rule is C1's charge conservation applied to a
node, and his loop rule is F4's energy ledger applied to a closed
path. Without that, students memorise rules that look arbitrary, and
the classic misreading survives unchallenged: current being "used up"
by resistors, when what is consumed is energy, never charge.

**The One-Line Reveal.** Charge conservation at every junction and
energy conservation around every loop generate every DC circuit
answer: $I = V/R$ is the wires' linear response law, and the two
Kirchhoff rules are the old conservation theorems wearing copper.

**History.** Georg Simon Ohm published *Die galvanische Kette,
mathematisch bearbeitet* in 1827, deriving the law from a
Fourier-style analogy between heat flow and current flow. The
reception was brutal: the German establishment called the work a web
of naked speculation, Ohm resigned his Cologne post in poverty, and
the law that now opens every electronics textbook spent a decade in
the cold until the Royal Society's 1841 Copley Medal vindicated it.
Gustav Kirchhoff formulated the network rules in 1845, at twenty-one,
while a student under Gauss and Weber in Göttingen, extending Ohm's
single loop to any web of wires; the same Kirchhoff later founded
spectral analysis with Bunsen, the subject of Stage L's atomic
footnote. James Joule's 1841 heating law, $P = I^2R$, closed the
electrical energy ledger and fed F4's equivalence measurements.

## 1. Ohm's Law, Resistance, and Power

For metallic conductors at fixed temperature, current responds
linearly to voltage:

$$
V = IR
$$

with resistance $R$ in ohms, a property of the sample. The material
version uses resistivity $\rho$:

$$
R = \rho\frac{L}{A}
$$

longer wires resist more, fatter ones less; copper's $\rho = 1.7
\times10^{-8}\,\Omega\,\text{m}$ makes a metre of $1\,\text{mm}^2$
wire about $17\,\text{m}\Omega$, invisible to a lamp and decisive to
a starter motor. Dissipated power has three equal forms:

$$
P = IV = I^2R = \frac{V^2}{R}
$$

and the $I^2R$ form is the transmission engineer's enemy: halve the
current for the same power and the wire losses drop by four, the
arithmetic that forced high-voltage grids and decided the AC
transmission wars.

## 2. Kirchhoff's Two Rules

**Junction rule:** the sum of currents entering a node equals the sum
leaving:

$$
\sum I_\text{in} = \sum I_\text{out}
$$

C1's charge conservation: charge cannot pool at a junction, because
repulsion forbids it.

**Loop rule:** the sum of potential differences around any closed
loop is zero:

$$
\sum \Delta V = 0
$$

F4's energy conservation: a charge returning to its start has
gained and lost exactly equal energy, with batteries raising the
potential and resistors lowering it. Between them the two rules
generate equations for every unknown in any network, and the
series-parallel formulas are their easiest corollaries (same current
adds resistances; same voltage adds conductances, so parallel
resistors divide as $1/R_\text{eq} = \sum 1/R_i$).

**Ponder (attempt Ohm's scandal).** Attempt to reconstruct why the
1827 establishment mocked a linear law that works: what was missing
from Ohm's derivation, what did the analogy to Fourier's heat flow
provide and fail to provide, and what made the law respectable?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Ohm's derivation borrowed Fourier's heat-flow mathematics, positing
current as a fluid driven down a "tension" gradient: the analogy
gave the form but no mechanism, and the establishment read a linear
law with no microscopic account as naked empiricism dressed as
theory. What vindicated it: Pouillet's and others' measurements
across many metals confirmed the proportionality, the electron
theory (F3's drift) eventually supplied the mechanism, and the
Copley Medal's 1841 award forced the German academy's climb-down.
The scandal's lesson is C3-to-F3's arc in miniature: a fitting
relation earns its law status when its mechanism is found, and
sneering at empiricism is a poor predictor of which laws survive.

</div>
</details>

**Ponder (attempt the two conservations).** Attempt to prove that
Kirchhoff's junction and loop rules are C1 and F4 restated: write
the charge crossing a junction in one second, and the energy of a
charge making one full circuit, and identify which conservation
each is.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Junction: charge in per second equals charge out per second, so
currents balance; if they did not, charge would accumulate at the
node, repelling itself until the flow re-balanced: C1's
conservation with electrostatics as the enforcer. Loop: a charge
round-trip nets zero energy change, so battery gains equal resistor
losses: F4's first law with potential as the bookkeeping. Circuit
analysis is therefore not new physics: it is the course's two
conservation laws applied to a geometry, which is why the rules
never fail and why circuit-solving is bookkeeping rather than
discovery.

</div>
</details>

:::note[Quick check]

1. (E) Compute the resistance of a $2.0\,\text{m}$ copper wire of
   $0.5\,\text{mm}^2$ cross-section, and the voltage drop at $10\,
   \text{A}$.
2. (E) A $1500\,\text{W}$ heater runs on $120\,\text{V}$. Compute its
   current and resistance, and the power at $90\,\text{V}$ (sagging
   grid).
3. (M) Three resistors $2\,\Omega$, $3\,\Omega$, $6\,\Omega$: compute the
   equivalent resistance in series and in parallel, and state which
   arrangement is smaller than the smallest element.
4. (M) State Kirchhoff's two rules and the conservation each restates.
5. (M) Trap: "current is used up as it passes through resistors, so the
   current after a resistor is smaller." Decide the error.
6. (M) A $12\,\text{V}$ battery with $0.5\,\Omega$ internal resistance
   drives $4\,\Omega$ and $6\,\Omega$ in parallel. Compute the
   external resistance, the current, and the terminal voltage.
7. (H) Decide why transmission grids raise voltage for long lines, from
   the three power formulas.
8. (H) Synthesise with F4 and C1: a battery lifts charge through its
   emf, the resistors burn it. State where the potential rises and
   falls in a loop, and which law governs each leg.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $R = 1.7\times10^{-8} \times 2.0/5\times10^{-7} = 0.068\,
\Omega$; drop $V = IR = 0.68\,\text{V}$: real, and why long extension
cords matter to power tools. The tempting shortcut is merging resistors before checking series versus parallel; the error is that topology decides, and combining across a junction erases the node the current actually splits at. **2.** $I = 1500/120 = 12.5\,\text{A}$,
$R = V/I = 9.6\,\Omega$; at $90\,\text{V}$ (resistance unchanged):
$P = 90^2/9.6 \approx 844\,\text{W}$, the $25\%$ voltage sag
costing $44\%$ of the heat, the $V^2$ bite. **3.** Series
$11\,\Omega$; parallel $1/R = 1/2 + 1/3 + 1/6 = 1$, so $1\,\Omega$:
parallel drops *below* the smallest element, the shortcut the
current can't resist. **4.** Junction rule: charge conservation
(C1). Loop rule: energy conservation (F4), with batteries raising
and resistors lowering potential. **5.** Charge never pools or
vanishes in a wire: the current is identical before and after a
resistor, and what the resistor consumes is *energy*, dropping the
potential while passing the flow. The "used-up current" is caloric's
ghost in copper's clothing. **6.** Parallel pair: $24/10 = 2.4\,
\Omega$; total circuit $2.9\,\Omega$; current $I = 12/2.9 \approx
4.1\,\text{A}$; terminal voltage $V = 12 - 4.1 \times 0.5 \approx
9.9\,\text{V}$: the battery eats a fifth of its own voltage feeding
its internal resistance, which is why a car's headlights dim on the
starter. **7.** Same delivered power $P = IV$ at higher $V$ means
lower $I$, and line losses are $I^2R$ per metre: raising voltage
tenfold cuts losses a hundredfold, the single formula that decided
the transmission wars and painted every pylon across the map.
**8.** Potential rises through the battery's emf (chemical energy
converted, F4's ledger), falls through each resistor ($I^2R$ into
heat), and nets exactly zero around the loop (Kirchhoff's loop
rule): the loop is a complete energy audit with a destination for
every joule.

</div>
</details>

:::

## Worked Example: The Dimming Headlights

**Problem.** A car's $12\,\text{V}$ battery has $0.05\,\Omega$
internal resistance. The headlights draw $20\,\text{A}$ normally.
When the starter motor engages, it draws an additional
$200\,\text{A}$. Compute the terminal voltage under starter load and
the headlight power before and during cranking.

**Solution.** Normally: terminal voltage $V = 12 - 20 \times 0.05 =
11\,\text{V}$, headlight power $P = 11 \times 20 = 220\,\text{W}$.
With the starter (treating both loads on the same battery):

$$
I_\text{total} = 220\,\text{A}, \quad V = 12 - 220 \times 0.05 = 1\,\text{V}
$$

The starter's own resistance limits the real current somewhat, but
the battery's terminal voltage collapses toward a few volts: the
headlights dip not because the battery "runs out" but because its
internal resistance consumes most of the emf feeding the starter.
The dip arithmetic is Kirchhoff's loop rule on a real source, and
the $0.05\,\Omega$ that makes it visible is why jumper cables are
thick and why the mechanic's first test is voltage under load.
$\blacksquare$

## Common Pitfalls

- **"Current gets used up."** Charge is conserved at every node; the
  current through a series circuit is identical everywhere, and
  energy, not charge, is what resistors consume.
- **Mixing the series and parallel formulas.** Series adds
  resistances (same current); parallel adds reciprocals (same
  voltage). The parallel result is always below the smallest member.
- **Ignoring internal resistance.** Real batteries are emf plus a
  series resistor; terminal voltage falls with load, and two
  "identical" batteries can differ entirely under load.
- **Applying Ohm's law to everything.** It holds for metallic
  conductors at fixed temperature; diodes, filaments (whose
  resistance climbs with heat), and electrolytes need their own
  curves.

## Cross-References

- **[C1: Momentum](/course/c1-momentum/)**: the charge conservation
  behind the junction rule.
- **[F4: The First Law](/course/f4-the-first-law/)**: the energy
  ledger behind the loop rule.
- **[H7: AC Circuits](/course/h7-ac-circuits-and-resonance/)**: what
  changes when the current changes direction.
- **[H3: Faraday's Induction](/course/h3-faradays-induction/)**: the
  emf's induction cousin, and the transformer that made AC win.
