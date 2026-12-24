---

date: 2026-07-23T21:57:32+01:00
title: "Bose-Einstein Condensation"
tags:
  - Physics
  - University
description: "For bosons, the average occupation of a single-particle state of energy is Comprehensive educational content coverage with definitions and practice"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "5_bose Einstein Condensation", "url": "https://physics.wyattau.com/2-thermal-physics/bose-einstein-condensation"}]
}
</script>

**History.** Satyendra Nath Bose derived Planck's law in 1924 by counting [photon](/glossary/) states with a new statistics, and sent the paper to Einstein asking for translation; Einstein recognised the method, translated it himself, and extended the counting to massive particles in 1925, predicting the condensation now carrying both names. The condensate was first realised in Eric Cornell and Carl Wieman's 1995 rubidium experiment, seventy years after the prediction, [work](/glossary/) recognised by the 2001 Nobel Prize.

**Ponder (attempt the overflow).** Attempt to compute how many particles the excited states of a Bose gas can hold at temperature T, using the density of states and the Bose distribution. What happens to the surplus when the total exceeds that number, and what is the condensed fraction at zero temperature?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The excited states' capacity is N_exc = zeta(3/2) V (mkT/2 pi h-bar^2)^{3/2}, falling like T^{3/2}: below a critical temperature T_c the excited states are saturated and every surplus particle must pile into the single-particle ground state, a macroscopic occupation with no classical analogue. At zero temperature the fraction in the ground state is one: the condensate. The 1995 rubidium experiment observed exactly this macroscopic ground-state occupation at temperatures around 170 nanokelvin.

</div>
</details>

### 5.1 Ideal Bose Gas

For bosons, the average occupation of a single-particle state of energy $\varepsilon$ is

$$
\langle n_\varepsilon \rangle = \frac{1}{e^{\beta(\varepsilon - \mu)} - 1}
$$

The chemical potential must satisfy $\mu \leq \varepsilon_0$ (the lowest single-particle energy) to
prevent negative occupation numbers.

### 5.2 Density of States and Critical Temperature

For a 3D free Bose gas with $\varepsilon = \hbar^2 k^2 / (2m)$ The density of states is
$g(\varepsilon) = (V/4\pi^2)(2m/\hbar^2)^{3/2}\sqrt{\varepsilon}$. The number of particles in
excited states ($\varepsilon > 0$) is

$$
N_{\mathrm{ex} = \int_0^\infty \frac{g(\varepsilon)\, d\varepsilon}{e^{\beta \varepsilon} - 1} = V\left(\frac{mk_BT}{2\pi\hbar^2}\right)^{3/2}\,\zeta\!\left(\frac{3}{2}\right)}
$$

Where $\zeta(3/2) \approx 2.612$ is the Riemann zeta function.

**Theorem 5.1 (BEC critical temperature).** The maximum number of particles that can be accommodated
in excited states is achieved at $\mu = 0$. When $N$ exceeds this maximum, the excess condenses into
the ground state. The critical temperature is

$$
T_c = \frac{2\pi\hbar^2}{mk_B}\left(\frac{n}{\zeta(3/2)}\right)^{2/3}
$$

Where $n = N/V$.

_Proof._ Setting $N = N_{\mathrm{ex}^{\max}}$ at $\mu = 0$ and solving for $T$:

$$
n = \left(\frac{mk_B T_c}{2\pi\hbar^2}\right)^{3/2}\,\zeta\!\left(\frac{3}{2}\right)
$$

$$
T_c = \frac{2\pi\hbar^2}{mk_B}\left(\frac{n}{\zeta(3/2)}\right)^{2/3} \qquad \blacksquare
$$

### 5.3 Condensate Fraction

Below $T_c$, $\mu \approx 0$ and the condensate fraction is

$$
\frac{N_0}{N} = 1 - \left(\frac{T}{T_c}\right)^{3/2}
$$

This follows from $N_0 = N - N_{\mathrm{ex}}$ with $\mu = 0$:

$$
N_{\mathrm{ex} = N\left(\frac{T}{T_c}\right)^{3/2}}
$$

### 5.4 Thermodynamic Properties below $T_c$

The energy below $T_c$:

