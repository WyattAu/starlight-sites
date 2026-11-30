---

date: 2026-07-23T21:57:32+01:00
title: "The Debye Model of Solids"
tags:
  - Physics
  - University
description: 'The treats all atoms as independent quantum oscillators with the same frequency . Comprehensive educational content coverage with definitions and practice problems.'
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "16_the Debye Model Of Solids", "url": "https://physics.wyattau.com/2-thermal-physics/16_the-debye-model-of-solids"}]
}
</script>

**History.** Einstein's 1907 solid was the first application of quantum ideas to matter: quantised oscillators made the specific heat fall at low temperature where classical equipartition demanded the constant $3Nk_B$ of Dulong-Petit. But Walther Nernst's low-temperature measurements around 1910-1911 exposed the model's wrong shape: experiments showed a power law, not an exponential freeze-out. Peter Debye's 1912 fix treated the lattice as a continuum of sound waves with a cutoff chosen to fit exactly $3N$ modes, and the $T^3$ law emerged from the $\omega^2$ density of states. The phonon concept was born in that calculation.

**Ponder (attempt the exponent).** Experiment says $C_V \propto T^3$ at low temperature; Einstein's model gives an exponential. Attempt to find which structural feature of the mode spectrum decides the low-temperature shape: what does a solid do at temperature $T$ when its spectrum has a gap (Einstein) versus a continuum reaching zero (Debye)?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The exponent lives in the low-frequency density of states. With a single gap at $\omega_E$, modes freeze out exponentially: $C \propto e^{-\theta_E/T}$. With a continuum $g(\omega) \propto \omega^2$ reaching zero, only modes with $\hbar\omega \lesssim k_B T$ stay excited: their count scales as the phase-space volume of a ball of radius $k_B T/\hbar$ in $k$-space, $\propto T^3$. The gapless acoustic spectrum is the entire fix: no fine-tuning, just topology of the dispersion at $\omega = 0$.

</div>
</details>

### 16.1 From Einstein to Debye

The **Einstein model** treats all atoms as independent quantum oscillators with the same frequency
$\omega_E$:

$$
C_V = 3Nk_B\left(\frac{\theta_E}{T}\right)^2 \frac{e^{\theta_E/T}}{(e^{\theta_E/T} - 1)^2}
$$

Where $\theta_E = \hbar\omega_E/k_B$. This correctly predicts $C_V \to 0$ as $T \to 0$ but gives
$C_V \propto e^{-\theta_E/T}$ at low $T$, whereas experiments show $C_V \propto T^3$.

The **Debye model** treats the lattice vibrations as a continuum of phonon modes with a cutoff
frequency $\omega_D$:

$$
g(\omega) = \frac{3V\omega^2}{2\pi^2 v_s^3} \quad \text{for} \ 0 \leq \omega \leq \omega_D
$$

Where $v_s$ is the average sound speed. The cutoff is determined by the total number of modes:

$$
\int_0^{\omega_D} g(\omega)\,d\omega = 3N \implies \omega_D = v_s(6\pi^2 N/V)^{1/3}
$$

### 16.2 Debye Specific Heat

The internal energy:

$$
E = \int_0^{\omega_D} \frac{\hbar\omega}{e^{\beta\hbar\omega} - 1}\, g(\omega)\, d\omega = \frac{3V\hbar}{2\pi^2 v_s^3}\int_0^{\omega_D} \frac{\omega^3}{e^{\beta\hbar\omega} - 1}\, d\omega
$$

With $x = \hbar\omega/k_BT$ and $\theta_D = \hbar\omega_D/k_B$ (Debye temperature):

$$
E = 9Nk_BT\left(\frac{T}{\theta_D}\right)^3 \int_0^{\theta_D/T} \frac{x^3}{e^x - 1}\, dx
$$

The specific heat:

$$
C_V = 9Nk_B\left(\frac{T}{\theta_D}\right)^3 \int_0^{\theta_D/T} \frac{x^4 e^x}{(e^x - 1)^2}\, dx
$$

**Low-temperature limit** ($T \ll \theta_D$):

$$
C_V = \frac{12\pi^4}{5}Nk_B\left(\frac{T}{\theta_D}\right)^3 \propto T^3
$$

