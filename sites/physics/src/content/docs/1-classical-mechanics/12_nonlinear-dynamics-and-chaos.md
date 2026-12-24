---

sources:
  - text: "Halliday, D., Resnick, R., & Walker, J. (2013). Fundamentals of Physics (10th ed.). Wiley."

date: 2026-07-23T21:57:32+01:00
title: "Nonlinear Dynamics and Chaos"
tags:
  - Physics
  - University
description: "The logistic map is the simplest model of chaotic dynamics: Comprehensive educational content coverage with definitions, worked examples, and"
---
sources:
- text: "Halliday, D., Resnick, R., & Walker, J. (2013). Fundamentals of Physics (10th ed.). Wiley."

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "1 Classical Mechanics", "url": "https://physics.wyattau.com/1-classical-mechanics"}, {"name": "12_nonlinear Dynamics And Chaos", "url": "https://physics.wyattau.com/1-classical-mechanics/nonlinear-dynamics-and-chaos"}]
}
</script>

**History.** Henri Poincare discovered deterministic chaos in 1890, in the amended memoir for King Oscar II's prize on the three-body problem: a geometric error in the first version forced him to invent what is now called chaos theory on the way to the corrected one. Edward Lorenz rediscovered it in 1963 with twelve equations of atmospheric convection and the butterfly effect, and Robert May's 1976 Nature paper brought the logistic map to ecologists with the warning that simple models need not behave predictably.

### 11.1 The Logistic Map

The logistic map is the simplest model of chaotic dynamics:

$$
x_{n+1} = r\,x_n(1 - x_n), \quad 0 \leq x \leq 1
$$

- $0 \leq r \leq 1$: $x_n \to 0$ (extinction)
- $1 < r < 3$: Fixed point $x^* = 1 - 1/r$ (stable population)
- $3 < r < 3.449$: Period-2 cycle
- $3.449 < r < 3.544$: Period-4 cycle
- $r_c \approx 3.56995$: Onset of chaos (period doubling cascade)
- $r > r_c$: Chaotic regime (with periodic windows)

**Feigenbaum constants:** The ratio of successive bifurcation intervals converges to
$\delta = 4.669\ldots$ A universal constant for all period-doubling transitions.

**Ponder (attempt the prediction).** Iterate the logistic map x -> 4x(1-x) from two initial conditions differing by one part in a billion. Attempt to predict the state after fifty iterations, and then explain why every weather forecast shares the structural difficulty.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

After a few iterations the difference has amplified to the same scale as the values themselves (the map's Lyapunov exponent is positive: differences grow like 2 to the [power](/glossary/) of the iteration count), and the two trajectories occupy different halves of the interval. The prediction is not merely hard: it is impossible in principle past the Lyapunov time, because the initial condition's precision is finite. Lorenz's 1979 talk gave the phenomenon its name: does the flap of a butterfly's wings in Brazil set off a tornado in Texas?

</div>
</details>

### 11.2 Lyapunov Exponents

The **Lyapunov exponent** $\lambda$ measures the rate of exponential divergence of nearby
trajectories:

$$
|\delta x(t)| \sim e^{\lambda t}|\delta x(0)|
$$

- $\lambda < 0$: Trajectories converge (stable, periodic)
- $\lambda = 0$: Trajectories neither converge nor diverge (marginal)
- $\lambda > 0$: Trajectories diverge exponentially (chaos)

For the logistic map at $r = 4$: $\lambda = \ln 2 \approx 0.693$.

**Ponder (attempt the route to chaos).** Attempt to invent a route by which a simple forced system becomes chaotic: what must the forcing's frequency relationship to the natural frequency be for the motion to stay periodic, and what happens when it fails?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Periodic motion survives while the forcing locks to a harmonic of the natural frequency: frequency-locking. As the forcing strength grows, the locked states destabilise through period-doubling cascades (each doubling an infinite sequence converging at a universal rate, Feigenbaum's delta = 4.669), and beyond the cascade the motion never repeats: chaos. The route through period-doubling is universal across systems, which is Feigenbaum's discovery.

