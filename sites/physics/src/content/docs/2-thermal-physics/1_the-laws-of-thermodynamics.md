---

date: 2026-07-23T21:57:32+01:00
title: "The Laws of Thermodynamics"
tags:
  - Physics
  - University
description: "If system is in thermal equilibrium with system And is in thermal equilibrium with system Then is in thermal equilibrium with ."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "1_the Laws Of Thermodynamics", "url": "https://physics.wyattau.com/2-thermal-physics/the-laws-of-thermodynamics"}]
}
</script>

**History.** Sadi Carnot founded the subject in 1824 with *Reflexions sur la puissance motrice du feu*, published before anyone knew [heat](/glossary/) was energy: he worked with the caloric fluid theory, and his results survived the theory's death. James Prescott Joule's 1845 paddle-wheel experiment measured the mechanical equivalent of heat, killing caloric. Rudolf Clausius named [entropy](/glossary/) in 1865, choosing the Greek for transformation, and Walther Nernst added the third law in 1906. The zeroth law was named last, in the twentieth century, because the rise of temperature as an operational quantity had been taken for granted.

**Ponder (attempt the forbidden machine).** Attempt to invent a machine that produces [work](/glossary/) from a single heat bath, cycling forever. Nothing in the first law forbids it. What does the second law forbid about it, and what everyday observation is the evidence?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The first law (energy conservation) permits a boat extracting heat from the ocean and converting it all to propulsion: energy is conserved. The second law forbids it: converting heat entirely to work in a cycle requires decreasing the total entropy, and no process does that. The everyday evidence is that no one has ever built the machine despite a century of attempts, and every engine rejects waste heat to a colder reservoir: Carnot's efficiency bound, derived next section, is the quantitative form.

</div>
</details>

### 1.1 Zeroth Law and Temperature

**Zeroth Law:** If system $A$ is in thermal [equilibrium](/glossary/) with system $B$ And $B$ is in thermal
equilibrium with system $C$ Then $A$ is in thermal equilibrium with $C$.

This establishes **temperature** as a transitive equivalence relation: two systems are in thermal
equilibrium if and only if they have the same temperature.

**Definition.** **Temperature** is the quantity that is equal for all systems in mutual thermal
equilibrium. The **ideal gas scale** defines temperature via

$$
PV = Nk_BT
$$

Where $k_B = 1.381 \times 10^{-23}$ J/K is Boltzmann's constant.

### 1.2 First Law

**First Law:** The change in internal energy of a system equals the heat added minus the work done
by the system:

$$
dU = \delta Q - \delta W
$$

For a reversible process: $\delta W = P\,dV$ (PV work), giving

$$
dU = \delta Q - P\,dV
$$

**Proposition 1.1.** For an [adiabatic process](/glossary/) ($\delta Q = 0$): $dU = -P\,dV$. For an isochoric
process ($dV = 0$): $dU = \delta Q$.

**Definition.** The **heat capacity at constant volume** and **heat capacity at constant pressure**
are:

$$
C_V = \left(\frac{\partial U}{\partial T}\right)_V, \qquad C_P = \left(\frac{\partial H}{\partial T}\right)_P
$$

Where $H = U + PV$ is the enthalpy.

**Proposition 1.2.** For an ideal gas: $C_P - C_V = Nk_B$.

_Proof._ $H = U + PV = U + Nk_BT$. Therefore
$C_P = (\partial H/\partial T)_P = (\partial U/\partial T)_P + Nk_B = C_V + Nk_B$ (since $U$ depends
only on $T$ for an ideal gas). $\blacksquare$

### 1.3 Second Law and Entropy

**Second Law (Clausius statement):** Heat cannot spontaneously flow from a colder body to a hotter
body.

**Second Law (Kelvin-Planck statement):** No process can convert heat entirely into work in a cyclic
manner without other effects.

These are equivalent: each implies the other.

**Definition.** The **entropy** change for a reversible process is

$$
dS = \frac{\delta Q_{\mathrm{rev}}{T}}
$$

**Theorem 1.3 (Clausius Inequality).** For any cyclic process:

$$
\oint \frac{\delta Q}{T} \leq 0
$$

With equality for reversible processes.