**High-temperature limit** ($T \gg \theta_D$): $C_V \to 3Nk_B$ (Dulong--Petit).

<details>
<summary>Worked Example 16.1: Debye Temperature of Aluminum</summary>

Aluminum has $M = 27$ g/mol, $\rho = 2.70$ g/cm$^3$, $v_s \approx 6420$ m/s.

$$
n = \frac{\rho N_A}{M} = \frac{2.70 \times 10^3 \times 6.022 \times 10^{23}}{27 \times 10^{-3}} = 6.02 \times 10^{28} \text{ m}^{-3}
$$

$$
\omega_D = v_s(6\pi^2 n)^{1/3} = 6420 \times (6\pi^2 \times 6.02 \times 10^{28})^{1/3}
$$

$$
= 6420 \times (3.56 \times 10^{30})^{1/3} = 6420 \times 1.526 \times 10^{10} = 9.80 \times 10^{13} \text{ rad/s}
$$

$$
\theta_D = \frac{\hbar\omega_D}{k_B} = \frac{1.055 \times 10^{-34} \times 9.80 \times 10^{13}}{1.38 \times 10^{-23}} \approx 748 \text{ K}
$$

The experimental value is $\theta_D \approx 428$ K. The discrepancy arises from the oversimplified
single sound-speed approximation.

</details>

### 16.3 Mean Sound Speed

In real solids, longitudinal and transverse waves have different speeds. The Debye model uses an
**average sound speed** $v_s$ defined by:

$$
\frac{3}{v_s^3} = \frac{1}{v_L^3} + \frac{2}{v_T^3}
$$

where $v_L$ is the longitudinal speed and $v_T$ is the transverse speed. This accounts for one
longitudinal mode and two transverse modes per wavevector.

### 16.4 Comparison of Einstein and Debye Models

The Einstein model fails at low temperatures because it assumes all oscillators have the same
frequency, so only the exponentially small high-energy tail contributes. The Debye model correctly
captures the $T^3$ law because the density of states $g(\omega) \propto \omega^2$ means that low-
frequency (acoustic) modes have vanishing excitation energy.

At high temperatures, both models converge to the Dulong--Petit value $3Nk_B$.

**Ponder (attempt the cutoff).** Debye counts modes with the continuum integral $g(\omega) = 3V\omega^2/2\pi^2 v_s^3$ up to a cutoff $\omega_D$ chosen so the total comes to exactly $3N$. Attempt to derive $\omega_D$ from that condition, and name the physics the cutoff stands in for.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\int_0^{\omega_D} g\, d\omega = \frac{V \omega_D^3}{2\pi^2 v_s^3} = 3N$ gives $\omega_D = v_s (6\pi^2 N/V)^{1/3}$, equivalently $k_D = (6\pi^2 n)^{1/3}$: one allowed wavelength per atom, $\lambda_D$ comparable to the lattice spacing. The cutoff replaces the discrete Brillouin zone of the real crystal: beyond $k_D$ the continuum picture double-counts modes that the discrete lattice cannot support, since sound waves shorter than the atomic spacing have no meaning in the crystal.

</div>
</details>

### 16.5 Debye Frequency and Wavevector

The Debye wavevector $k_D$ is related to the Debye frequency by $\omega_D = v_s k_D$. The
corresponding Debye wavelength $\lambda_D = 2\pi/k_D$ is comparable to the interatomic spacing.

The Debye temperature $\theta_D$ is a material property that correlates with the melting point and
elastic constants. Materials with stiff bonds and light atoms (like diamond) have high $\theta_D$.
Soft materials (like lead) have low $\theta_D$.

### 16.6 Thermal Conductivity and Phonon Transport

Debye's model also describes thermal transport. The lattice thermal conductivity is:

$$
\kappa = \frac{1}{3} C_V v_s \ell
$$

where $\ell$ is the phonon mean free path. At low temperatures, $\ell$ is limited by boundary
scattering; at high temperatures, by umklapp processes.

### 16.7 Practice Problems

**Problem 1.** Estimate the Debye temperature of copper given: density $\rho = 8.96$ g/cm$^3$,
molar mass $M = 63.55$ g/mol, and $v_s \approx 4700$ m/s.