</div>
</details>

### 11.3 The Driven Damped Pendulum

The equation of motion for a driven damped pendulum:

$$
\ddot{\theta} + \gamma\dot{\theta} + \frac{g}{\ell}\sin\theta = A\cos(\omega_d t)
$$

For certain parameter ranges, this system exhibits deterministic chaos despite being described by a
simple differential equation. The transition to chaos occurs via the same period-doubling cascade as
the logistic map.

**Poincaré section:** By sampling the phase space $(\theta, \dot{\theta})$ at the driving frequency,
the chaotic attractor reveals its fractal structure.

<details>
<summary>Worked Example 11.1: Period Doubling in the Logistic Map</summary>

At $r = 3.2$ The logistic map has a stable period-2 cycle.

Starting from $x_0 = 0.2$:

$$
x_1 = 3.2 \times 0.2 \times 0.8 = 0.512
$$

$$
x_2 = 3.2 \times 0.512 \times 0.488 = 0.799
$$

$$
x_3 = 3.2 \times 0.799 \times 0.201 = 0.513
$$

$$
x_4 = 3.2 \times 0.513 \times 0.487 = 0.799
$$

The system settles into the cycle ${0.513, 0.799}$. The period-2 orbit has
$f(x^*) = f(f(x^*)) = x^*$ with $f(x) = rx(1-x)$.

To find the period-2 points analytically: solve $f(f(x)) = x$ while excluding the fixed points of
$f$:

$$
r^2 x(1-x)[1 - rx(1-x)] = x
$$

$$
r[r(1-x)(1 - rx + rx^2)] = 1
$$

At $r = 3.2$: the solutions are $x^* = 0.5130$ and $x^* = 0.7995$ Matching our numerical result.

</details>

### 11.4 The Double Pendulum: Chaos in Two Coordinates

The driven damped pendulum of Section 11.3 needed forcing and damping to leave periodicity
behind. The double pendulum -- a mass $m$ hanging from a massless rod of length $\ell$, with a
second mass $m$ hanging from that one on a second rod -- needs neither. Its motion follows from
a conservative Lagrangian in two coordinates $\theta_1, \theta_2$ (Section 3.5 of the
Lagrangian-mechanics chapter carries the full derivation), total energy is exactly conserved,
and at ordinary swing energies the motion is genuinely chaotic. It is the canonical mechanical
specimen of deterministic chaos: buildable on a desk, and for most students the first system in
which unpredictability is watched rather than computed.

**Where the chaos hides.** With both angles measured from the vertical:

$$
T = m\ell^2\dot\theta_1^2 + \tfrac{1}{2}m\ell^2\dot\theta_2^2
+ m\ell^2\dot\theta_1\dot\theta_2\cos(\theta_1 - \theta_2), \qquad
V = -mg\ell(2\cos\theta_1 + \cos\theta_2)
$$

The [kinetic energy](/glossary/) is off-diagonal: the two angular velocities couple through the factor
$\cos(\theta_1 - \theta_2)$, and that factor is where the nonlinearity concentrates. The
Euler-Lagrange equations are two coupled second-order nonlinear ODEs with no closed-form
solution. At small amplitude the coupling linearises ($\cos \to 1$, $\sin\theta \to \theta$)
and the two normal modes of the small-oscillation chapter emerge; at large amplitude nothing
linearises, and the machinery of Sections 11.1 and 11.2 takes over.

**Energy exchange.** Equal masses and lengths give the cleanest picture: energy sloshes between
the bobs. Launch the upper bob gently and the lower one can whip into full rotations while the
upper barely stirs; a few swings later the roles have swapped. The exchange is mediated by the
off-diagonal kinetic term, which transfers energy between the coordinates at a rate set by the
angle between the rods. The total is conserved throughout -- what is not conserved is which bob
happens to be carrying it, and that bookkeeping is what no formula tracks.