_Proof._ Consider a system undergoing a cycle interacting with $n$ heat reservoirs at temperatures
$T_1, \ldots, T_n$ Exchanging heat $Q_i$ with reservoir $i$. The Clausius inequality follows from the
impossibility of a perpetual motion machine of the second kind: a cycle that absorbs heat from a
single reservoir and does work would violate the Kelvin-Planck statement. The detailed
.../1-number-and-algebra/3_proof-and-logic uses auxiliary Carnot engines operating between pairs of
reservoirs. $\blacksquare$

**Corollary 1.4 (Principle of Increasing Entropy).** For an isolated system, $dS \geq 0$ With
equality for reversible processes.

### 1.4 Third Law

**Third Law (Nernst):** As $T \to 0^+$ The entropy of a perfect crystal approaches a constant (which
can be taken as zero):

$$
\lim_{T \to 0} S(T) = 0
$$

**Consequences:**

1. It is impossible to reach [absolute zero](/glossary/) in a finite number of steps.
2. The heat capacities $C_V$ and $C_P$ approach zero as $T \to 0$.

### 1.5 Thermodynamic Potentials

<div class="table-wrap">

| Potential    | Natural Variables | Differential      | Name                  |
| ------------ | ----------------- | ----------------- | --------------------- |
| $U$          | $S, V$            | $dU = TdS - PdV$  | Internal Energy       |
| $H = U + PV$ | $S, P$            | $dH = TdS + VdP$  | Enthalpy              |
| $F = U - TS$ | $T, V$            | $dF = -SdT - PdV$ | Helmholtz Free Energy |
| $G = H - TS$ | $T, P$            | $dG = -SdT + VdP$ | Gibbs Free Energy     |

</div>

**Theorem 1.5.** At equilibrium for a system in contact with a heat bath at temperature $T$: $F$ is
minimised at constant $T, V$; $G$ is minimised at constant $T, P$.

_Proof._ For constant $T, V$: $dF = dU - TdS = \delta Q - PdV - TdS$. At equilibrium
$dS \geq \delta Q/T$ (Clausius inequality), so $dF \leq 0$. Hence $F$ decreases and is minimised at
equilibrium. The argument for $G$ is analogous. $\blacksquare$

**Ponder (attempt the derivation).** The four Maxwell relations all fall out of one mathematical fact: mixed partial derivatives commute when the underlying function is smooth. Attempt the derivation for the first relation from the Helmholtz free energy F = U - TS: take dF, read off the conjugate pairs, and produce the relation between S's volume-derivative and P's temperature-derivative.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

dF = -S dT - P dV (from dU = T dS - P dV and F = U - TS). Since F is a state function, partial-partial derivatives commute: partial(-S)/partial V at fixed T equals partial(-P)/partial T at fixed V, giving (partial S / partial V)_T = (partial P / partial T)_V. The other three relations come from the same commutativity applied to the Gibbs free energy, enthalpy, and their cousins: one mathematical fact, four measurable predictions.

</div>
</details>

### 1.6 Maxwell Relations

From the exactness of $dU = TdS - PdV$ (and similarly for $dH$, $dF$, $dG$), the equality of mixed
partial derivatives gives four **Maxwell relations**:

1. $\left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial P}{\partial S}\right)_V$
2. $\left(\frac{\partial T}{\partial P}\right)_S = \left(\frac{\partial V}{\partial S}\right)_P$
3. $\left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial P}{\partial T}\right)_V$
4. $\left(\frac{\partial S}{\partial P}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_P$

<details>
<summary>Worked Example: Deriving $(\partial U/\partial V)_T$ for an Ideal Gas</summary>

_Solution._ We use the thermodynamic identity $dU = TdS - PdV$. Dividing by $dV$ at constant $T$:

$$
\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - P
$$

By the third Maxwell relation: $(\partial S/\partial V)_T = (\partial P/\partial T)_V$. For an ideal
gas, $P = Nk_BT/V$ So $(\partial P/\partial T)_V = Nk_B/V$.

Therefore:

$$
\left(\frac{\partial U}{\partial V}\right)_T = T \cdot \frac{Nk_B}{V} - \frac{Nk_BT}{V} = 0
$$

This confirms that the internal energy of an ideal gas depends only on temperature. $\blacksquare$

</details>

### Intuition

The laws of thermodynamics describe the flow of energy and thearrow of time. The zeroth law establishes temperature as a meaningful concept: if two systems are each in equilibrium with a third, they are in equilibrium with each other, so temperature is a transitive, universal property. The first law is energy conservation: you cannot create or destroy energy, only convert it between forms. The metaphor is a bank account: heat is a deposit, work is a withdrawal, and internal energy is the balance.

The second law is the deepest and most subtle. It says that heat flows spontaneously from hot to cold, never the reverse, and that no cyclic process can convert heat entirely into work. Entropy is the quantity that captures this: it measures the number of microscopic arrangements (microstates) compatible with a given macroscopic state. A gas spreading into a room has high entropy because there are overwhelmingly more arrangements where the gas is spread out than where it is concentrated. The second law is not a prohibition on individual events but a statistical certainty: the overwhelmingly most probable outcome is the one that increases entropy. This is why time has a direction -- the second law is the physical basis of the arrow of time.

### 1.7 Common Pitfalls

- **$\delta Q$ and $\delta W$ are not exact differentials.** Unlike $dU$ The heat and work are
  path-dependent. Only $\delta Q_{\mathrm{rev}/T = dS}$ is exact.
- **The second law prohibits certain processes but does not explain _why_ they occur.** Statistical
  mechanics provides the microscopic explanation: entropy measures the number of microstates, and
  the system evolves toward the macrostate with the most microstates.
- **Free energy minima determine equilibrium, not energy minima.** At constant temperature, the
  system minimises $F$ (or $G$), not $U$.

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "1_the Laws Of Thermodynamics", "url": "https://physics.wyattau.com/2-thermal-physics/the-laws-of-thermodynamics"}]
}
</script>

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) A gas absorbs $500\,\text{J}$ of heat and does $200\,\text{J}$ of work expanding. Compute $\Delta U$. Then the same gas is compressed adiabatically by $200\,\text{J}$ of work. Compute $\Delta U$ again, naming the sign convention each time.
2. (E) A $2\,\text{kg}$ aluminium block ($c = 900\,\text{J/(kg K)}$) at $400\,\text{K}$ touches a $1\,\text{kg}$ copper block ($c = 385\,\text{J/(kg K)}$) at $300\,\text{K}$ in an ideal calorimeter. Compute the final temperature, and state why a thermometer equilibrated with the pair is guaranteed to read it.
3. (M) A Carnot engine absorbs $500\,\text{J}$ per cycle from a $600\,\text{K}$ reservoir and rejects to $300\,\text{K}$. Compute the efficiency, the work, and the rejected heat, and verify that the engine's entropy ledger balances to zero.
4. (M) Heat capacities vanish at low temperature (Debye: $C_V = aT^3$ near $0\,\text{K}$). Use the third law's integral $S(T_0) = \int_0^{T_0} C_V\,dT/T$ to explain why absolute zero is unattainable, and compute how much entropy must be removed cooling a $1\,\text{mg}$ sample with $a = 1\,\text{mJ/K}^4$ from $1\,\text{K}$ toward $0.1\,\text{K}$.
5. (H) Trap: an ideal gas expands isothermally into vacuum (free expansion, doubling its volume). A student argues: "$\Delta T = 0$ and $\Delta U = 0$, so no heat flowed and $\Delta S = 0$." Find the error, and compute the true entropy change for one mole.
6. (M) Derive the Maxwell relation $\left(\partial S/\partial V\right)_T = \left(\partial P/\partial T\right)_V$ from $F = U - TS$, then evaluate the left side for one mole of ideal gas and confirm it against $nR\ln(V_2/V_1)$ for a doubling.
7. (M) Which thermodynamic potential is natural for $(S, V)$ variables and which for $(T, V)$? Compute $\Delta F$ for one mole of ideal gas doubling its volume isothermally at $300\,\text{K}$, and interpret its sign as extractable work.
8. (H) An inventor claims an engine between $600\,\text{K}$ and $300\,\text{K}$ produces $300\,\text{J}$ of work per $500\,\text{J}$ absorbed. Audit the claim with the entropy ledger, compute the entropy that would have to be destroyed, and conclude via Carnot.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: entropy is a state function, so its change between two states is
computed along a *reversible* path connecting them; the free expansion's
actual path is not that path.

Slot 8: write the entropy ledger per cycle, rejected over source plus
absorbed over sink, and watch its sign.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Absorbing $500\,\text{J}$ and doing $200\,\text{J}$: $\Delta U = Q - W
= 500 - 200 = +300\,\text{J}$. Adiabatic compression: $Q = 0$ and work done
*on* the gas means $W = -200\,\text{J}$ in the convention where $W$ is work
done by the gas, so $\Delta U = +200\,\text{J}$; either way the internal
energy rises, and the sign convention is the whole bookkeeping.