**Problem 2.** Show that in the high-temperature limit, the Debye specific heat reduces to the
Dulong-Petit law $C_V = 3Nk_B$.

_Solution._ For $T \gg \theta_D$, $x \ll 1$ in the integral, so $e^x \approx 1 + x$ and
$x^4 e^x/(e^x - 1)^2 \approx x^2$. The integral $\int_0^{\theta_D/T} x^2\, dx \approx
\frac{1}{3}(\theta_D/T)^3$. Then $C_V = 9Nk_B (T/\theta_D)^3 \cdot \frac{1}{3}(\theta_D/T)^3 =
3Nk_B$. $\blacksquare$

**Problem 3.** At what temperature does the Debye specific heat of aluminum reach 90% of its
classical value? (Hint: use the Debye temperature $\theta_D = 428$ K.)

**Problem 4.** Derive the exact $T^3$ coefficient
$\frac{12\pi^4}{5} Nk_B / \theta_D^3$ by evaluating $\int_0^\infty \frac{x^4 e^x}{(e^x - 1)^2}\, dx$
using the known value $\int_0^\infty \frac{x^3}{e^x - 1}\, dx = \pi^4/15$.

### 16.8 The Debye Model for Specific Heat of Graphite

Graphite has highly anisotropic sound speeds due to its layered structure. The in-plane speed is
$v_{\parallel} \approx 23,000$ m/s, while the out-of-plane speed is $v_{\perp} \approx 1,600$ m/s.
This leads to a modified density of states and a different low-temperature behavior. The Debye
temperature of graphite along different crystallographic directions can differ by a factor of 10.

### 16.9 Beyond the Debye Model

The Debye model assumes a linear dispersion relation $\omega = v_s k$, which holds only for
acoustic phonons at long wavelengths. Real phonon dispersion curves have optical branches and
flatten near the Brillouin zone boundary. More accurate models include:

- **Born-von Kármán model:** Treats atoms as coupled oscillators with nearest-neighbor forces,
  giving realistic dispersion curves.
- **First-principles DFT calculations:** Compute phonon spectra directly from the electronic
  structure, giving the most accurate heat capacities.

### 16.10 Summary

- The Einstein model predicts $C_V \propto e^{-\theta_E/T}$ at low $T$, failing experimentally.
- The Debye model introduces a cutoff frequency $\omega_D$ and density of states $g(\omega) \propto \omega^2$.
- Low $T$: $C_V \propto T^3$ (Debye $T^3$ law). High $T$: $C_V \to 3Nk_B$ (Dulong-Petit).
- The Debye temperature $\theta_D$ is a material constant determined by sound speed and atomic density.
- The model is accurate for monatomic crystals but has limitations for anisotropic and polyatomic materials.

**Problem 5.** Diamond has $\theta_D \approx 2230$ K (very high due to strong bonds and light carbon
atoms). Compute the specific heat of diamond at 100 K, 300 K, and 500 K using the Debye model.

**Problem 6.** Show that in the low-temperature limit, the Debye model gives
$U = \frac{3\pi^4}{5} Nk_B T (T/\theta_D)^3$ by evaluating the integral $\int_0^\infty x^3/(e^x - 1)\, dx = \pi^4/15$.

## Intuition

The Debye model treats a crystal like a box of sound waves. At low temperatures, only long-wavelength vibrations are excited, like a drum that can only produce deep bass notes. The T^3 law for specific heat reflects the three-dimensional density of phonon states. At high temperatures, every mode is equally excited, giving the classical Dulong-Petit result. The Debye temperature marks the crossover: below it, quantum effects freeze out modes; above it, classical behavior emerges. The model succeeds because phonons are the natural excitations of a crystal lattice.

## Common Mistakes

**Mistake 1: Applying the Einstein model at low temperatures instead of the Debye model**
The Einstein model predicts $C_V \propto e^{-\theta_E/T}$ at low temperatures, which decays exponentially and fails to match the experimentally observed $T^3$ power law. The Debye model correctly captures the $T^3$ behavior because its density of states $g(\omega) \propto \omega^2$ allows low-frequency acoustic modes to contribute. Use the Debye model for thermal properties of crystals below their Debye temperature.

