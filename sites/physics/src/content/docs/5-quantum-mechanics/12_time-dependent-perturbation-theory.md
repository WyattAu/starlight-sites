---

date: 2026-07-23T21:57:32+01:00
title: Time-Dependent Perturbation Theory
tags:
  - Physics
  - University
description: "Time-dependent perturbation theory: first-order transition amplitudes, Fermi's Golden Rule and why the density of final states appears, energy"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "5 Quantum Mechanics", "url": "https://physics.wyattau.com/5-quantum-mechanics"}, {"name": "12_time Dependent Perturbation Theory", "url": "https://physics.wyattau.com/5-quantum-mechanics/time-dependent-perturbation-theory"}]
}
</script>

## Recall prompts

Attempt these from memory *before* reading.

- Write Fermi's Golden Rule. What does each factor mean?
- Why does a density of final states appear at all?
- What is the selection rule for electric dipole transitions, and where does it
  come from?
- Does a *static* perturbation cause transitions between non-degenerate states?
- What did Einstein have to assume to get the $A$ coefficient?

Check your answers against the text. Prompt 4 is the one that reveals what
"time-dependent" is doing in the title: a constant perturbation cannot cause
transitions at all.

## Motivation: energy conservation is a long-time limit

Time-independent perturbation theory asks how energy levels *shift*.
Time-dependent perturbation theory asks a different question: how does a state
*change*? The two are not variants of one method, because the answer to the
second is about rates, and rates need something to be conserved.

**A constant perturbation causes no transitions.** If $\hat{V}$ does not depend
on time, then in the interaction picture the amplitude for $|i\rangle \to |f\rangle$ is