**Reading a demonstration honestly.** The bench experiment measures flip periods: the times
between successive rotations of the lower bob. Under nominally identical releases the flip
times scatter wildly and never repeat -- with launch precision of a degree or so, the
logarithm in $t_h$ grants only a couple of seconds of determinism before prediction decays to
noise. The scatter is not sloppy hands. It is the phenomenon: the same equations run twice
from digital initial conditions differing in the last stored digit reproduce the scatter
exactly, which is the cleanest laboratory statement that determinism and predictability are
different properties.

**Sensitivity and the Lyapunov exponent.** Section 11.2's definition applies unchanged: chaos
means the largest Lyapunov exponent $\lambda_1$ is positive, and two trajectories launched a
hair apart separate like $e^{\lambda_1 t}$ until the folding of phase space returns them to the
same geometry. The prediction horizon is
$t_h \approx \lambda_1^{-1}\ln(\Delta_{\mathrm{tol}}/\Delta_0)$, so better measurements buy only
logarithmic gains. Bench-top experiments with metre-scale rods measure $\lambda_1$ of order a
few per second at energetic swings: a fraction-of-a-degree uncertainty in the release angle
destroys any prediction of flip times within a couple of seconds, which is why the classroom
demonstration never repeats itself no matter how carefully it is launched.

**Basins of attraction.** Strictly, attraction requires dissipation -- with energy conserved
there is no attractor to settle onto. Add light damping at the pivots and two long-lived
outcomes compete: continued flipping versus decayed libration about the hanging state. Each
initial condition $(\theta_1, \dot\theta_1, \theta_2, \dot\theta_2)$ lands in exactly one basin,
but the basins interleave fractally: zooming into their common boundary reveals nested
structure at every scale, and numerical studies find boundaries with the Wada property, where a
single boundary point touches every basin at once. The practical consequence is sharper than
"hard to predict": at a given energy the outcome of a real release is effectively random, for
the finite precision of any laboratory launch falls amid boundary interleaving so fine that
outcome assignment is statistical. In a Poincare slice the boundary's dimension sits strictly
between one and two -- smooth enough to trace locally, fractal enough never to resolve.

**Why two coordinates are enough.** The pitfall list above notes that chaos needs phase space
with room to stretch and fold. A one-degree-of-freedom conservative system is integrable, and
the driven pendulum of Section 11.3 cheats by borrowing the forcing clock as a second
dimension. The double pendulum needs no such borrowing: two coordinates and their velocities
span a four-dimensional phase space, and the single conserved energy confines the motion to a
three-dimensional shell -- ample room for the horseshoe folding that produces a positive
$\lambda_1$. This is why the double pendulum, not the simple pendulum pushed to large
amplitude, is the minimal autonomous mechanical chaos specimen.

**The conservative counterpart.** Without damping the corresponding structure is the Poincare
section: at fixed energy the section shows regular islands -- quasiperiodic motion on invariant
tori -- immersed in a chaotic sea. Initial conditions in the sea diverge exponentially;
islands carry smooth quasiperiodic motion forever. The symplectic-structure chapter develops
this KAM picture in full; the double pendulum is its most concrete two-degree-of-freedom
example.

**The honest connection to small oscillations.** Chapter 7 derives two normal modes for this
very system. Those modes are the regular limit: at amplitudes where $\sin\theta \approx \theta$
and $\cos(\theta_1 - \theta_2) \approx 1$ hold, the linearised system is integrable, its motion
quasiperiodic on two fixed frequencies, all of its Lyapunov exponents zero. Chaos lives where
that linearisation fails. Both statements are true of the same apparatus; they apply at
different energies.

## Common Pitfalls (Additional)

1. **Euler angles have gimbal lock:** When $\theta = 0$ (or $\pi$), the angles $\phi$ and $\psi$
   become degenerate and cannot independently specify the orientation. This is the same gimbal lock
   problem encountered in navigation. For numerical simulations, use quaternions instead.