**Mistake 2: Confusing the Debye cutoff frequency with the optical phonon frequency**
The Debye frequency $\omega_D$ is an artificial cutoff imposed to match the total number of modes ($3N$), not a physical phonon frequency. Real crystals have optical branches with higher frequencies that the Debye model ignores. The Debye temperature $\theta_D$ is an effective parameter that averages over all branches using a single sound speed.

**Mistake 3: Forgetting to account for longitudinal and transverse modes separately**
The average sound speed $v_s$ used in the Debye model must account for both longitudinal and transverse phonon branches. The correct formula is $3/v_s^3 = 1/v_L^3 + 2/v_T^3$, reflecting one longitudinal and two transverse modes per wavevector. Using only the longitudinal speed overestimates $\theta_D$ and gives incorrect specific heat values.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Compute the Debye cutoff for copper ($v_s \approx 3.8\,\text{km/s}$, $n = 8.5\times10^{28}\,\text{m}^{-3}$): the angular frequency $\omega_D = v_s(6\pi^2 n)^{1/3}$ and the temperature $\theta_D = \hbar\omega_D/k_B$.
2. (E) Compute the low-temperature heat capacity of one mole of an insulating crystal with $\theta_D = 300\,\text{K}$ at $T = 4\,\text{K}$, and compare with the classical Dulong-Petit value $3R$.
3. (M) Derive the $T^3$ exponent from the Debye integral: at $T \ll \theta_D$ the upper limit runs to infinity, the integral converges to $4\pi^4/15$, and $C_V = \frac{12\pi^4}{5}Nk_B(T/\theta_D)^3$. Show each step.
4. (M) Einstein's model suppresses low-temperature heat capacity exponentially, Debye's as a power law. Compute the Einstein suppression factor at $T = \theta_E/10$ and decide which model the insulating crystals' measured $C \propto T^3$ vindicates.
5. (H) Trap: "The Debye model assumes one constant sound velocity for modes whose wavelength is two lattice spacings, so the model is wrong for real crystals and the measured $\theta_D$ is meaningless." Diagnose what is true, what is the wrong conclusion, and why the low-temperature limit is exact anyway.
6. (M) Compute the mean sound speed from one longitudinal and two transverse branches with $v_L = 5.0\,\text{km/s}$ and $v_T = 3.0\,\text{km/s}$, using $3/v_s^3 = 1/v_L^3 + 2/v_T^3$.
7. (M) Derive the exponent from the phase-space dimension: show a $d$-dimensional crystal's low-temperature heat capacity scales as $T^d$, and state what a two-dimensional crystal's phonon contribution would be.
8. (H) Synthesis: a metal's low-temperature heat capacity is $C = \gamma T + A T^3$. Design the measurement that separates the electron and phonon contributions, and compute $\theta_D$ from $A = 0.60\,\text{mJ/(mol K}^4)$.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: at $T \ll \theta_D$ only long-wavelength acoustic modes are
thermally excited, and long wavelengths are exactly where the sound
velocity is measured. Ask which part of the model the measurement
actually tests.

Slot 8: plot $C/T$ against $T^2$; the electronic term becomes the
intercept and the phonon term the slope.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\omega_D = v_s(6\pi^2 n)^{1/3} = 3800 \times (5.03\times10^{30}
)^{1/3} \approx 3800 \times 1.72\times10^{10} \approx 6.5\times10^{13}\,
\text{rad/s}$, so $\theta_D = \hbar\omega_D/k_B \approx 5.0\times10^2\,
\text{K}$. Verification: copper's measured $\theta_D \approx 343\,
\text{K}$, same order; the residual gap is the single-speed
approximation the worked example dissects.

**2.** $C_V = \frac{12\pi^4}{5}Nk_B(T/\theta_D)^3 = 1948 \times (4/300)^3
\approx 4.6\times10^{-3}\,\text{J/(mol K)}$, about $5000$ times smaller
than Dulong-Petit's $25\,\text{J/(mol K)}$: at $4\,\text{K}$ the
crystal is a quantum object, and the $T^3$ law is why cryogenic
calorimetry maps phonon spectra.