$$
U = \int_0^\infty \frac{\varepsilon\, g(\varepsilon)\, d\varepsilon}{e^{\beta\varepsilon} - 1} = V\left(\frac{mk_BT}{2\pi\hbar^2}\right)^{3/2}\,(k_BT)\,\frac{3}{2}\,\zeta\!\left(\frac{5}{2}\right) \cdot \Gamma\!\left(\frac{5}{2}\right)
$$

$$
= \frac{3}{2}\,Nk_BT_c\,\zeta\!\left(\frac{5}{2}\right)\Big/\zeta\!\left(\frac{3}{2}\right)\,\left(\frac{T}{T_c}\right)^{5/2}
$$

The [heat](/glossary/) capacity:

$$
C_V = \frac{15}{4}\,Nk_B\,\zeta\!\left(\frac{5}{2}\right)\Big/\zeta\!\left(\frac{3}{2}\right)\,\left(\frac{T}{T_c}\right)^{3/2} \propto T^{3/2}
$$

This contrasts with the constant $C_V = \frac{3}{2}Nk_B$ above $T_c$ (equipartition). There is a
cusp (discontinuity in the derivative) at $T_c$ Characteristic of a phase transition.

### 5.5 Worked Example: BEC in Rubidium-87

**Problem.** Estimate $T_c$ for a gas of $N = 10^4$ rubidium-87 atoms confined in a harmonic trap
with frequency $\omega_{\mathrm{ho} = 2\pi \times 100}$ Hz.

<details>
<summary>Solution</summary>

For a harmonic trap, the effective density of states is
$g(\varepsilon) = \varepsilon^2/(2\hbar^3\omega_{\mathrm{ho}^3)}$. The critical temperature in a
harmonic trap is:

$$
k_BT_c = \hbar\omega_{\mathrm{ho}\left(\frac{N}{\zeta(3)}\right)^{1/3}}
$$

$$
k_BT_c = (1.055 \times 10^{-34})(2\pi \times 100)\left(\frac{10^4}{1.202}\right)^{1/3}
$$

$$
= (6.63 \times 10^{-32})(20.1) = 1.33 \times 10^{-30}\,\mathrm{J}
$$

$$
T_c = \frac{1.33 \times 10^{-30}}{1.381 \times 10^{-23}} \approx 9.6 \times 10^{-8}\,\mathrm{K} \approx 96\,\mathrm{nK}
$$

This is consistent with the 1995 BEC experiments by Cornell and Wieman (JILA) and Ketterle (MIT),
who achieved BEC at temperatures of a few hundred nanokelvin. $\blacksquare$

</details>

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "5_bose Einstein Condensation", "url": "https://physics.wyattau.com/2-thermal-physics/bose-einstein-condensation"}]
}
</script>

### Key Relationships

<div class="table-wrap">

| Quantity | Expression | Physical Meaning |
| ---------- | ------------ | ------------------ |
| Critical temperature | $T_c = \frac{2\pi\hbar^2}{mk_B}\left(\frac{n}{\zeta(3/2)}\right)^{2/3}$ | Onset of macroscopic occupation |
| Condensate fraction | $\frac{N_0}{N} = 1 - (T/T_c)^{3/2}$ | Order parameter below $T_c$ |
| Energy below $T_c$ | $U \propto Nk_B T_c (T/T_c)^{5/2}$ | Deviates from equipartition |
| Heat capacity | $C_V \propto T^{3/2}$ below $T_c$ | Signature of BEC phase |
| [de Broglie wavelength](/glossary/) | $\lambda_{\text{th}} = h/\sqrt{2\pi m k_B T}$ | BEC occurs when $n\lambda_{\text{th}}^3 \approx 2.612$ |

</div>

### Common Pitfalls

1. **BEC is not a classical condensation:** BEC is a purely quantum phenomenon driven by Bose statistics, not by interparticle interactions. An ideal Bose gas condenses, whereas a classical gas would not.
2. **Finite-size effects:** The critical temperature derived assumes the thermodynamic limit ($N \to \infty$, $V \to \infty$, $n$ fixed). For finite traps with $N \sim 10^4$, there are corrections of order $N^{-1/3}$.
3. **Dimensionality matters:** In 2D, the density of states is constant and the integral for $N_{\text{ex}}$ diverges at $\mu = 0$ only logarithmically. Strict BEC does not occur in 2D uniform gases (Mermin--Wagner--Hohenberg theorem).
4. **Interactions modify $T_c$:** Repulsive interactions slightly suppress $T_c$ relative to the ideal gas prediction. The shift is $\Delta T_c/T_c \propto (n^{1/3}a_s)$, where $a_s$ is the scattering length.