$$
c_f(t) = -\frac{i}{\hbar}V_{fi}\int_0^t e^{i\omega_{fi}t'}\,\mathrm{d}t'
= -\frac{i}{\hbar}V_{fi}\,e^{i\omega_{fi}t/2}\,
\frac{2\sin(\omega_{fi}t/2)}{\omega_{fi}},
$$

which is peaked at $\omega_{fi} = 0$ and oscillates elsewhere. For long times,
$\left|\frac{\sin(\omega t/2)}{\omega/2}\right|^2 \to 2\pi t\,\delta(\omega)$:
the probability grows *linearly* with $t$ only at $\omega_{fi} = 0$, and
vanishes elsewhere. That linear growth is what "a rate" means, and it is why
the Golden Rule has a $t$ in its derivation and no $t$ in its answer.

**Energy conservation is not assumed; it emerges.** The $\delta(\omega_{fi})$
above is the statement that a transition only happens when the perturbation
supplies exactly the energy difference. For a *finite* time the peak has width
$\sim 1/t$, so energy conservation holds only to within $\hbar/t$ -- and short
pulses really do drive nominally off-resonant transitions. That is not an
approximation to correct; it is physics.

**The density of states is what makes the rate finite.** For a discrete final
state the probability oscillates forever. Summing over a continuum replaces the
square of a sinc by a smooth density $\rho(E_f)$, and that is the whole
difference between a Rabi oscillation and a decay.

### 12.1 Fermi's Golden Rule

For a time-dependent perturbation $\hat{V}(t) = \hat{V}\,e^{-i\omega t}$ applied to an initial state
$|i\rangle$, the transition rate to a continuum of final states $|f\rangle$ is:

$$
\Gamma_{i \to f} = \frac{2\pi}{\hbar}|\langle f|\hat{V}|i\rangle|^2\rho(E_f)
$$

Where $\rho(E_f)$ is the density of final states at energy $E_f = E_i + \hbar\omega$.

**Derivation.** Using first-order time-dependent perturbation theory, the transition amplitude to
state $|f\rangle$ is:

$$
c_f(t) = -\frac{i}{\hbar}\int_0^t \langle f|\hat{V}|i\rangle\,e^{i\omega_{fi}t'}\, dt'
$$

For a sinusoidal perturbation at frequency $\omega$:

$$
|c_f|^2 = \frac{|\langle f|\hat{V}|i\rangle|^2}{\hbar^2}\frac{\sin^2[(\omega_{fi} - \omega)t/2]}{(\omega_{fi} - \omega)^2/4}
$$

In the long-time limit, $\sin^2(xt)/x^2 \to 2\pi t\,\delta(x)$ Giving:

$$
\frac{|c_f|^2}{t} = \frac{2\pi}{\hbar^2}|\langle f|\hat{V}|i\rangle|^2\,\delta(E_f - E_i - \hbar\omega)
$$

Summing over all final states with density $\rho(E_f)$:

$$
\Gamma = \int \frac{d|c_f|^2}{dt}\,\rho(E_f)\,dE_f = \frac{2\pi}{\hbar}|\langle f|\hat{V}|i\rangle|^2\rho(E_f) \quad \blacksquare
$$

### 12.2 Selection Rules for Electric Dipole Transitions

The electric dipole matrix element:

$$
\langle f|\hat{\mathbf{d}}|i\rangle = -e\langle f|\mathbf{r}|i\rangle
$$

For hydrogen-like atoms, the selection rules are:

- $\Delta l = \pm 1$ (parity change required)
- $\Delta m = 0, \pm 1$ (for $z$, $x \pm iy$ polarisation respectively)
- $\Delta n$ unrestricted

The transition rate for $2p \to 1s$ in hydrogen:

$$
A_{2p \to 1s} = \frac{\omega^3}{3\pi\varepsilon_0\hbar c^3}|\langle 1s|e\mathbf{r}|2p\rangle|^2
$$

With $|\langle 1s|z|2p, m=0\rangle| = \frac{2^7\sqrt{2}}{3^5}a_0$ This gives
$A_{2p \to 1s} \approx 6.3 \times 10^8$ s$^{-1}$Corresponding to a lifetime $\tau \approx 1.6$ ns.

### 12.3 Spontaneous Emission and Einstein Coefficients

The **Einstein $A$ coefficient** (spontaneous emission rate) is related to the $B$ coefficient
(stimulated emission/absorption):

$$
A_{21} = \frac{\hbar\omega^3}{\pi^2 c^3}B_{21}
$$

This relation, derived by Einstein in 1917 using thermodynamic arguments (detailed balance in a
blackbody radiation field), was one of the first indications that spontaneous emission requires
quantum electrodynamics.

<details>
<summary>Worked Example 11.1: Selection Rules for Hydrogen</summary>

Consider the transition $3d \to 1s$ in hydrogen. Is this an allowed E1 transition?

The matrix element involves the integral
$\langle n'l'm'|\mathbf{r}|nlm\rangle = \langle 1,0,0|r_q|3,2,m\rangle$ where $r_q$ is a spherical
tensor component.

By the Wigner--Eckart theorem and parity selection rules:

- $\Delta l = 0 - 2 = -2 \neq \pm 1$: **forbidden for E1**

The $3d \to 1s$ transition can proceed via:

- **E2 (electric quadrupole):** $\Delta l = 0, \pm 2$ Rate $\sim \alpha(kR)^2$ times slower than E1
- **M1 (magnetic dipole):** requires $\Delta l = 0$ Not applicable here
- **Two-[photon](/glossary/) decay:** $3d \to 2p \to 1s$ (two successive E1 transitions)

The $3d \to 2p$ transition ($\Delta l = -1$) is E1-allowed and dominates, with
$A_{3d \to 2p} \sim 6.4 \times 10^7$ s$^{-1}$.

</details>

### 12.4 The Driven Two-Level System: Rabi's Formula

The Golden Rule (§12.1) computes a rate, and a rate is meaningful only while
the transition probability stays small: the derivation assumes the initial
state is never significantly depleted. Between two discrete states driven by
a strong field that assumption fails visibly, because population leaves,
returns, and leaves again. That system is exactly solvable, and the solution
is Rabi's formula: the single most used result in coherent control, NMR, and
qubit physics.

**Setup.** Let $|a\rangle$ and $|b\rangle$ be eigenstates of $\hat{H}_0$ with
$E_b - E_a = \hbar\omega_0 > 0$, driven by a classical periodic perturbation
oscillating at frequency $\omega$ and coupling the two states with matrix
element $V_{ba} = \langle b|\hat{V}|a\rangle$:

$$
\hat{V}(t) = V_{ba}\,\cos(\omega t)\,
\bigl(|b\rangle\langle a| + |a\rangle\langle b|\bigr).
$$

The two-level truncation is licensed by resonance: the drive is tuned near
one transition, and every other level is off-shell by an energy so large
that its amplitude never accumulates. Expand the state in
$|a\rangle, |b\rangle$, insert into the Schrödinger equation, and each
amplitude equation acquires factors oscillating at $\omega_0 \pm \omega$.
Near resonance ($|\omega - \omega_0| \ll \omega_0$) the term at
$\omega_0 + \omega$ oscillates too fast to build anything up and is dropped.
That is the **rotating wave approximation** (RWA), and it is controlled by a
sharp condition: the dropped counter-rotating term can only matter when the
drive strength approaches the transition frequency itself, which is the
breakdown flagged in the pitfalls below. Write $\Delta = \omega - \omega_0$
for the detuning and $\Omega = |V_{ba}|/\hbar$ for the drive strength in
frequency units. The coupled amplitudes become

$$
i\,\dot{c}_b = \frac{V_{ba}}{2\hbar}\,e^{-i\Delta t}\,c_a,
\qquad
i\,\dot{c}_a = \frac{V_{ab}}{2\hbar}\,e^{i\Delta t}\,c_b .
$$

**Solving.** Remove the residual fast phases with
$c_b = e^{-i\Delta t/2}\,\beta$ and $c_a = e^{i\Delta t/2}\,\alpha$. The
amplitudes then obey equations with constant coefficients, whose matrix has
eigenvalues $\pm\hbar\Omega_R/2$ with

$$
\Omega_R = \sqrt{\Delta^2 + \Omega^2}
$$

the **generalised Rabi frequency**. Starting from $c_a(0) = 1$,
$c_b(0) = 0$, the solution is
$c_b(t) = -i\,\dfrac{\Omega}{\Omega_R}\,
\sin\!\left(\dfrac{\Omega_R t}{2}\right) e^{-i\Delta t/2}$, so the
transition probability is Rabi's formula:

$$
P_{a \to b}(t) = \frac{\Omega^2}{\Omega^2 + \Delta^2}\,
\sin^2\!\left(\frac{\Omega_R t}{2}\right).
$$

**Where the sine comes from.** Differentiating the first amplitude equation
and substituting the second gives
$\ddot{\beta} + i\Delta\,\dot{\beta} + (\Omega^2/4)\,\beta = 0$, a
harmonic-oscillator equation with a gyroscopic term. The trial
$\beta \propto e^{i\lambda t}$ yields
$\lambda = (-\Delta \pm \Omega_R)/2$, and the initial conditions select the
half-angle sine with the ceiling factor $\Omega^2/\Omega^2 + \Delta^2$. The
structure is worth noticing: the drive couples the states, the detuning
dephases them, and the flopping rate is the quadrature sum of the two
competing scales.

**The resonant limit.** At $\Delta = 0$ the population flops completely:
$P_{a \to b} = \sin^2(\Omega t/2)$ reaches 1 at the **$\pi$ pulse** time
$t = \pi/\Omega$ and returns to 0 at $2\pi/\Omega$. A $\pi/2$ pulse leaves
the system in an equal superposition, the standard preparation step in NMR
and in qubit gate sequences. Short times agree with first order:
$\sin^2(\Omega t/2) \simeq (\Omega t/2)^2$, exactly the
$|V_{ba}|^2t^2/4\hbar^2$ that §12.1's amplitude gives on resonance. The
difference appears the moment population becomes appreciable: first order
keeps growing without bound while the exact solution turns over. Probability
is conserved between exactly two states, so no prediction that exceeds 1 can
be believed. And the two-level problem is worth honouring well beyond
atomic physics: any pair of near-degenerate levels with a coupling between
them forms the same system, from the ammonia inversion doublet behind the
maser to avoided crossings in quantum wells, so the formula is reused
wherever two levels meet a drive.

**Off resonance.** At detuning $\Delta \neq 0$ the population still
oscillates but never completes: the ceiling is
$\Omega^2/(\Omega^2 + \Delta^2) < 1$, and the flopping runs faster, at rate
$\Omega_R$. For $|\Delta| \gg \Omega$ the motion shrinks to small rapid
wiggles, the perturbative regime where first order is honest. The resonance
peak in $\Delta$ has width of order $\Omega$: the stronger the drive, the
wider the peak (**[power](/glossary/) broadening**), which is why strongly driven
spectroscopy cannot resolve fine detunings.

**A concrete scale.** Drive the sodium D line ($\lambda = 589$ nm,
lifetime $\tau \approx 17$ ns) with a laser of intensity $I$. The resonant
Rabi frequency is $\Omega = d\,E_0/\hbar$ with dipole moment
$d \approx 3.0 \times 10^{-29}$ C$\cdot$m and field amplitude
$E_0 = \sqrt{2I/c\varepsilon_0}$; at $I = 10^4$ W/m$^2$ this gives
$\Omega \approx 2.5 \times 10^8$ s$^{-1}$, so a $\pi$ pulse takes about
12 ns, under the lifetime. The hierarchy that makes the whole section
consistent is $\Omega \ll \omega_0$ (the RWA, satisfied by eight orders of
magnitude here, since $\omega_0 \approx 3.2 \times 10^{14}$ s$^{-1}$) and
$\Omega \gtrsim 1/\tau$ (flopping wins the race against spontaneous decay,
which is the entire art of coherent control).

**Seeing the flopping.** Rabi's molecular beam method (1938) measured
nuclear magnetic moments by driving resonant flopping in a field sweep, and
NMR is the same formula with $\omega_0$ in the megahertz band. On single
trapped ions the oscillation is watched directly: fluorescence from the
excited state traces $P(t)$ as a decaying oscillation once spontaneous
emission is added, damped Rabi flopping, and the steady state it settles
into is what limits optical pumping efficiency. Qubit gates (§8 of
[quantum mechanics II](/5-quantum-mechanics/quantum-mechanics-ii/)) are
calibrated $\pi$ pulses, and their leading error is simply the detuning
error of the ceiling factor.

**Relation to the Golden Rule.** The two results are one physics in two
limits. Rabi's formula is exact for a single discrete final state:
probability sloshes back and forth forever because it has nowhere to settle.
The Golden Rule is the first-order result for a continuum of final states in
the long-time limit: summing the sinc-squared peak over the density
$\rho(E_f)$ converts the oscillation into irreversible linear growth.
Weak drive and short times recover first order; one discrete target forces
the full resummation; a continuum replaces the resummation with a rate.
Landau-Zener physics (interleaving problem 6) is the same dichotomy for a
swept, rather than oscillating, level crossing.

:::note[Quick check]

1. (E) Write the generalised Rabi frequency in terms of the detuning and the drive strength.
2. (E) On exact resonance, how long must the drive act to invert the two-level system completely, and how long to return it?
3. (M) Show that Rabi's formula collapses to the first-order amplitude prediction at short times, and locate where the two part company.
4. (M) Estimate the detuning at which the maximum transfer probability drops to one half, for fixed drive strength.
5. (M) Explain why the exact solution stays bounded while the first-order amplitude grows without limit.
6. (H) Derive the rotating-frame amplitude equations from the coupled Schrödinger equation, and state the condition that licenses dropping the counter-rotating term.
7. (H) Explain how the flopping of a single driven pair becomes the Golden Rule's irreversible rate when the final states form a continuum.
8. (H) Describe what the dropped counter-rotating term does once it is no longer negligible, and name the regime where that matters.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slots 3 and 4 want limits, not derivations: expand the sine for slot 3,
maximise the ceiling factor for slot 4. The trap vocabulary names the
tempting substitution.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Omega_R = \sqrt{\Delta^2 + \Omega^2}$ with $\Delta$ the detuning and $\Omega = |V_{ba}|/\hbar$; it is the actual flopping rate once detuning is included. **2.** Inversion takes $t = \pi/\Omega$ (the $\pi$ pulse); the population is back where it started at $2\pi/\Omega$, and half that prepares an equal superposition. **3.** For $t \ll 1/\Omega$, $\sin^2(\Omega t/2) \simeq (\Omega t/2)^2$, reproducing $|V_{ba}|^2t^2/4\hbar^2$; they diverge once the probability approaches unity, where the truncated series has nothing left to expand around. **4.** The ceiling $\Omega^2/(\Omega^2 + \Delta^2)$ halves at $|\Delta| = \Omega$: the half-width of the resonance equals the drive itself, the power-broadening statement. **5.** Probability is conserved between exactly two states, so the exact $P$ can never exceed 1; the perturbation series resums into a sine whose turning points no finite truncation can represent. **6.** Remove the explicit oscillation with $c_b = e^{-i\Delta t/2}\beta$, $c_a = e^{i\Delta t/2}\alpha$; discarding $e^{\pm i(\omega_0 + \omega)t}$ requires $\Omega \ll \omega_0 + \omega$, a drive far weaker than the transition frequency. **7.** Sum the sinc-squared transition probability over the density of states in the long-time limit: overlapping peaks turn the lineshape into a delta function and the sloshing into a constant rate (§12.1). **8.** Bloch-Siegert shifts and off-resonant coupling through the counter-rotating field; visible for ultrastrong driving, where $\Omega$ is no longer small against $\omega_0$, and handled by Floquet methods.

The trap is quoting the Golden Rule rate for a single discrete final state: with only one target the population must return, so the rate concept itself fails and Rabi's formula is the correct replacement.

</div>
</details>

:::

### 12.5 The Adiabatic Theorem and Berry Phase

**Parameters that move.** Let the Hamiltonian depend on parameters
$\mathbf{R}(t)$ (a width, a field strength, a field direction) with
instantaneous eigenstates $|n(\mathbf{R})\rangle$ and eigenvalues
$E_n(\mathbf{R})$. If $\mathbf{R}$ changes from $\mathbf{R}_i$ to
$\mathbf{R}_f$ slowly enough, the adiabatic theorem says a system started in
$|n\rangle$ stays in $|n\rangle$: it ends in the instantaneous eigenstate
with the same index, carrying only phases, and makes no transitions. The
sudden approximation (§3.9) is the opposite limit and preserves the state
vector instead; keeping the two straight matters, and the contrast is worked
out below.

**The condition.** "Slowly enough" is comparative, not absolute. It says the
eigenvectors reshape more slowly than the Bohr frequency that the gap sets:

$$
\hbar\,\bigl|\langle m(t)|\partial_t n(t)\rangle\bigr|
\ll |E_m(t) - E_n(t)| \qquad (m \neq n),
$$

or, after differentiating $\langle m|\hat{H}|n\rangle$ with respect to time,

$$
\frac{\hbar\,\bigl|\langle m|\dot{\hat{H}}|n\rangle\bigr|}
{(E_m - E_n)^2} \ll 1 .
$$

The two forms are the same statement: for $m \neq n$,
$\langle m|\dot{\hat{H}}|n\rangle = (E_n - E_m)\,
\langle m|\partial_t n\rangle$. Small gaps are where adiabaticity dies,
regardless of how gentle the sweep looks in calendar time.

**The expanding box.** Take an infinite square well of width $w(t)$,
slowly widened from $w_0$. The instantaneous eigenstates and energies are

$$
\psi_n(x; w) = \sqrt{\tfrac{2}{w}}\,
\sin\!\left(\frac{n\pi x}{w}\right),
\qquad
E_n(w) = \frac{n^2\pi^2\hbar^2}{2mw^2}.
$$

The eigenvectors reshape on the timescale $w/\dot{w}$, and the fastest
relevant Bohr frequency is $(E_2 - E_1)/\hbar = 3\pi^2\hbar/2mw^2$, so the
condition reads $\dot{w}/w \ll 3\pi^2\hbar/2mw^2$. When it holds, a system
prepared in level $n$ is still in level $n$ of the wider box: the quantum
number is frozen while the energy falls as $1/w^2$. Freeze the index
instead of the state vector and compare with §3.9's sudden expansion, where
the [wave function](/glossary/) cannot adjust and its probability is redistributed over
the new eigenbasis.

A numerical feel for how generous the condition is. For an electron in a
nanometre box the fastest Bohr period is a few femtoseconds, so a wall
moving on microsecond timescales is adiabatic by nine orders of magnitude;
adiabaticity is the easy limit in most table-top settings, and the hard
direction, suddenness, needs shocks or ultrafast pulses. The slow limit has
thermodynamic content too: as the box widens, $E_n \propto 1/w^2$ falls, so
adiabatic expansion cools the particle without ever letting it leave level
$n$, the quantum version of the gas expansion a refrigerator exploits.

**The conserved action.** The classical adiabatic invariant
([§10.4 in Hamiltonian
mechanics](/1-classical-mechanics/hamiltonian-mechanics-advanced-topics/))
is the action $J = \oint p\,dx$. The box makes it computable: a level-$n$
particle has $p_n = n\pi\hbar/w$, and the round trip spans $2w$, so

$$
J = 2w\,p_n = 2n\pi\hbar = n h .
$$

The width cancels against the [momentum](/glossary/): $J$ is conserved exactly because
$n$ is frozen, and $E_n = J^2/8mw^2$ then follows. This is the quantum
adiabatic theorem and the classical invariant saying the same thing, which
is why slow change in either theory preserves the quantised action rather
than the energy.

**The extra phase.** The exact solution during a slow change is

$$
|\psi(t)\rangle = \sum_n c_n\,
e^{i\gamma_n(t)}\,
e^{-\frac{i}{\hbar}\int_0^t E_n(t')\,dt'}\,
|n(\mathbf{R}(t))\rangle .
$$

The second exponential is the dynamical phase, expected from stationary
states. The first is not: it survives even when the parameters return to
their starting values, so all the dynamical phase cancels. For a closed
loop $C$ in parameter space the leftover is

$$
\gamma_n(C) = i\oint_C \langle n(\mathbf{R})|\nabla_{\mathbf{R}}\,
n(\mathbf{R})\rangle\cdot d\mathbf{R},
$$

the **Berry phase**, or geometric phase. It is gauge-invariant modulo
$2\pi$ and depends only on the geometry of the path, not on how fast it is
traversed.

The integrand has a field-theoretic reading. Define the Berry connection
$\boldsymbol{\mathcal{A}}_n(\mathbf{R}) =
i\langle n(\mathbf{R})|\nabla_{\mathbf{R}} n(\mathbf{R})\rangle$, so
$\gamma_n = \oint \boldsymbol{\mathcal{A}}_n \cdot d\mathbf{R}$; by Stokes'
theorem the loop integral is the flux of the Berry curvature
$\boldsymbol{\mathcal{B}}_n = \nabla_{\mathbf{R}} \times
\boldsymbol{\mathcal{A}}_n$ through the surface the loop spans. That
curvature behaves like an effective magnetic field living in parameter
space, with degeneracy points as its monopole sources, and the phase counts
the field lines through the loop. This is also why the phase survives loop
deformation: shifting the loop changes the spanning surface, but the flux
trapped between the loop and the monopole does not change.

For the expanding box it vanishes: real eigenvectors of a
one-parameter family have $\langle n|\partial_w n\rangle = 0$ identically
(normalisation makes it a total derivative of $\langle n|n\rangle$), so a
single parameter swept out and back carries no geometric phase. Loops, not
lines, are what accumulate it.

**The spin example.** The canonical vehicle is spin half in a magnetic
field of fixed magnitude $B$ whose direction $\hat{\mathbf{n}}(t)$ is
slowly steered, the Hamiltonian of §7.4's precession with a moving axis. The
two sheets $E_{\pm} = \pm\mu B$ split except at $B = 0$, and for a closed
cone of solid angle $\Omega_s$,

$$
\gamma_{\pm} = \mp\tfrac{1}{2}\,\Omega_s ,
$$

half the swept solid angle, with opposite signs on the two sheets. The
result is measured by neutron interferometry, and it is the analogue of a
charge circling a magnetic monopole: for this problem the monopole sits at
the degeneracy point $B = 0$, where the two sheets meet.

**Conical intersections.** The monopole picture is literal in molecules.
Two electronic surfaces that meet linearly at a degeneracy in nuclear
coordinate space, $E_{\pm} \sim \pm\sqrt{x^2 + y^2}$, form a conical
intersection; encircling it flips the sign of the electronic wave function,
$\gamma = \pi$ mod $2\pi$. Deform the loop as much as you like: as long as
it does not cross the apex, the phase is unchanged, which is what makes it
topological rather than merely geometric. Photochemistry uses this
routinely, because reaction paths that wind around a conical intersection
carry an observable sign flip that no purely dynamical calculation with the
wrong topology reproduces. The same geometry organises modern band theory:
Bloch wave functions carry Berry curvature through momentum space, the
anomalous Hall conductivity of a filled band is its flux, and graphene's
Dirac cones are conical intersections whose winding number protects the
band touching against weak perturbations.

**Adiabatic versus sudden.** Sudden change ($\tau \ll \hbar/\Delta E$)
freezes the state vector: the outcome probabilities are overlaps with the
new eigenstates, $P_n = |\langle n_{\text{new}}|\psi_{\text{old}}\rangle|^2$.
Adiabatic change ($\tau$ long against every gap) freezes the quantum
number: the state rides its eigenvector wherever the parameters take it.
The two limits preserve different objects, which is why an instantaneously
expanded box spreads one eigenfunction over many levels while a slowly
expanded box spreads it over none. Energy tells the regimes apart as well:
a sudden expansion leaves $\langle H\rangle$ unchanged because the wall
never does [work](/glossary/) on the particle, while the adiabatic expansion lowers the
energy to $E_n(w_f)$, and the difference is exactly the work the slowly
receding wall extracted. Between them sits the Landau-Zener
crossing, where the sweep rate competes directly with the minimum gap and
the transition probability interpolates exponentially between the limits.

:::note[Quick check]

1. (E) State the adiabatic condition in gap form, relating $|E_m - E_n|$ to how fast the eigenvectors change.
2. (E) For the slowly widened box, what is preserved and what falls as $1/w^2$?
3. (M) Compute the conserved action $\oint p\,dx$ for the expanding box, and connect it to the classical adiabatic invariant.
4. (M) Show that the expanding box carries no Berry phase, and identify the property of the eigenvectors responsible.
5. (M) Evaluate the Berry phase for spin half in a field whose direction sweeps a closed cone of solid angle $\Omega_s$.
6. (H) Derive $\langle m|\partial_t n\rangle = \langle m|\dot{\hat{H}}|n\rangle/(E_n - E_m)$ for $m \neq n$, and use it to restate the condition in $\dot{\hat{H}}$ form.
7. (H) Contrast what is frozen in a sudden versus an adiabatic expansion of the same box, and give the quantity that distributes population in the sudden case.
8. (H) Explain why the $\pi$ Berry phase of a conical intersection survives loop deformation, and what would destroy it.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slots 2 and 3 share one object: the frozen quantum number. Slot 8 is
topology, not geometry; deformations that avoid the apex cannot change it.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\hbar|\langle m|\partial_t n\rangle| \ll |E_m - E_n|$ for every $m \neq n$: the eigenvector must reshape slowly against the gap's Bohr frequency, so near-degeneracies break sweeps that are slow on any clock. **2.** The index $n$ is frozen; each level's energy $E_n \propto 1/w^2$ falls as the box widens while the state continues to ride its own eigenfunction. **3.** $J = \oint p\,dx = 2w\,p_n = 2n\pi\hbar$: width against momentum cancels. This is EBK quantisation, the quantum counterpart of the classical invariant held fixed under slow parameter change. **4.** With a single real parameter the connection vanishes identically, $\langle n|\partial_w n\rangle = \tfrac{1}{2}\partial_w\langle n|n\rangle = 0$; real one-parameter eigenvectors cannot accumulate geometric phase, which needs a loop. **5.** $\gamma_{\pm} = \mp\Omega_s/2$: the two sheets take opposite signs, each half the swept solid angle, the interferometrically measured signature. **6.** Differentiate $\langle m|\hat{H}|n\rangle = E_n\langle m|n\rangle$ and use orthonormality of the instantaneous set; the eigenvalue terms cancel, and substituting converts the gap form into the $\dot{\hat{H}}$ form. **7.** Sudden: the state vector freezes and $P_n = |\langle n_{\text{new}}|\psi_{\text{old}}\rangle|^2$ spreads it over many new levels. Adiabatic: $n$ freezes instead. The overlap against the changed basis is exactly what the sudden limit needs. **8.** The phase counts encirclements of the apex, a winding number in parameter space; any loop homotopic to the original still gives $\pi$ mod $2\pi$. Crossing the degeneracy, or not closing the loop, destroys it.

The trap is treating a slow sweep as automatically adiabatic: the condition compares eigenvector reshaping against the gap, so a gentle sweep through a near-degeneracy still dumps population, the Landau-Zener regime.

</div>
</details>

:::

### Key Relationships

<div class="table-wrap">

| Formula | Name | Application |
|---------|------|-------------|
| $\Gamma_{i\to f} = \frac{2\pi}{\hbar}\|\langle f\|\hat{V}\|i\rangle\|^2\rho(E_f)$ | Fermi's Golden Rule | Transition rate to continuum |
| $\Delta l = \pm 1$, $\Delta m = 0, \pm 1$ | E1 selection rules | Electric dipole transitions |
| $A_{21} = \frac{\hbar\omega^3}{\pi^2 c^3}B_{21}$ | Einstein relation | Connects spontaneous/stimulated rates |
| $\|c_f\|^2 = \frac{\|\langle f\|\hat{V}\|i\rangle\|^2}{\hbar^2}\frac{\sin^2[(\omega_{fi}-\omega)t/2]}{(\omega_{fi}-\omega)^2/4}$ | Rabi formula | Transition probability for discrete states |

</div>

### Common Pitfalls

1. **Fermi's Golden Rule requires a continuum:** For transitions between discrete states (e.g., two bound states in an atom), the Rabi formula must be used. The density of states $\rho(E_f)$ in FGR ensures energy conservation is satisfied with finite probability.
2. **First-order perturbation fails for strong fields:** When the Rabi frequency $\Omega = |\langle f|\hat{V}|i\rangle|/\hbar$ is comparable to the detuning, higher-order effects (AC Stark shift, Rabi oscillations) become important.
3. **Selection rules are not absolute:** Forbidden transitions can proceed via higher multipole orders (E2, M1) or multiphoton processes, albeit at slower rates. A transition is truly forbidden only when all contributing channels vanish.
4. **The rotating wave approximation (RWA):** Dropping counter-rotating terms requires $|\omega - \omega_{fi}| \ll \omega + \omega_{fi}$. For very strong fields or ultrastrong coupling, the RWA breaks down.

### Applications

- **Laser cooling:** Doppler cooling relies on repeated absorption--spontaneous emission cycles, with each cycle reducing atomic momentum by $\hbar k$.
- **Optical pumping:** Polarised light selectively populates magnetic sublevels via dipole selection rules, preparing spin-polarised atomic samples.
- **Quantum optics:** Spontaneous emission is the fundamental source of decoherence in quantum optical systems, limiting qubit lifetimes in cavity QED.
- **Spectroscopy:** Fermi's Golden Rule underlies the interpretation of absorption spectra, photoemission, and inelastic scattering cross sections.
- **Photovoltaics:** The solar cell efficiency limit (Shockley--Queisser) derives from detailed balance between absorption and spontaneous emission.

### Connections to Other Topics

- **Quantum electrodynamics:** Spontaneous emission is not predicted by non-relativistic quantum mechanics alone, it requires coupling to the quantised electromagnetic field vacuum.
- **Scattering theory:** The $T$-matrix formalism generalises FGR to higher orders. The optical theorem ($\sigma_{\text{tot}} = (4\pi/k)\,\text{Im}\,f(0)$) relates the forward scattering amplitude to the total cross section.
- **Solid-state physics:** Fermi's Golden Rule describes electron--phonon scattering, carrier relaxation, and exciton decay in semiconductors.

### Additional Worked Example: Photoionisation Rate

**Problem.** A hydrogen atom in the ground state is illuminated by monochromatic light at $\lambda = 50$ nm, well above the ionisation threshold (13.6 eV). Estimate the photoionisation rate using Fermi's Golden Rule.

**Solution.** The dipole matrix element for $1s \to$ continuum is approximately $\langle \epsilon_p | e\mathbf{r} | 1s \rangle \sim ea_0$. The density of continuum states at photoelectron energy $\epsilon = \hbar\omega - 13.6$ eV:

$$
k = \sqrt{2m\epsilon}/\hbar, \quad \rho(\epsilon) = \frac{V m k}{(2\pi)^3 \hbar^2} d\Omega
$$

The photoionisation cross section near threshold is $\sigma \approx 6.3 \times 10^{-18}$ cm$^2$ for hydrogen. At intensity $I = 10^{12}$ W/m$^2$, the rate $\Gamma = \sigma I / (\hbar\omega) \approx 10^{14}$ s$^{-1}$, complete ionisation occurs within femtoseconds for intense fields.

### Summary Table: Transition Types

<div class="table-wrap">

| Transition | Selection Rules | Rate | Typical Timescale |
| ------------ | ---------------- | ------ | ------------------- |
| Electric dipole (E1) | $\Delta l = \pm 1$, $\Delta m = 0,\pm 1$ | $A \sim 10^7$--$10^9$ s$^{-1}$ | ns |
| Magnetic dipole (M1) | $\Delta l = 0$, $\Delta s = \pm 1$ (spin-flip) | $A \sim 10^3$ s$^{-1}$ | $\mu$s--ms |
| Electric quadrupole (E2) | $\Delta l = 0, \pm 2$ | $A \sim 10^{-3}$--$10$ s$^{-1}$ | ms--s |
| Two-photon | No parity constraint | $A \propto I^2$ | Depends on intensity |
| Forbidden (all channels) | None allowed | $A = 0$ | Metastable if no decay path |

</div>

## Intuition

Time-dependent perturbation theory treats external influences as small disturbances to a quantum system. When a system is subjected to a time-varying field, transitions between energy levels become possible. The transition rate depends on how much the perturbation overlaps with the initial and final states, measured by matrix elements. Fermi's golden rule packages this into a simple formula: the transition rate is proportional to the square of the matrix element times the density of final states. This explains atomic transitions, photon absorption, and spontaneous emission, forming the basis of spectroscopy and laser physics.

## Counterexamples worth knowing by name

<div class="table-wrap">

| Claim | True? | Counterexample |
| ----- | ----- | -------------- |
| Fermi's Golden Rule applies to any transition | no | it requires a continuum of final states; between two bound states the system Rabi-oscillates instead |
| The transition rate is constant from $t = 0$ | no | it is linear at first and only becomes constant after a transient of order $\hbar/\Delta E$ |
| A static perturbation causes transitions | no | $\int e^{i\omega_{fi}t'}\,\mathrm{d}t'$ vanishes for long times unless $\omega_{fi} = 0$, i.e. unless the states are degenerate |
| Spontaneous emission follows from the Schrodinger equation | no | a time-dependent potential couples to a classical field, which cannot produce spontaneous emission; Einstein had to *postulate* the $A$ coefficient from detailed balance |
| Selection rules are absolute | no | they are selection rules for the dipole approximation; electric quadrupole and magnetic dipole transitions are weaker but real, and "forbidden" lines are observed in astrophysics |
| Energy conservation is exact in a finite process | no | it holds to within $\Delta E \sim \hbar/t$; short pulses drive off-resonant transitions routinely |
| Stronger perturbation always gives a larger transition rate | no | beyond the perturbative regime the population oscillates (Rabi) and the rate concept stops applying |

</div>

The fourth row is the most important and is usually glossed. Spontaneous
emission cannot be derived from a classical field coupled to a quantum atom --
a classical field has no vacuum fluctuations to stimulate it. Einstein got the
$A$ coefficient in 1917 by demanding detailed balance with the (derivable) $B$
coefficient and the Planck spectrum, and that argument is still the cleanest
route to it.

The last row is the boundary of the method: once the perturbation is strong
enough to move appreciable population, "rate" is the wrong concept and the
oscillation is the physics.

## Where the research frontier is

- **Strong-field and attosecond physics.** Fields intense enough to ionise with
  many photons, or short enough to resolve electron motion, sit outside
  perturbation theory entirely. Above-threshold ionisation and high-harmonic
  generation are the standard phenomena.
- **Floquet engineering.** Periodic driving creates effective Hamiltonians with
  band structures that the undriven system does not have, which is now used to
  realise topological phases on demand.
- **Cavity QED and the Purcell effect.** Spontaneous emission is not a fixed
  property of an atom: putting it in a cavity changes the density of states and
  so changes the rate. That is the Golden Rule with an engineered $\rho$.
- **Landau-Zener transitions.** A swept two-level crossing has an exact
  solution, and it is the building block for adiabatic quantum computing and
  for control protocols in qubits.
- **Quantum control.** Shaped pulses that drive a system to a chosen target
  state, with the pulse found by optimisation rather than intuition.

## Interleaving problems

Mix these with [approximation
methods](/5-quantum-mechanics/approximation-methods/), [angular
momentum](/5-quantum-mechanics/angular-momentum-and-the-hydrogen-atom/),
[operators](/5-quantum-mechanics/operators-and-observables/), [Series and
Limits](https://mathematics.wyattau.com/3-real-analysis/series/) and
[Thermodynamics and Statistical
Mechanics](/2-thermal-physics/thermodynamics-and-statistical-mechanics/).

1. (Series and limits.) Show that
   $\left|\frac{\sin(\omega t/2)}{\omega/2}\right|^2 \to 2\pi t\,\delta(\omega)$
   as $t \to \infty$ in the sense of distributions, by integrating against a
   test function. Identify where the factor of $2\pi$ comes from.
2. (Operators.) Show that the dipole matrix element
   $\langle f|\hat{\mathbf{r}}|i\rangle$ vanishes unless $l_f = l_i \pm 1$, by
   writing $\hat{\mathbf{r}}$ in spherical coordinates and using the
   properties of spherical harmonics. Which quantum number is *not* constrained,
   and why?
3. ([Angular momentum](/glossary/).) A photon carries one unit of angular momentum. Show that
   this is what makes $\Delta l = \pm 1$ a *conservation* statement rather than
   merely a selection rule, and explain what happens for $\Delta l = \pm 2$.
4. (Thermal physics.) Einstein's argument: given the $B$ coefficient and the
   Planck spectrum, derive the $A$ coefficient from detailed balance. Then
   explain what quantum mechanics adds that classical electrodynamics cannot
   supply.
5. (Approximation methods.) A perturbation that is constant in time but switched
   on suddenly at $t = 0$ is *not* time-independent in this sense. Show that it
   causes transitions, and explain how a sudden switch supplies energy.
6. (Research.) The Landau-Zener formula gives the transition probability for a
   linearly swept two-level crossing. Derive it, state the adiabatic limit, and
   explain why the result is exact rather than perturbative.

## Cross-References

- **[Wave Functions and the Schrodinger Equation](/5-quantum-mechanics/wave-functions-and-the-schrodinger-equation/)**: Time-dependent perturbation theory builds on the Schrodinger equation for time evolution.
- **[Operators and Observables](/5-quantum-mechanics/operators-and-observables/)**: Matrix elements of operators determine transition rates and selection rules.
- **[Angular Momentum and the Hydrogen Atom](/5-quantum-mechanics/angular-momentum-and-the-hydrogen-atom/)**: Angular momentum theory provides the selection rules for electric dipole transitions.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Angular Momentum and the Hydrogen Atom](/5-quantum-mechanics/angular-momentum-and-the-hydrogen-atom/)
- [Approximation Methods](/5-quantum-mechanics/approximation-methods/)
- [Density Functional Theory: Conceptual Overview](/5-quantum-mechanics/density-functional-theory-conceptual-overview/)
- [Historical Motivation](/5-quantum-mechanics/historical-motivation/)