**3.** The steps: at $T \ll \theta_D$ extend the upper limit of
$\int_0^{\theta_D/T} \frac{x^4 e^x}{(e^x-1)^2}dx$ to infinity (the
integrand dies exponentially past a few $x$), evaluate the standard
integral $\int_0^\infty \frac{x^4e^x}{(e^x-1)^2}dx = \frac{4\pi^4}{15}$,
and collect constants: $C_V = \frac{12\pi^4}{5}Nk_B(T/\theta_D)^3$. The
$T^3$ is the acoustic phase space: modes within energy $kT$ of zero
occupy a sphere in momentum space whose volume grows as $T^3$.

**4.** Einstein at $T = \theta_E/10$: every oscillator's contribution
carries the factor $(\theta_E/T)^2 e^{\theta_E/T}/(e^{\theta_E/T}-1)^2
\approx (10)^2 e^{-10} \approx 4.5\times10^{-2}$ per mode scaled by the
$\theta_E/T^2$ prefactor, but the dominant behaviour is the exponential
$e^{-10} \approx 4.5\times10^{-5}$ suppression: Einstein's crystals go
to zero too fast. Debye's continuum gives $T^3$, and the insulators'
measured $T^3$ (every pure crystal, from KCl to sapphire) vindicates
Debye's gapless acoustic spectrum: real crystals have modes of
arbitrarily small energy.

**5.** True: the constant-velocity assumption is the flawed part, and it fails at the zone edge
(real dispersions bend, optical branches exist, and the copper worked
example's $748$-against-$428\,\text{K}$ gap shows it). Wrong conclusion:
the measured $\theta_D$ is meaningless. At low temperature only
long-wavelength acoustic modes are excited, and there the sound
velocity is exact; the fitted $\theta_D$ is therefore a *low-temperature
acoustic* parameter, well-defined and material-physical. The model's
domain (K1's lesson, A1's rule) covers the measurement it is used for.

**6.** $1/v_s^3 = 1/125 + 2/27 = 0.008 + 0.0741 = 0.0821\,
(\text{km/s})^{-3}$, so $v_s^3 = 12.2$ and $v_s \approx 2.3\,\text{km/s}$:
the two transverse branches outvote the one longitudinal, dragging the
mean below the arithmetic mix, which is why the inverse-cube average and
not the arithmetic one enters $\theta_D$.

**7.** At low $T$, modes within $kT$ of zero occupy momentum-space
volume $\propto T^d$ (a $d$-ball), and each carries energy $\propto kT$:
so $U \propto T^{d+1}$ and $C \propto T^d$. Three dimensions give the
famous $T^3$; a two-dimensional crystal would give $T^2$; the exponent
counts dimensions, which is why graphite (quasi-2D layers) showed
anomalous exponents historically and why the measurement of the
exponent measures the dimensionality.

**8.** The design: measure $C$ at several low temperatures and plot
$C/T$ against $T^2$. Then $C/T = \gamma + AT^2$: the intercept reads
the electron mass $\gamma$, the slope reads the phonon coefficient $A
= \frac{12\pi^4}{5}R/\theta_D^3$. For $A = 0.60\,\text{mJ/(mol K}^4)$:
$\theta_D^3 = \frac{1948 \times 8.314}{6.0\times10^{-4}} \approx
2.7\times10^7$, so $\theta_D \approx 300\,\text{K}$. The separation is
why every modern calorimeter reports $\gamma$ and $\theta_D$ as a pair:
electrons and phonons contribute on different powers of the same axis.
(Provenance: the standard $\gamma$-$\theta_D$ plot of low-temperature
solid-state physics.)

</div>
</details>

:::

## Cross-References

- [Thermodynamic Response Functions](/2-thermal-physics/17_thermodynamic-response-functions/) -- The heat capacity $C_V$ derived from the Debye model is an example of the response functions treated in that chapter.
- [Ising Model and Mean-Field Theory](/2-thermal-physics/12_ising-model-and-mean-field-theory/) -- Both the Debye model and mean-field theory illustrate how simplified models capture essential physics of phase transitions and collective excitations.
- [Irreversible Thermodynamics and Fluctuations](/2-thermal-physics/19_irreversible-thermodynamics-and-fluctuations/) -- Phonon transport and thermal conductivity connect the equilibrium Debye model to irreversible thermodynamic processes.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/5_bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/7_classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/8_common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/4_fermi-gas-at-finite-temperature/)