### Applications

- **Atom lasers:** A BEC releases coherent matter waves, analogous to an optical laser. Coherence lengths exceeding 1 mm have been demonstrated.
- **Precision measurement:** BEC interferometry measures gravitational [acceleration](/glossary/), rotations, and fundamental constants with extreme sensitivity.
- **Superfluid helium:** Liquid $^4$ He below 2.17 K exhibits superfluidity, with approximately 10% of atoms in the condensate (strongly interacting, unlike the ideal gas model).
- **Quantum simulation:** Optical lattices loaded with BEC simulate the Hubbard model, enabling studies of quantum phase transitions.
- **Slow light:** Electromagnetically induced transparency in BEC reduces light speed to metres per second.

### Connections to Other Topics

- **Superconductivity:** The BCS ground state is a condensate of Cooper pairs (composite bosons). The BCS--BEC crossover connects fermionic pairing to molecular BEC.
- **Quantum field theory:** BEC is an example of spontaneous symmetry breaking, the $U(1)$ phase symmetry of the matter field is broken, giving rise to a Goldstone mode (Bogoliubov phonon).
- **Statistical mechanics:** The BEC transition is a textbook example of a phase transition driven purely by statistics, requiring no interactions.

### Summary Table: Ideal Bose Gas vs Ideal Fermi Gas

<div class="table-wrap">

| Property | Bose Gas | Fermi Gas |
| ---------- | ---------- | ----------- |
| Statistics | $\langle n_i \rangle = (e^{\beta(\epsilon_i-\mu)} - 1)^{-1}$ | $\langle n_i \rangle = (e^{\beta(\epsilon_i-\mu)} + 1)^{-1}$ |
| $\mu$ constraint | $\mu \leq \epsilon_0$ | $\mu$ unrestricted (can be positive at $T=0$) |
| $T=0$ state | All particles in ground state | Filled up to $\epsilon_F$ |
| Low-$T$ heat capacity | $C_V \propto T^{3/2}$ | $C_V \propto T$ |
| Phase transition | BEC at $T_c$ | No phase transition |
| High-$T$ limit | Maxwell--Boltzmann | Maxwell--Boltzmann |

</div>

## Intuition

Bose-Einstein condensation is the ultimate quantum overcrowding. When bosonic atoms are cooled below a critical temperature, their thermal de Broglie wavelengths overlap, and a macroscopic fraction collapses into the single lowest-energy quantum state. Unlike a classical gas, where particles are distinguishable and distribute across energies, bosons are indistinguishable and happily occupy the same state. The condensate fraction grows as temperature drops, like snow accumulating on the ground. BEC is a purely statistical phenomenon requiring no interparticle interactions, making it a textbook example of phase transition driven solely by quantum mechanics.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Compute the condensate fraction at $T = T_c/2$ from the ideal-gas law $N_0/N = 1 - (T/T_c)^{3/2}$, and state what the other third is doing.
2. (E) A rubidium cloud's condensate forms at $400\,\text{nK}$ at density $n$. Compute the new $T_c$ if the cloud is compressed to $8$ times the density, and state the scaling used.
3. (M) Show that the excited states' capacity saturates below $T_c$: derive $N_\text{ex} \propto T^{3/2}$ from the chemical potential's pinning to the ground state, and explain where every additional atom goes.
4. (M) State the chemical potential below $T_c$ in the ideal model, and decide how atom-atom interactions spoil the ideal answer.
5. (H) Trap: "Photons cannot Bose-condense because they have no mass." Decide whether the conclusion is right, diagnose why the stated reason is wrong, and name the system where photon condensation was demonstrated.
6. (M) Compute the condensate fraction at $T = T_c/10$, and decide what limits pushing the temperature further.
7. (M) State the ideal model's condensate fraction at $T = 0$, and decide how atom-atom interactions change it.
8. (H) The prediction took seventy years to realise (1925 to 1995). Identify the two experimental walls, and name the cooling machine that solved both.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: Bose statistics photons certainly obey; ask instead whether a
photon's *number* is conserved when the walls absorb and re-emit, and
what that does to $\mu$.