2. **Canonical transformations are not coordinate transformations:** A canonical transformation
   changes both coordinates and momenta in a way that preserves Hamilton's equations. Not every
   coordinate transformation $(q, p) \to (Q, P)$ is canonical. The test is whether the Poisson
   brackets ${Q_i, Q_j} = {P_i, P_j} = 0$ and ${Q_i, P_j} = \delta_{ij}$ are preserved.

3. **The adiabatic theorem requires slowness:** The adiabatic invariant $E/\omega$ is conserved only
   when $\dot{\omega}/\omega^2 \ll 1$ (the parameter changes slowly compared to the period). For
   sudden changes, the adiabatic theorem does not apply, and the energy change must be computed from
   the explicit time-dependent Hamiltonian.

4. **Chaos requires nonlinearity but not complexity:** The driven damped pendulum and the logistic
   map are among the simplest dynamical systems, yet they exhibit chaos. Chaos is a property of the
   dynamics, not the complexity of the equations. A three-dimensional autonomous system (or
   two-dimensional non-autonomous system) is the minimum for chaos.

5. **Liouville's theorem constrains but does not determine dynamics:** Liouville’s theorem says
   phase space volume is conserved, but it does not prevent phase space density from becoming
   filamented (stretched and folded). In fact, this filamentation is the mechanism behind mixing and
   ergodicity in Hamiltonian systems.

## Problems (Additional)

<details>
<summary>Problem 19: Euler's Equations for an Asymmetric Body</summary>

A rigid body with principal moments $I_1 = 1$, $I_2 = 2$, $I_3 = 3$ (in kg$\cdot$M$^2$) rotates
freely with initial angular [velocity](/glossary/) $\boldsymbol{\omega}(0) = (0.1, 0.5, 1.0)$ rad/s.

(a) Verify that $T$ and $L^2$ are conserved by computing them at $t = 0$.

(b) Use Euler's equations to find $\dot{\omega}_1, \dot{\omega}_2, \dot{\omega}_3$ at $t = 0$.

(c) Is the motion about the intermediate axis ($I_2$) stable? Predict the qualitative behaviour.

**Solution:**

(a)
$T = \frac{1}{2}(1 \times 0.01 + 2 \times 0.25 + 3 \times 1.00) = \frac{1}{2}(0.01 + 0.50 + 3.00) = 1.755$
J.

$L^2 = 1 \times 0.01 + 4 \times 0.25 + 9 \times 1.00 = 0.01 + 1.00 + 9.00 = 10.01$
(kg$\cdot$M$^2$/s$)^2$.

(b) $\dot{\omega}_1 = \frac{(I_2 - I_3)}{I_1}\omega_2\omega_3 = \frac{(2-3)}{1}(0.5)(1.0) = -0.5$
rad/s$^2$.

$\dot{\omega}_2 = \frac{(I_3 - I_1)}{I_2}\omega_3\omega_1 = \frac{(3-1)}{2}(1.0)(0.1) = 0.1$
rad/s$^2$.

$\dot{\omega}_3 = \frac{(I_1 - I_2)}{I_3}\omega_1\omega_2 = \frac{(1-2)}{3}(0.1)(0.5) = -0.0167$
rad/s$^2$.

(c) The initial $\omega_2 = 0.5$ is the largest component, so the rotation is predominantly about
the intermediate axis. Since $I_1 < I_2 < I_3$ Rotation about the intermediate axis is **unstable**
(tennis racket theorem). The body will exhibit periodic flipping, with $\omega_1$ and $\omega_3$
growing at the expense of $\omega_2$ Then reversing. This is the Dzhanibekov effect.

</details>

<details>
<summary>Problem 20: Hamilton--Jacobi for the Free Particle</summary>

(a) Solve the Hamilton--Jacobi equation for a free particle in one dimension: $H = p^2/(2m)$.

(b) Find the generating function $S(x, P, t)$ that transforms to constant [momentum](/glossary/) $P$.

(c) Show that the new coordinate $X = \partial S/\partial P = x - Pt/m$ (a freely moving
coordinate).