**2.** Energy balance: $T_f = \frac{1800 \times 400 + 385 \times
300}{1800 + 385} \approx \frac{835{,}500}{2185} \approx
382\,\text{K}$,
pulled toward the aluminium by its larger heat capacity. A third
thermometer reading $T_f$ is licensed by the zeroth law: equilibrium is
transitive, so anything equilibrated with the pair reads the same
temperature.

**3.** $\eta_\text{Carnot} = 1 - T_c/T_h = 1 - 300/600 = 0.5$, so $W =
250\,\text{J}$ and $Q_c = 250\,\text{J}$. Ledger: $250/300 - 500/600 =
0.833 - 0.833 = 0$ exactly, the reversible engine's defining balance
(the engine that exactly meets Carnot neither creates nor destroys
entropy).

**4.** $S(T_0) = \int_0^{T_0} aT^2\,dT = aT_0^3/3$, finite and
temperature-independent at $T_0 \to 0$: the third law's constant floor.
Removing the entropy from $1\,\text{K}$ to $0.1\,\text{K}$ costs
$\Delta S = a(T_1^3 - T_2^3)/3 \approx 3.3\times10^{-4}\,\text{J/K}$ for
the sample; each halving of temperature removes $7/24\,aT^3$, so the
entropy supply shrinks faster than the demand: reaching $0\,\text{K}$
would require an infinite sequence of such stages (the unattainability
reading of Nernst's theorem).

**5.** The error: $\Delta S$ is computed along a *reversible* path
between the states, not along the actual free expansion, which is
irreversible and involves no heat exchange at all. Along a reversible
isothermal path at $T$: $\Delta S = nR\ln(V_2/V_1) = R\ln 2 \approx
5.8\,\text{J/(mol K)} > 0$, even though $\delta Q_\text{actual} = 0$. The
trap is the reversible-path requirement of $\Delta S = \int \delta
Q_\text{rev}/T$: free expansion's entropy rise is M1's multiplicity
jump made visible, not a heat flow.

**6.** With $F = U - TS$: $dF = -S\,dT - P\,dV$, so commuting mixed
partials give $\left(\partial S/\partial V\right)_T = \left(\partial
P/\partial T\right)_V$. For an ideal gas $P = nRT/V$:
$\left(\partial P/\partial T\right)_V = nR/V$, so $\Delta S = \int_{V_1}^{V_2}
nR\,dV/V = nR\ln 2$, matching slot 5's free-expansion answer through the
potential rather than the path.

**7.** Natural pairings: $U$ for $(S, V)$ (its differential is $T\,dS -
P\,dV$) and $F$ for $(T, V)$ (differential $-S\,dT - P\,dV$).
$\Delta F = \Delta U - T\Delta S - S\Delta T = -T\Delta S$ isothermally:
$-nRT\ln 2 \approx -8.314 \times 300 \times 0.693 \approx -1.7\,\text{kJ}$
per mole. Negative $\Delta F$ means up to $1.7\,\text{kJ}$ of work is
extractable: the free energy is the work budget, and its sign is the
spontaneity test.

**8.** Claimed: $W = 300\,\text{J}$, so $Q_c = 200\,\text{J}$ rejected.
Ledger per cycle: $\Delta S = 200/300 - 500/600 = 0.667 - 0.833 =
-0.167\,\text{J/K} < 0$: the claim requires destroying $0.167\,\text{J/K}$
of entropy every cycle, which no device can do (Kelvin's statement of the
second law). The Carnot ceiling is $\eta = 1 - 300/600 = 0.5$, capping
work at $250\,\text{J}$; the inventor is $50\,\text{J}$ past the law.
The audit is two divisions, and it kills the patent.

</div>
</details>

:::

## Cross-References

- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: Statistical mechanics derives the laws of thermodynamics from microscopic probabilities and the partition function.
- **[The Grand Canonical Ensemble](/2-thermal-physics/the-grand-canonical-ensemble/)**: The grand canonical ensemble extends statistical mechanics to open systems where particle number fluctuates.
- **[Phase Transitions](/2-thermal-physics/phase-transitions/)**: Phase transitions involve discontinuities in thermodynamic quantities and are classified using the framework of the laws of thermodynamics.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
