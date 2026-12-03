---
title: "F4: The First Law: Energy Conservation Extended"
description: "Count Rumford's 1798 cannon and Joule's paddle wheel retire the caloric fluid: internal energy as a state function, heat and work as two currencies on a path, the diesel engine's adiabatic temperature, and why Cp minus Cv equals R."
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
    {"name": "F4: The First Law", "url": "https://physics.wyattau.com/course/f4-the-first-law/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is the difference between the
internal energy of a gas and the heat it absorbs? Why do heat and work
depend on the path while energy depends only on the endpoints? What
does "adiabatic" forbid, and what does it allow? Failure to answer is
the signal to read closely.

**The Defect.** The first law is quoted as $\Delta U = Q - W$ and used
as an accounting identity, with the physics buried in two defects. The
sign conventions are memorised instead of defined, so "work done *by*
the gas" and "work done *on* the gas" flip the equation silently. And
the state-function distinction, the deepest content of the chapter, is
left implicit: internal energy depends on the state, heat and work
depend on the route between states, and that distinction is the whole
reason entropy (F5) has to exist.

**The One-Line Reveal.** Energy conservation extended to thermal
systems: $\Delta U = Q - W$, where $U$ is a property of the state
alone, $Q$ and $W$ are the two ways energy crosses the boundary, and
the law's content is that no process has ever created energy from
nothing.

**History.** The caloric theory (heat as a conserved fluid) was still
orthodoxy when Benjamin Thompson, Count Rumford, supervised cannon
boring at the Munich arsenal in 1798 and watched the brass grow
endlessly hot: if heat were a fluid confined to a fixed quantity in
the metal, boring should exhaust it, and it did not. His 1798 paper
concluded heat was motion, a conclusion the establishment declined to
share. Humphry Davy rubbed two ice blocks together in 1799 and melted
them with friction alone, against caloric's accounting. Julius Robert
Mayer, a ship's doctor, noticed sailors' venous blood brighter red in
the tropics (less oxygen burned) and published the energy equivalence
in 1842, with physiology's confidence and physics' neglect. James
Joule's paddle-wheel measurements (1843-1849) fixed the mechanical
equivalent of heat at $4.19\,\text{J/cal}$ with an accuracy that stood
for decades, and Hermann von Helmholtz's 1847 memoir stated
conservation as universal. Rudolf Clausius's 1850 paper organised it
all into the first law and, in 1865, named entropy: the second law's
subject.

## 1. State Functions Versus Path Functions

A gas at a given $T$ and $V$ has a definite internal energy $U$,
whatever brought it there: $U$ is a **state function**, like a
mountain's elevation. Heat $Q$ and work $W$ are **path functions**,
like distance walked: climb by the gentle ramp or the vertical cliff
and the elevation change is identical while the effort differs
completely. The first law states the ledger:

$$
\Delta U = Q - W
$$

with $Q$ the energy that enters as heat and $W$ the energy the system
does on its surroundings (expanding gas: $W > 0$; compressed gas: $W
< 0$). Because $Q$ and $W$ are path-dependent, "the heat in a body" is
meaningless; only "the heat transferred along this process" is.

## 2. The Ideal Gas's Processes

For an ideal gas, $U = \tfrac{3}{2}nRT$ (monatomic), a function of
temperature alone. Three standard processes then read off the ledger:

**Isothermal** ($T$ fixed): $\Delta U = 0$, so $Q = W$, all absorbed
heat emerges as work, with $W = nRT\ln(V_2/V_1)$.

**Isochoric** ($V$ fixed): $W = 0$, so $Q = \Delta U = nC_V\Delta T$,
with $C_V = \tfrac{3}{2}R$ for a monatomic gas.

**Adiabatic** ($Q = 0$): $\Delta U = -W$, the gas spends its own
internal energy to expand and cools, and compression heats it:
$TV^{\gamma - 1} = \text{const}$ with $\gamma = C_P/C_V$. The
difference between the heat capacities is the boundary work's price:

$$
C_P - C_V = R
$$

for one mole of ideal gas, the arithmetic fact that engines exploit
and that F6's efficiency bound will spend.

**Ponder (attempt Rumford).** Attempt the caloric theorist's defence
against the cannon experiment: can a fixed quantity of heat-fluid
explain unlimited heating during boring? Attempt the rescue, and
attempt the observation that defeats every rescue.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The rescue: boring shaves metal into fine chips, and chips "release"
the caloric that bulk metal held, so a fixed inventory could still
supply heat if the chips' capacity were lower. Rumford anticipated
the defence and tested the premise: the shavings' heat capacity
equaled the bulk's, so no inventory change accompanied the heat. The
further rescue (caloric condensing from the air, friction lowering
capacity) each failed a quantitative check, and Davy's 1799
ice-rubbing, melting at temperatures *below* the surroundings,
removed even the ambient source. Defeated rescues are the signature
of a dying theory: each patch is specific, and none survive the next
experiment.

</div>
</details>

**Ponder (attempt the two currencies).** Attempt to show by explicit
computation that two paths between the same states of an ideal gas
(a: isothermal expansion from $(P_1, V_1)$ to $(P_2, V_2)$, then
isochoric cooling; b: isochoric cooling then isothermal expansion)
exchange identical $\Delta U$ and wildly different $Q$ and $W$, and
decide what makes the totals balance.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Path a: isothermal leg does $nRT_1\ln(V_2/V_1)$ of work and absorbs
the same heat; the isochoric leg then removes $nC_V(T_1 - T_2)$ as
heat. Path b: the isochoric leg first removes $nC_V(T_1 - T_2)$ at
volume $V_1$; the isothermal leg then does $nRT_2\ln(V_2/V_1)$,
less work than path a's isotherm because $T_2 < T_1$. The totals:
$\Delta U$ identical (state function, same endpoints), $Q$ and $W$
different (path functions, different routes). The balance is the
first law: $Q - W = \Delta U$ in both cases, so the ledger closes
even though its two entries differ: the distinction that makes
entropy necessary, since some heat's fate is decided by the path and
a law must decide which paths are possible at all.

</div>
</details>

:::note[Quick check]

1. (E) A gas absorbs $500\,\text{J}$ of heat and does $200\,\text{J}$ of
   work. Compute $\Delta U$, and the case where the work is done
   *on* the gas instead.
2. (E) Compute $C_V$ and $C_P$ for one mole of monatomic ideal gas, and
   verify $C_P - C_V = R$.
3. (M) An isothermal expansion doubles a gas's volume at $300\,\text{K}$,
   $n = 1\,\text{mol}$. Compute the work done, and the heat absorbed.
4. (M) Derive $C_P - C_V = R$ for an ideal gas, and state where the
   extra heat at constant pressure went.
5. (M) Trap: "adiabatic means the temperature stays constant because no
   heat enters or leaves." Decide the error and the correct
   statement.
6. (M) A diesel engine compresses air adiabatically by a factor of 18
   from $293\,\text{K}$ ($\gamma = 1.4$). Compute the final
   temperature, and decide what the fuel injectors rely on.
7. (H) State Rumford's and Davy's results in one sentence each, and why
   Joule's precision mattered more than either.
8. (H) Synthesise with C2 and F3: state the first law as C2's work-energy
   theorem with F3's molecular $U$ substituted, and identify what
   "heat" becomes at the molecular level.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Delta U = 500 - 200 = +300\,\text{J}$; with the work done
*on* the gas, $W = -200$, so $\Delta U = 500 + 200 = 700\,\text{J}$.
The sign convention is the physics: energy entering as heat is
positive, energy leaving as work is positive by the gas. The tempting shortcut is reading delta U as the heat added; the error is that work also changes internal energy, and path dependence is why state functions exist at all.
**2.** $C_V = \tfrac{3}{2}R = 12.47\,\text{J/(mol}\,\text{K)}$,
$C_P = \tfrac{5}{2}R = 20.79\,\text{J/(mol}\,\text{K)}$, difference
exactly $R = 8.314$. **3.** $W = nRT\ln 2 = 8.314 \times 300 \times
0.693 \approx 1729\,\text{J}$; $\Delta U = 0$, so $Q = 1729\,\text{J}$
absorbed. **4.** At constant pressure the gas expands while heating:
$\Delta U = nC_V\Delta T$ and the boundary work is $P\Delta V =
nR\Delta T$, so $Q = n(C_V + R)\Delta T$, defining $C_P$; the extra
heat paid for the expansion work, not for extra temperature.
**5.** Adiabatic forbids *heat* exchange, not temperature change:
compression does work on the gas, which raises $U$ and therefore
$T$; the fire-starter plunger and the diesel rely on exactly that.
**6.** $T_2 = 293 \times 18^{0.4} = 293 \times 3.18 \approx 930\,
\text{K} \approx 657^\circ\text{C}$, hot enough to ignite injected
fuel without spark plugs: compression ignition is the first law's
arithmetic in a cylinder. **7.** Rumford 1798: cannon boring heats
without limit, so heat is motion, not a conserved fluid. Davy 1799:
friction melts ice below ambient, removing the ambient source. Joule
gave the conversion a *number*, $4.19\,\text{J/cal}$, and precision
is what turns a claim into a law. **8.** C2's net work equals kinetic
change; F4's version replaces the body's single $K$ with the gas's
internal $U$, the sum of molecular kinetic energies F3 derived, and
"heat" becomes energy transferred by molecular collisions at the
boundary, motion all the way down.

</div>
</details>

:::

## Worked Example: The Adiabatic Compression

**Problem.** Air ($\gamma = 1.4$, treat as ideal with $C_V = \tfrac{5}
{2}R$ for its diatomic molecules) enters a diesel cylinder at
$293\,\text{K}$ and is compressed adiabatically by a factor of $18$.
Compute the final temperature and pressure ratio, and the work done
per mole.

**Solution.** Adiabatic compression obeys $T_2 = T_1 (V_1/V_2)^{
\gamma - 1}$:

$$
T_2 = 293 \times 18^{0.4} \approx 293 \times 3.18 \approx 930\,
\text{K} \approx 657^\circ\text{C}
$$

The pressure climbs harder than the volume ratio, since both the
volume shrink and the temperature rise act:

$$
\frac{P_2}{P_1} = \left(\frac{V_1}{V_2}\right)^\gamma = 18^{1.4}
\approx 57
$$

The work done *on* the gas equals its internal-energy gain:
$W_\text{on} = nC_V\Delta T = 1 \times \tfrac{5}{2}(8.314)(930 -
293) \approx 13.2\,\text{kJ}$ per mole, stored as molecular motion,
waiting for fuel to burn into it. Compression ignition's whole trick
is this chapter: no spark plug, just the adiabatic ledger doing
$\Delta U = -W$ with a sign that favours the engineer. $\blacksquare$

## Common Pitfalls

- **Flipping the sign convention mid-problem.** Decide once (this
  course: $W$ is work done *by* the gas) and carry it through;
  half of thermodynamics' folklore errors are sign errors.
- **Treating $Q$ and $W$ as state properties.** "The gas contains
  heat" is caloric's ghost: bodies contain $U$; $Q$ and $W$ are
  transactions.
- **Calling any insulated process isothermal.** No heat does not mean
  no temperature change; it means the change comes from work alone,
  which is why adiabats are steeper than isotherms on the $P$-$V$
  diagram.
- **Using $\gamma = 1.4$ for every gas.** Monatomic gases have
  $\gamma = 5/3$, polyatomic less than $1.4$; the ratio counts
  molecular degrees of freedom, and F3's equipartition supplies them.

## Cross-References

- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the energy
  ledger this law extends to thermal systems.
- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: the molecular
  identity of $U$.
- **[F5: The Second Law](/course/f5-the-second-law/)**: why path
  dependence needs a law about allowed directions.
- **[F6: Heat Engines](/course/f6-heat-engines/)**: the processes of
  this chapter assembled into cycles.