**Solution:**

(a) The Hamilton--Jacobi equation:

$$
\frac{1}{2m}\left(\frac{\partial S}{\partial x}\right)^2 + \frac{\partial S}{\partial t} = 0
$$

Separate variables: $S(x, t) = W(x) - Et$ where $E$ is the separation constant (energy).

$$
\frac{1}{2m}\left(\frac{dW}{dx}\right)^2 = E \implies W(x) = \pm\sqrt{2mE}\,x
$$

$$
S(x, E, t) = \pm\sqrt{2mE}\,x - Et
$$

(b) With $P = \sqrt{2mE}$ (identifying the new momentum with $\sqrt{2mE}$):

$$
E = P^2/(2m), \quad S(x, P, t) = Px - \frac{P^2}{2m}t
$$

(c) The new coordinate:

$$
X = \frac{\partial S}{\partial P} = x - \frac{P}{m}t
$$

The new Hamiltonian $K = H + \partial S/\partial t = P^2/(2m) - P^2/(2m) = 0$. All momenta and
energies are constant. The new coordinate evolves as $X = x_0 = \text{const}$ (the initial
position).

The original coordinate: $x = X + Pt/m = x_0 + v_0 t$ (uniform motion). $\checkmark$

</details>

## Intuition

Nonlinear dynamics reveals that deterministic systems can produce unpredictable behavior. In linear systems, small changes in initial conditions lead to small changes in outcomes. In chaotic systems, nearby trajectories diverge exponentially, making long-term prediction impossible despite perfect knowledge of the governing equations. The Lyapunov exponent quantifies this sensitivity: a positive exponent means chaos. Strange attractors are the geometric structures that chaotic trajectories settle onto, having fractal dimension. Poincare sections reduce continuous trajectories to discrete maps, revealing hidden order. The key insight is that chaos is not randomness but rather deterministic complexity, arising from the stretching and folding of phase space.

## Cross-References

- **[Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/)**: Hamiltonian mechanics provides the phase space framework for analyzing nonlinear dynamics and chaos.
- **[Hamiltonian Mechanics: Advanced Topics](/1-classical-mechanics/hamiltonian-mechanics-advanced-topics/)**: The KAM theorem and perturbation theory address the stability of Hamiltonian systems under perturbation.
- **[Small Oscillations and Normal Modes](/1-classical-mechanics/small-oscillations-and-normal-modes/)**: Linear stability analysis near [equilibrium](/glossary/) points provides the foundation for understanding chaotic behavior.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)

## Related in this track

- [Classical Field Theory](/1-classical-mechanics/classical-field-theory/)
- [Generalised Coordinates and Constraints](/1-classical-mechanics/generalised-coordinates-and-constraints/)
- [Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/)
- [Hamiltonian Mechanics: Advanced Topics](/1-classical-mechanics/hamiltonian-mechanics-advanced-topics/)

:::note[Quick check]

1. (E) Define the logistic map and its chaos parameter range.
2. (E) x_{n+1} = r x_n (1 - x_n); chaotic for r above approximately 3.5699, with period-doubling cascades on the way.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Define the Lyapunov exponent, and its meaning for prediction. The tempting shortcut is reading sensitive dependence as numerical error; the mistake is that the Lyapunov exponent is a property of the flow, so refining the integrator cannot remove the divergence. **2.** The exponential rate lambda at which nearby trajectories separate; positive lambda means any finite-precision prediction dies after the Lyapunov time.

</div>
</details>

:::

:::note[Quick check]

1. (E) Locate the nonlinearity: which factor of the double pendulum's Lagrangian makes its
   equations nonlinear, and what becomes of that factor at small amplitude?
2. (M) Explain why the double pendulum goes chaotic with no driving and no damping, while the
   Section 11.3 pendulum needed both to leave its periodic regime.
3. (M) Interpret the off-diagonal kinetic term
   $m\ell^2\dot\theta_1\dot\theta_2\cos(\theta_1 - \theta_2)$: what physical exchange does it
   mediate, and what sets its rate?
