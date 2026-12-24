---

date: 2026-07-23T21:57:32+01:00
title: Thermodynamics of Information Processing
tags:
  - Physics
  - University
description: "The minimum energy dissipation per irreversible bit operation depends on the phy Comprehensive educational content coverage with definitions and"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "20_thermodynamics Of Information Processing", "url": "https://physics.wyattau.com/2-thermal-physics/thermodynamics-of-information-processing"}]
}
</script>

**History.** The founding paradox is Maxwell's 1867 demon; the founding quantitative claim is Leo Szilard's 1929 one-molecule engine, which tied one bit of information to one $k_B T \ln 2$ of [work](/glossary/), thirty-two years before anyone priced the bit itself. Rolf Landauer's 1961 IBM paper did that: erasure costs at least $k_B T \ln 2$, and the cost sits at erasure, not measurement. Charles Bennett's 1982 analysis completed the demon's exorcism by showing that computation can be made logically reversible, so it is the demon's memory reset, not its measurements, that restores the second law.

### 20.1 Landauer Bound in Practice

The minimum energy dissipation per irreversible bit operation depends on the physical
implementation:

- **CMOS transistor** (2000s-era): $\sim 10^4\,k_BT$ per switch (vastly above the Landauer limit)
- **Modern CMOS** (7 nm node): $\sim 10^2$--$10^3\,k_BT$ per switch
- **Adiabatic / reversible logic proposals**: $\sim 1$--$10\,k_BT$ per operation (approaching the
  limit)

The gap between theory ($k_BT\ln 2 \approx 0.018$ eV at 300 K) and practice ($\sim 1$--$10$ fJ per
switch) spans 5--6 orders of magnitude. Closing this gap requires fundamentally different computing
paradigms.

### 20.2 Bennett's Clock and Reversible Computing

Bennett (1982) showed that a computer can be made logically reversible at every step if it never
erases information. Such a computer dissipates energy only during the initialisation of bits and
during optional output, not during computation.

A logically reversible computation can be embedded in a thermodynamically reversible process by
driving the system slowly enough that it remains near [equilibrium](/glossary/) at all times. The energy cost is
then:

$$
E = \int_0^\tau \frac{\partial F}{\partial \lambda(t)}\,\dot{\lambda}(t)\,dt
$$

For a quasi-static process: $E \to \Delta F$ (minimum possible).

**Fredkin and Toffoli gates** are examples of logically reversible logic gates. Any computation can
be made reversible by saving all intermediate results and running the computation in reverse to
restore the input tape.

### 20.3 Information-Theoretic Formulation

The Shannon [entropy](/glossary/) of a probability distribution ${p_i}$ over microstates is:

$$
H = -\sum_i p_i \log_2 p_i
$$

Landauer's principle states that erasing one bit of information dissipates at least $k_B T \ln 2$ of [heat](/glossary/). This follows from the second law: the entropy decrease of the information-bearing degrees of freedom must be compensated by an entropy increase in the environment.

**Ponder (attempt the asymmetry).** Why must erasing one bit cost $k_B T \ln 2$ while writing or copying can be free? Attempt the argument from entropy bookkeeping: an erasure maps two states onto one. What happened to the phase-space volume, and what must the bath absorb?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Erasure compresses a two-state ensemble onto one state: the system's phase-space volume shrinks by a factor 2 and its entropy drops by $k_B \ln 2$. The second law demands the environment's entropy rise by at least as much, so the bath absorbs at least $Q = k_B T \ln 2$. Writing maps one state to two and grows the space, which the bath supplies without complaint. The asymmetry is logical irreversibility: many-to-one maps cost, one-to-one maps need not, which is Bennett's route to reversible computing.

</div>
</details>

The fundamental equality for a quasi-static bit operation is:

$$
\Delta S_{\text{system}} + \Delta S_{\text{bath}} = 0 \quad \Longrightarrow \quad Q \geq k_B T \ln 2
$$

### 20.4 Maxwell's Demon and Information-Entropy Relation

Maxwell's demon paradox is resolved by recognising that acquiring information about particle positions requires work. The demon's memory must be reset, and this erasure dissipates the heat required by Landauer's bound.

The total entropy balance for a measurement-and-erasure cycle:

$$
\Delta S_{\text{gas}} + \Delta S_{\text{memory}} + \Delta S_{\text{bath}} \geq 0
$$

**Ponder (attempt the exorcism).** Maxwell's demon seems to violate the second law by sorting molecules for free. Attempt to locate exactly where its cycle fails: the measurement, the sorting, or the memory reset, and reconstruct Szilard's one-bit engine budget.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Szilard's engine: the demon measures which half of the box holds its single molecule (one bit), lets the gas expand against a piston harvesting $k_B T \ln 2$ of work, and must then reset its memory. Bennett showed the measurement and harvest can in principle be made reversible; the erasure of the one-bit record dissipates $k_B T \ln 2$, exactly cancelling the harvest. The bookkeeping fails at reset: information is physical, and forgetting is the only step that must be paid for.

</div>
</details>

The net effect is that the demon cannot violate the second law when the full information-processing cycle is accounted for.

### 20.5 Thermodynamic Costs in Biological Systems

Living systems process information at nonzero thermodynamic cost:

- **Molecular motors:** Use chemical energy (ATP hydrolysis, $\Delta G \approx 20\,k_BT$) to perform mechanical work, operating near the Landauer limit.
- **Gene regulation:** Transcription factor binding events are stochastic; cells expend $\sim 10^3$--$10^4$ ATP per expressed gene to overcome noise.
- **Neural signalling:** An action potential consumes $\sim 10^6$ ATP per pulse, far above the Landauer limit due to redundancy and reliability requirements.

## Worked Example: Landauer Limit for a Flip-Flop

**Problem.** A CMOS flip-flop operating at 3 GHz dissipates 10 $\mu$ W. How many $k_B T$ per operation does this represent at 300 K? Compare with the Landauer limit.

**Solution.** Energy per operation: $E = 10 \times 10^{-6} / (3 \times 10^9) = 3.33 \times 10^{-15}$ J.

$$
E / (k_B T) = 3.33 \times 10^{-15} / (1.38 \times 10^{-23} \times 300) = 3.33 \times 10^{-15} / 4.14 \times 10^{-21} = 8.05 \times 10^5\,k_B T
$$

The Landauer limit is $\ln 2 \approx 0.693\,k_B T$. The flip-flop operates $\sim 10^6$ times above the fundamental limit, illustrating the vast gap between current technology and thermodynamic perfection. $\blacksquare$

### Key Relationships

<div class="table-wrap">

| Concept | Formula | Significance |
| --------- | --------- | -------------- |
| Landauer bound | $E_{\min} = k_B T \ln 2$ | Minimum heat per erased bit |
| Shannon entropy | $H = -\sum_i p_i \log_2 p_i$ | Information content in bits |
| Free energy change | $\Delta F = \Delta U - T\Delta S$ | Reversible work available |
| Second law with info | $\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{bath}} - \Delta I \geq 0$ | Information as negative entropy |
| Bennett's reversible computing | $W_{\text{rev}} = \Delta F$ | No energy dissipated per logical step |

</div>

### Common Pitfalls

1. **Landauer's bound is a lower bound, not an operating point:** Real devices dissipate 5--6 orders of magnitude more than $k_B T \ln 2$. The bound applies only to logically irreversible operations, reversible operations can in principle dissipate arbitrarily little.
2. **Information is not physical, but its representation is:** The Shannon entropy of a message has no physical units until it is encoded in a physical system (spins, charges, photons). The thermodynamic cost is tied to the physical representation, not the abstract information.
3. **Measurement requires energy dissipation:** Acquiring information about a system requires interaction, which disturbs the system. The minimum energy cost of a measurement is related to the distinguishability of the measured states.
4. **Maxwell's demon does not violate the second law:** The demon's memory must be reset, and this erasure exactly compensates the apparent entropy decrease of the gas. The total entropy of the universe never decreases.

### Summary Table

<div class="table-wrap">

| Process | Information Change | Minimum Heat Dissipation |
| --------- | ------------------- | ------------------------- |
| Bit erasure (reset) | $1$ bit $\to$ $0$ (known) | $k_B T \ln 2$ |
| Bit copy (fanout) | $1$ bit $\to$ $2$ copies | $0$ (reversible) |
| Measurement | Unknown $\to$ known | $\geq k_B T \ln 2$ (for resetting meter) |
| Logical AND (irreversible) | $2$ bits $\to$ $1$ bit | $k_B T \ln 2$ |
| Reversible gate (CNOT, Toffoli) | $n$ bits $\to$ $n$ bits | $0$ (in principle) |