Slot 8: the two walls are density and temperature: the cloud needs
$n$ large enough that $T_c$ exceeds the nanokelvin floor, and it must
not solidify on the way down.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $N_0/N = 1 - (1/2)^{3/2} = 1 - 0.354 \approx 0.65$: two thirds
condensed, one third in the excited cloud. The excited fraction
scales as $(T/T_c)^{3/2}$, so halving temperature removes about
two-thirds of the thermal population, not half.

**2.** $T_c \propto n^{2/3}$, so eightfold density multiplies $T_c$ by
$8^{2/3} = 4$: the new transition is $1.6\,\mu\text{K}$. Compression
is the standard knob (the optical trap's potential is turned up),
which is why condensates are made at high density and then cooled.

**3.** At $\mu \to 0$ the excited states' capacity saturates:
$N_\text{ex} = \frac{V}{\lambda^3}\zeta(3/2) \propto T^{3/2}$, capped
because the exponential's $-1$ forbids packing more into the thermal
band. Below $T_c$, every atom beyond that ceiling drops into the
ground state: the condensate is the overflow, and its fraction
$1 - (T/T_c)^{3/2}$ is the overflow's share.

**4.** $\mu = 0$ exactly (pinned to the ground-state energy) in the
ideal thermodynamic-limit gas. Interactions shift it slightly negative
(mean-field repulsion raises the ground state's energy, so $\mu$
sits at a small positive value inside the condensate), which is why
real condensates' fractions sit a few per cent below the ideal
prediction and why Gross-Pitaevskii theory exists.

**5.** The conclusion is right at ordinary conditions, the reason is
wrong. Photons obey Bose statistics perfectly; what blocks condensation
is that their *number is not conserved*: walls absorb and re-emit
photons, so $\mu \to 0$ and no macroscopic ground-state pile-up can
build. The demonstration (2010, dye-filled optical cavity) conserved
the photon number by making the cavity losses slow compared with the
thermalisation, and tuned the effective mass via the dye's
refractive index: photon condensation exists where number is
engineered to be conserved.

**6.** $N_0/N = 1 - (0.1)^{3/2} \approx 0.97$: ninety-seven per cent
condensed. The limit is not temperature but time: at $T_c/10$ the
remaining thermal cloud evaporates slowly, and further cooling trades
atoms (three-body recombination losses grow with density) for
fraction, a losing trade below about $0.2\,T_c$.

**7.** The ideal model predicts $N_0/N \to 1$ exactly at $T = 0$.
Interactions deplete it: the atoms' mutual repulsion ejects a few per
cent of the condensate into the quantum-depleted cloud even at zero
temperature (Hugenholtz-Pines shifts, quantum depletion), so real
condensates plateau near $99\%$, and the depletion is measured, not
assumed.

**8.** Wall one: density. $T_c \propto n^{2/3}$ demands $n \sim
10^{20}\,\text{m}^{-3}$ at nanokelvin $T_c$, and dilute atomic vapours
at that density recombine into solids unless held in vacuum. Wall two:
cooling. Reaching below $T_c$ needs evaporative cooling inside a
magnetic trap, a machine that selectively boils off the hottest atoms
while the trap holds the rest. The magneto-optical trap plus
evaporative cooling solved both, and Cornell, Wieman, and Ketterle
shared the 2001 Nobel for the condensate itself. (Provenance:
Einstein's 1925 prediction; the 1995 rubidium and sodium
realisations.)

</div>
</details>

:::

## Cross-References

- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: Bose-Einstein statistics are derived from the grand canonical ensemble for particles with integer spin.
- **[The Grand Canonical Ensemble](/2-thermal-physics/the-grand-canonical-ensemble/)**: The grand canonical ensemble is the natural framework for deriving Bose-Einstein and Fermi-Dirac distributions.
- **[Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)**: The contrast between Bose and Fermi statistics leads to fundamentally different low-temperature behaviours.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
- [Fluctuation-Dissipation Theorem](/2-thermal-physics/fluctuation-dissipation-theorem/)