4. (M) Connect the Lyapunov time $1/\lambda_1$ to the prediction horizon of a real bench-top
   demonstration, including what improved measurements actually buy.
5. (H) Justify why basins of attraction require dissipation, and translate the conservative
   system's counterpart into Poincare-section language.
6. (H) Explain the fractal-boundary consequence: why is the outcome of a fixed-energy release
   from a real apparatus effectively random even though the equations are deterministic?
7. (M) Attempt the reconciliation: the small-oscillation chapter derives two normal modes for
   this same system. Identify the limit in which both that statement and the chaos claim hold.
8. (H) Predict the structural change when the energy scale is raised: what happens to the
   islands and the sea of the Poincare section, and why?

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 4: write the horizon as a logarithm of the tolerance over the initial uncertainty, then ask
how many extra digits of launch precision translate into extra seconds of prediction.

Slot 5: an attractor is a set that draws volume in; ask what conservation of phase-space volume
(this file's own pitfall list cites Liouville) does to any candidate for such a set.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The culprit is the coupling factor $\cos(\theta_1 - \theta_2)$ multiplying the product of
the two angular velocities in the kinetic energy, together with the sine terms the potential
contributes to the equations of motion. At small amplitude the cosine rounds to unity and the
sines turn linear, so the system collapses to the two-mode linear oscillator. **2.** Nonlinearity
alone suffices in a system with enough degrees of freedom: the double pendulum carries two
coupled coordinates with energy conserved, and its phase-space flow stretches and folds anyway.
The driven pendulum is a one-dimensional system, so it needs periodic forcing to supply the
extra dimension and damping to contract the flow onto an attractor. **3.** It moves energy
between the two bobs at a rate governed by the angle between the rods: when the rods cross, the
coupling peaks and the lower bob can absorb nearly everything, later handing it back. That
sloshing is the visible face of the exchange, and no formula tracks which bob holds the energy
at a given moment. **4.** The horizon is $t_h \approx \lambda_1^{-1}\ln(\Delta_{\mathrm{tol}}/
\Delta_0)$: shrinking the launch uncertainty by a factor of ten adds only
$\ln 10/\lambda_1$ seconds. With $\lambda_1$ of order a few per second on metre-scale rods, each
extra digit of release precision buys roughly a second -- logarithmic, never proportional,
returns. **5.** A basin is the set of initial conditions flowing onto an attractor, and
dissipation is what creates attractors in the first place; a conservative flow preserves
phase-space volume, so it can compress trajectories onto a lower-dimensional attracting set.
The conservative analogue is the fixed-energy Poincare section's split between regular islands
(quasiperiodic tori) and the chaotic sea, with exponential divergence playing the role the
attractor's contraction plays. **6.** Determinism fixes the outcome only to infinite precision.
The basin boundary is fractal -- numerically even Wada, every boundary point touching all
basins -- so any real launch, uncertain by however small an amount, straddles interleaved
territories, and which basin captures it is decided at scales no laboratory controls. The
physics is deterministic; the outcome assignment is statistical. **7.** Small amplitude is the
shared regime: there the coupling cosine rounds to one and the sines linearise, the system is
integrable, motion is quasiperiodic on the two normal-mode frequencies, and every Lyapunov
exponent vanishes. At energetic swings the linearisation fails, $\lambda_1$ turns positive, and
the same two-rod apparatus behaves chaotically -- the two descriptions differ by energy, not by
contradiction. **8.** Raised energy enlarges the chaotic sea and erodes the islands: resonances
between the two degrees of freedom overlap (the Chirikov mechanism the symplectic chapter
quantifies), destroying tori one by one until a connected chaotic region spans the section. The
last surviving islands sit around the most robust resonances before they too fragment.

The block-specific trap is importing the driven pendulum's intuition wholesale: the double
pendulum owns no attractor at zero damping, so its chaos lives in islands-and-sea geometry
rather than in convergence onto a strange attractor.

</div>
</details>

:::