</div>

### Connections to Other Topics

- **Statistical mechanics:** The Gibbs paradox resolves when identical particle distinguishability is accounted for, information about which particle is which is not physical for identical quantum particles.
- **Quantum information:** The Landauer bound extends to quantum systems: erasing a qubit costs at least $k_B T \ln 2$, but quantum superposition allows some computations to be more efficient per bit erased.
- **Biology:** Molecular machines operate in the presence of thermal noise. The minimum energy required to maintain a nonequilibrium steady state (e.g., a concentration gradient) is set by information-theoretic bounds.
- **Computer architecture:** The gap between Landauer's limit and CMOS practice motivates research into reversible computing, adiabatic logic, and neuromorphic architectures that approach the thermodynamic limit.

### Additional Worked Example: Erasing a Register

**Problem.** A 64-bit register is initialised to a random value. How much heat must be dissipated to erase it (reset to all zeros) at $T = 300$ K? Compare with the energy to charge a typical DRAM [capacitor](/glossary/) ($\sim 4$ fJ per bit).

**Solution.** Erasing 64 bits requires at minimum $64 \, k_B T \ln 2$:

$$
Q_{\min} = 64 \times 1.38 \times 10^{-23} \times 300 \times \ln 2
$$
$$
= 64 \times 4.14 \times 10^{-21} \times 0.693 = 64 \times 2.87 \times 10^{-21} = 1.84 \times 10^{-19} \text{ J}
$$

Per bit: $2.87 \times 10^{-21}$ J = $2.87$ zJ. DRAM capacitors use $\sim 4$ fJ/bit = $4 \times 10^{-15}$ J/bit, about $1.4 \times 10^6$ times above the Landauer limit.

This enormous gap demonstrates that current computing is limited not by thermodynamics but by engineering constraints (capacitive charging, leakage, noise margins). $\blacksquare$

## Intuition

Landauer's principle reveals that information is physical: erasing a bit must dissipate at least kT ln 2 of heat because erasure reduces the entropy of the information-bearing system, and the second law demands compensation in the environment. Maxwell's demon fails because acquiring and erasing information about particles costs energy that exactly cancels the apparent entropy decrease. The vast gap between the Landauer limit and current CMOS technology shows that modern computing is limited by engineering, not by fundamental physics. Reversible computing aims to close this gap by never erasing information during computation.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (M) Compute the Landauer limit $k_B T\ln 2$ at room temperature in electronvolts, and set it against era-2000 CMOS ($\sim 10^4\,k_B T$ per switch) and modern nodes ($10^2$ to $10^3\,k_B T$): state the gap in orders of magnitude.
2. (H) Diagnose what closing the CMOS-to-Landauer gap requires, and decide why incremental voltage tuning cannot reach it.
3. (M) Show, following Bennett's 1982 argument, that a computation can be logically reversible at every step, and locate exactly where dissipation occurs in the cycle.
4. (E) Name the canonical reversible logic gates and describe the tape-restoring trick that makes arbitrary computation reversible.
5. (M) Write Shannon's entropy and derive the quasi-static erasure equality $Q \ge k_B T\ln 2$ from $\Delta S_{\text{system}} + \Delta S_{\text{bath}} = 0$.
6. (M) Explain why erasure costs $k_B T\ln 2$ while writing is thermodynamically free, using the many-to-one versus one-to-many phase-space counting.
7. (H) Trap: locate where Maxwell's demon's cycle actually fails, and show that the harvested work cancels against the demon's own bookkeeping.
8. (M) Compute the ATP hydrolysis energy in $k_B T$ units, and the flip-flop example's dissipation per operation in the same units; state each against the Landauer limit.

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 7)</summary>
<div class="wn-spoiler-body">

Slot 2: the limit is about *logical irreversibility*, not energy
efficiency; ask whether a voltage change can make a map one-to-one.

Slot 7: the demon must remember which molecules it let through; ask
where that memory goes when the cycle repeats.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** (M) $k_B T\ln 2 \approx 0.018\,\text{eV}$ at $300\,\text{K}$.
Era-2000 CMOS: $10^4 k_B T \approx 0.26\,\text{eV}$ per switch, five to
six orders above the limit; modern nodes at $10^2$ to $10^3\,k_B T$
remain two to four orders above. The gap does not close by scaling
lithography: it closes by changing the switching paradigm.

**2.** (H) The limit is about *logical irreversibility*: a CMOS switch
erases a bit (many input states, one output state), and that erasure
is what dissipates. Reaching $k_B T\ln 2$ requires making the map
reversible (adiabatic or ballistic logic), because no amount of
voltage tuning changes the map's many-to-one structure. Incremental
tuning buys constants, not the category change.

**3.** (M) Bennett: if the computation never erases, each logical step
is a bijection and can in principle be run quasi-statically, so
dissipation occurs only at initialisation (clearing the input tape)
and optionally at output readout, not during the computation itself.
The demonstration: implement every irreversible gate as a reversible
one with garbage outputs, then uncompute.

**4.** (E) The Fredkin and Toffoli gates (both universal for reversible
computation), plus Bennett's tape-restoring trick: save all
intermediates, run the computation in reverse to restore the input
tape, and discard only the (unchanged) input.

**5.** (M) $H = -\sum_i p_i\log_2 p_i$; one erased bit has $H = 1$ bit
before and $0$ after, so $\Delta S_\text{system} = -k_B\ln 2$. With
$\Delta S_\text{sys} + \Delta S_\text{bath} = 0$ for a quasi-static
erasure: $Q_\text{bath} = k_B T\ln 2$, the minimum heat that must be
dumped. Faster erasure adds viscosity-style dissipation on top.

**6.** (M) Erasure is a many-to-one map: phase-space volume per bit
shrinks by $2$, entropy drops $k_B\ln 2$, and the bath must absorb it.
Writing is one-to-many (one input state, many possible output
records), phase space grows, and the expansion can be paid for by the
bath's existing heat. Counting the states makes the asymmetry exact.

**7.** (H) The demon's tempting trick fails at the memory reset:
measurement and sorting can be reversible in principle, but the
one-bit record of each molecule must be erased before the cycle
repeats, and erasing costs $k_B T\ln 2$ per bit (Landauer). The
bookkeeping: harvested work per sorted molecule $\leq k_BT\ln 2$ equals
the erasure bill per bit, so the cycle's net work is at best zero
(Szilard-Bennett accounting). The demon is a refrigerator whose
compressor is its memory.

**8.** (M) ATP hydrolysis: $\Delta G \approx 20\,k_B T$ per molecule
(about $50\,\text{kJ/mol}$ at $300\,\text{K}$): twenty times the
Landauer limit, and the cell's chosen currency because the surplus
drives the machinery. The flip-flop: $E = 10\,\mu\text{W}/3\,\text{GHz}
\approx 3.3\times10^{-15}\,\text{J} \approx 8\times10^5\,k_B T$ per
operation, six orders above the limit. The comparison's moral:
biology spends $20\,k_B T$ per step and superconducting logic dreams
of $1\,k_B T$, while silicon spends $800{,}000$; and even the best
case cannot beat Landauer because erasure is not negotiable.

</div>
</details>

:::

## Cross-References

<div class="table-wrap">

| Topic             | Site       | Link                                                                                                       |
| ----------------- | ---------- | ---------------------------------------------------------------------------------------------------------- |
| [Thermal Physics] | A-Level    | [View](https://alevel-maths-physics.wyattau.com/docs/alevel/physics/thermal-physics/01-thermal-properties) |
| [Thermal Physics] | IB         | [View](https://ib.wyattau.com/physics/2-particulate-nature-of-matter/thermodynamics/)             |
| [Thermal Physics] | DSE        | [View](https://dse.wyattau.com/physics/4-thermal-physics/heat-and-gases/)                        |
| [Thermal Physics] | University | [View](https://physics.wyattau.com/)                    |

</div>

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## See Also

- [Thermal Physics](./)
- [The Laws of Thermodynamics](/2-thermal-physics/the-laws-of-thermodynamics/)
- [Phase Transitions](/2-thermal-physics/phase-transitions/)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
