---

date: 2026-07-23T21:57:32+01:00
title: "Lagrangian Mechanics"
tags:
  - Physics
  - University
description: "Lagrangian mechanics: generalised coordinates, the Euler-Lagrange equation from d'Alembert's principle and from Hamilton's principle, cyclic"
---
sources:
- text: "Goldstein, H., Poole, C., & Safko, J. (2002). Classical Mechanics (3rd ed.). Addison Wesley."
- text: "Landau, L. D., & Lifshitz, E. M. (1976). Mechanics (3rd ed.). Butterworth-Heinemann."

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "1 Classical Mechanics", "url": "https://physics.wyattau.com/1-classical-mechanics"}, {"name": "3_lagrangian Mechanics", "url": "https://physics.wyattau.com/1-classical-mechanics/lagrangian-mechanics"}]
}
</script>

## Recall prompts

Attempt these from memory before reading.

- Write down the Euler-Lagrange equation. Which term is the "generalised [momentum](/glossary/)"?
- What does $L = T - V$ assume about the forces and the constraints?
- State Hamilton's principle. Is the action minimised or only stationary?
- What is a cyclic coordinate, and what is conserved when you have one?
- For a bead on a rotating hoop, when does a new stable [equilibrium](/glossary/) appear?

## Motivation: why not just use $F = ma$

[Newton's second law](/glossary/) is a vector equation. For a system of $N$ particles in
three dimensions that is $3N$ coupled second-order equations, and the forces of
constraint -- normal forces, tension, the normal reaction of a rail -- all
appear in them. Most of the effort in a Newtonian solution goes into computing
forces you do not care about, only to eliminate them at the end.

The Lagrangian formulation removes them at the outset by working in
**generalised coordinates**: the smallest set of numbers that specifies the
configuration once the constraints are accounted for. A bead constrained to a
hoop needs one number, not three. A double pendulum needs two, not six.

The price is that the equations become second-order in the generalised
coordinates with no explicit force bookkeeping. The reward is threefold:

- The constraint forces never appear.
- The choice of coordinates is free, so you pick the ones that make the problem
  easy.
- Symmetries become visible, and by Noether's theorem each one hands you a
  conserved quantity for nothing.

The structure of the whole subject is a single scalar function -- the
Lagrangian -- plus one equation.

### 3.1 The Lagrangian

The **Lagrangian** of a system is defined as

$$
L(q_1, \ldots, q_n, \dot{q}_1, \ldots, \dot{q}_n, t) = T - V
$$

Where $T$ is the [kinetic energy](/glossary/) and $V$ is the [potential energy](/glossary/).

**Ponder (attempt the lemma).** The derivation needs the fundamental lemma of the calculus of variations: if the integral of h(t) times ANY smooth function vanishing at the endpoints is zero, then h is identically zero. Attempt the proof: suppose h(t_0) is nonzero at some interior point, and construct the function that breaks the claim.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Take phi vanishing at the endpoints but rising smoothly inside a shrinking neighbourhood of t_0 with the same sign as h(t_0) (a bump function). Then the integral of h times phi is nonzero, contradicting the lemma's assumption. Since h is continuous, the neighbourhood cannot be shrunk away: h must vanish identically. The bump function is the whole proof.

</div>
</details>

### 3.2 Derivation of the Euler-Lagrange Equation from D"Alembert’s Principle

**Theorem 3.1 (Euler-Lagrange from D'Alembert).** The equations of motion for a holonomic system
with ideal constraints are:

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = 0, \quad j = 1, \ldots, n
$$

_Proof._ Start from D'Alembert’s principle with only applied forces (ideal constraints):

$$
\sum_i (\mathbf{F}_i^{(\mathrm{app})} - m_i\ddot{\mathbf{r}}_i) \cdot \delta\mathbf{r}_i = 0
$$

Express the virtual [displacement](/glossary/) in terms of generalised coordinates:

$$
\delta\mathbf{r}_i = \sum_j \frac{\partial \mathbf{r}_i}{\partial q_j}\delta q_j
$$

**First term (applied forces).** For a conservative system,
$\mathbf{F}_i^{(\mathrm{app})} = -\nabla_i V$ So:

$$
\sum_i \mathbf{F}_i^{(\mathrm{app})} \cdot \delta\mathbf{r}_i = -\sum_i \nabla_i V \cdot \sum_j \frac{\partial \mathbf{r}_i}{\partial q_j}\delta q_j = -\sum_j \frac{\partial V}{\partial q_j}\delta q_j
$$

Defining the **generalised force**
$Q_j = \sum_i \mathbf{F}_i \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}$ For conservative forces
$Q_j = -\partial V/\partial q_j$.

**Second term ([inertia](/glossary/)).** Using
$\frac{\partial \dot{\mathbf{r}}_i}{\partial \dot{q}_j} = \frac{\partial \mathbf{r}_i}{\partial q_j}$
(which holds when $\mathbf{r}_i = \mathbf{r}_i(q, t)$):

$$
\sum_i m_i\ddot{\mathbf{r}}_i \cdot \delta\mathbf{r}_i = \sum_i m_i\ddot{\mathbf{r}}_i \cdot \sum_j \frac{\partial \mathbf{r}_i}{\partial q_j}\delta q_j = \sum_j \left[\sum_i m_i\ddot{\mathbf{r}}_i \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}\right]\delta q_j
$$

Now:

$$
\sum_i m_i\ddot{\mathbf{r}}_i \cdot \frac{\partial \mathbf{r}_i}{\partial q_j} = \frac{d}{dt}\left(\sum_i m_i\dot{\mathbf{r}}_i \cdot \frac{\partial \mathbf{r}_i}{\partial q_j}\right) - \sum_i m_i\dot{\mathbf{r}}_i \cdot \frac{d}{dt}\frac{\partial \mathbf{r}_i}{\partial q_j}
$$

Using
$\frac{d}{dt}\frac{\partial \mathbf{r}_i}{\partial q_j} = \frac{\partial \dot{\mathbf{r}}_i}{\partial q_j}$
and
$\frac{\partial \dot{\mathbf{r}}_i}{\partial \dot{q}_j} = \frac{\partial \mathbf{r}_i}{\partial q_j}$:

$$
\sum_i m_i\ddot{\mathbf{r}}_i \cdot \frac{\partial \mathbf{r}_i}{\partial q_j} = \frac{d}{dt}\left(\sum_i m_i\dot{\mathbf{r}}_i \cdot \frac{\partial \dot{\mathbf{r}}_i}{\partial \dot{q}_j}\right) - \sum_i m_i\dot{\mathbf{r}}_i \cdot \frac{\partial \dot{\mathbf{r}}_i}{\partial q_j}
$$

$$
= \frac{d}{dt}\frac{\partial T}{\partial \dot{q}_j} - \frac{\partial T}{\partial q_j}
$$

Combining both terms in D'Alembert’s principle:

$$
\sum_j \left[Q_j - \frac{d}{dt}\frac{\partial T}{\partial \dot{q}_j} + \frac{\partial T}{\partial q_j}\right]\delta q_j = 0
$$

For conservative forces, $Q_j = -\partial V/\partial q_j$. Since $L = T - V$ and $V$ is independent
of $\dot{q}_j$:

$$
\sum_j \left[\frac{\partial L}{\partial q_j} - \frac{d}{dt}\frac{\partial L}{\partial \dot{q}_j}\right]\delta q_j = 0
$$

Since the $\delta q_j$ are independent (and we have $n$ degrees of freedom):

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = 0
$$

$\blacksquare$

### 3.3 Hamilton's Principle (Action Formulation)

**Theorem 3.2 (Hamilton's Principle).** The actual path of a system between times $t_1$ and $t_2$ is
The one that makes the **action**

$$
S = \int_{t_1}^{t_2} L(q, \dot{q}, t)\, dt
$$

Stationary.

**Theorem 3.3 (Euler-Lagrange Equation from Hamilton's Principle).** The path $q(t)$ that makes $S$
stationary satisfies

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) - \frac{\partial L}{\partial q_j} = 0, \quad j = 1, \ldots, n
$$

_Proof (for one degree of freedom)._ Consider a variation $q(t) + \epsilon \eta(t)$ where
$\eta(t_1) =
\eta(t_2) = 0$. The variation of the action:

$$
\delta S = \int_{t_1}^{t_2} \left(\frac{\partial L}{\partial q}\eta + \frac{\partial L}{\partial \dot{q}}\dot{\eta}\right) dt
$$

Integrating the second term by parts:

$$
\delta S = \int_{t_1}^{t_2} \left(\frac{\partial L}{\partial q} - \frac{d}{dt}\frac{\partial L}{\partial \dot{q}}\right) \eta\, dt + \left[\frac{\partial L}{\partial \dot{q}}\eta\right]_{t_1}^{t_2}
$$

The boundary term vanishes since $\eta(t_1) = \eta(t_2) = 0$. For $\delta S = 0$ for all $\eta$ By
the fundamental lemma of the calculus of variations:

$$
\frac{\partial L}{\partial q} - \frac{d}{dt}\frac{\partial L}{\partial \dot{q}} = 0
$$

$\blacksquare$

_Intuition._ Hamilton's principle says nature is "lazy": out of all possible paths connecting two
configurations, the actual path taken is the one that makes the action stationary. This is a
profound generalisation of Fermat's principle of least time in optics.

### 3.4 Worked Example: Simple Pendulum

**Problem.** Derive the equation of motion for a simple pendulum of length $l$ and mass $m$.

_Solution._ Take $\theta$ as the generalised coordinate. The position of the bob is
$(l\sin\theta, -l\cos\theta)$.

$$
T = \frac{1}{2}m(\dot{x}^2 + \dot{y}^2) = \frac{1}{2}ml^2\dot{\theta}^2
$$

$$
V = -mgl\cos\theta
$$

$$
L = T - V = \frac{1}{2}ml^2\dot{\theta}^2 + mgl\cos\theta
$$

Euler-Lagrange equation:

$$
\frac{\partial L}{\partial \theta} = -mgl\sin\theta, \quad \frac{\partial L}{\partial \dot{\theta}} = ml^2\dot{\theta}
$$

$$
\frac{d}{dt}(ml^2\dot{\theta}) + mgl\sin\theta = 0 \implies \ddot{\theta} + \frac{g}{l}\sin\theta = 0
$$

For small angles ($\sin\theta \approx \theta$): $\ddot{\theta} + \frac{g}{l}\theta = 0$ Giving simple
Harmonic motion with $\omega = \sqrt{g/l}$. $\blacksquare$

### 3.5 Worked Example: Double Pendulum

**Problem.** Derive the equations of motion for a double pendulum: mass $m_1$ on rod $l_1$ Mass $m_2$
on rod $l_2$ attached to $m_1$.

_Solution._ Generalised coordinates: angles $\theta_1, \theta_2$ from the vertical. Position of
$m_1$:

$$
x_1 = l_1\sin\theta_1, \quad y_1 = -l_1\cos\theta_1
$$

Position of $m_2$:

$$
x_2 = l_1\sin\theta_1 + l_2\sin\theta_2, \quad y_2 = -l_1\cos\theta_1 - l_2\cos\theta_2
$$

Velocities:

$$
\dot{x}_1 = l_1\dot{\theta}_1\cos\theta_1, \quad \dot{y}_1 = l_1\dot{\theta}_1\sin\theta_1
$$

$$
\dot{x}_2 = l_1\dot{\theta}_1\cos\theta_1 + l_2\dot{\theta}_2\cos\theta_2, \quad \dot{y}_2 = l_1\dot{\theta}_1\sin\theta_1 + l_2\dot{\theta}_2\sin\theta_2
$$

Kinetic energy:

$$
T = \frac{1}{2}m_1(\dot{x}_1^2 + \dot{y}_1^2) + \frac{1}{2}m_2(\dot{x}_2^2 + \dot{y}_2^2)
$$

$$
= \frac{1}{2}(m_1 + m_2)l_1^2\dot{\theta}_1^2 + \frac{1}{2}m_2 l_2^2\dot{\theta}_2^2 + m_2 l_1 l_2\dot{\theta}_1\dot{\theta}_2\cos(\theta_1 - \theta_2)
$$

Potential energy:

$$
V = -m_1 g l_1\cos\theta_1 - m_2 g(l_1\cos\theta_1 + l_2\cos\theta_2)
$$

The Euler-Lagrange equations for $\theta_1$ and $\theta_2$ yield two coupled second-order ODEs. For
equal masses and lengths ($m_1 = m_2 = m$, $l_1 = l_2 = l$):

$$
(m + m)l^2\ddot{\theta}_1 + ml^2\ddot{\theta}_2\cos(\theta_1 - \theta_2) + ml^2\dot{\theta}_2^2\sin(\theta_1 - \theta_2) + 2mgl\sin\theta_1 = 0
$$

$$
ml^2\ddot{\theta}_2 + ml^2\ddot{\theta}_1\cos(\theta_1 - \theta_2) - ml^2\dot{\theta}_1^2\sin(\theta_1 - \theta_2) + mgl\sin\theta_2 = 0
$$

$\blacksquare$

### 3.6 Worked Example: Atwood Machine

**Problem.** Two masses $m_1$ and $m_2$ ($m_1 > m_2$) are connected by a massless inextensible
string over a frictionless pulley. Find the [acceleration](/glossary/) using the Lagrangian.

<details>
<summary>Solution</summary>

Choose the vertical displacement $x$ of $m_1$ (downward positive) as the generalised coordinate.
Since the string is inextensible, $m_2$ moves up by $x$.

$$
T = \frac{1}{2}m_1\dot{x}^2 + \frac{1}{2}m_2\dot{x}^2 = \frac{1}{2}(m_1 + m_2)\dot{x}^2
$$

$$
V = -m_1 g x + m_2 g x = -(m_1 - m_2)gx
$$

$$
L = \frac{1}{2}(m_1 + m_2)\dot{x}^2 + (m_1 - m_2)gx
$$

Euler-Lagrange equation:

$$
\frac{\partial L}{\partial x} = (m_1 - m_2)g, \quad \frac{\partial L}{\partial \dot{x}} = (m_1 + m_2)\dot{x}
$$

$$
(m_1 + m_2)\ddot{x} = (m_1 - m_2)g
$$

$$
a = \ddot{x} = \frac{m_1 - m_2}{m_1 + m_2}g
$$

$\blacksquare$

</details>

### 3.7 Worked Example: Bead on a Rotating Hoop

**Problem.** A bead of mass $m$ slides without [friction](/glossary/) on a circular hoop of radius $R$. The hoop
rotates about a vertical diameter with constant angular [velocity](/glossary/) $\omega$. Find the equilibrium
positions and their stability.

<details>
<summary>Solution</summary>

Use the angle $\theta$ from the bottom of the hoop as the generalised coordinate. The position of
the bead in cylindrical coordinates $(\rho, \phi, z)$:

$$
\rho = R\sin\theta, \quad \phi = \omega t, \quad z = -R\cos\theta
$$

Velocity:

$$
\dot{\rho} = R\dot{\theta}\cos\theta, \quad \dot{\phi} = \omega, \quad \dot{z} = R\dot{\theta}\sin\theta
$$

Kinetic energy:

$$
T = \frac{1}{2}m(\dot{\rho}^2 + \rho^2\dot{\phi}^2 + \dot{z}^2) = \frac{1}{2}m R^2\dot{\theta}^2 + \frac{1}{2}mR^2\omega^2\sin^2\theta
$$

Potential energy:

$$
V = -mgR\cos\theta
$$

Lagrangian:

$$
L = \frac{1}{2}mR^2\dot{\theta}^2 + \frac{1}{2}mR^2\omega^2\sin^2\theta + mgR\cos\theta
$$

Euler-Lagrange equation:

$$
mR^2\ddot{\theta} = mR^2\omega^2\sin\theta\cos\theta - mgR\sin\theta
$$

$$
\ddot{\theta} = \sin\theta\left(\omega^2\cos\theta - \frac{g}{R}\right)
$$

Equilibrium ($\ddot{\theta} = 0$, $\dot{\theta} = 0$): $\sin\theta = 0$ giving $\theta = 0$
(bottom), or $\cos\theta = g/(R\omega^2)$ which exists only when $\omega^2 \gt g/R$.

For $\omega^2 \lt g/R$: only $\theta = 0$ is stable. For $\omega^2 \gt g/R$: the bottom becomes
unstable and the new equilibria at $\cos\theta = g/(R\omega^2)$ are stable.

$\blacksquare$

</details>

### 3.8 Cyclic Coordinates and Conserved Quantities

**Definition.** A coordinate $q_j$ is **cyclic** (or **ignorable**) if it does not appear explicitly
in the Lagrangian: $\partial L / \partial q_j = 0$.

**Theorem 3.4.** If $q_j$ is cyclic, the conjugate generalised momentum
$p_j = \partial L / \partial \dot{q}_j$ is a constant of motion.

_Proof._ The Euler-Lagrange equation for a cyclic coordinate is:

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_j}\right) = 0 \implies p_j = \mathrm{const}
$$

$\blacksquare$

_Intuition._ Cyclic coordinates correspond to symmetries of the system. Each symmetry gives a
conserved quantity --- this is the essence of Noether's theorem (Section 5).

### 3.9 Lagrange Multipliers for Constraints

When holonomic constraints cannot be eliminated by coordinate choice, introduce Lagrange multipliers
$\lambda_a$:

$$
\frac{d}{dt}\frac{\partial L}{\partial \dot{q}_j} - \frac{\partial L}{\partial q_j} = \sum_a \lambda_a \frac{\partial f_a}{\partial q_j}
$$

The multipliers $\lambda_a$ are proportional to the constraint forces.

### 3.10 The Energy Function and Its Relation to the Hamiltonian

**Definition.** The **energy function** (also called the Jacobi integral) is:

$$
h = \sum_j \dot{q}_j \frac{\partial L}{\partial \dot{q}_j} - L
$$

**Theorem 3.5.** If $L$ does not depend explicitly on time, then $h$ is conserved. Furthermore, if
the transformation $\mathbf{r}_i = \mathbf{r}_i(q)$ does not depend explicitly on time and $V$ is
velocity-independent, then $h = T + V$ (the total energy).

_Proof._ Taking the total time derivative:

$$
\frac{dh}{dt} = \sum_j \ddot{q}_j \frac{\partial L}{\partial \dot{q}_j} + \sum_j \dot{q}_j \frac{d}{dt}\frac{\partial L}{\partial \dot{q}_j} - \sum_j \frac{\partial L}{\partial q_j}\dot{q}_j - \sum_j \frac{\partial L}{\partial \dot{q}_j}\ddot{q}_j - \frac{\partial L}{\partial t}
$$

The $\ddot{q}_j$ terms cancel. Using the Euler-Lagrange equation
$\frac{d}{dt}\frac{\partial L}{\partial \dot{q}_j} = \frac{\partial L}{\partial q_j}$:

$$
\frac{dh}{dt} = -\frac{\partial L}{\partial t}
$$

If $\partial L/\partial t = 0$ Then $dh/dt = 0$.

For the second part, when $\mathbf{r}_i = \mathbf{r}_i(q)$ (scleronomic) and $V = V(q)$:

$$
T = \frac{1}{2}\sum_{i,j,k} m_i \frac{\partial \mathbf{r}_i}{\partial q_j}\frac{\partial \mathbf{r}_i}{\partial q_k}\dot{q}_j\dot{q}_k
$$

Is a homogeneous quadratic form in $\dot{q}_j$. By Euler's theorem for homogeneous functions:

$$
\sum_j \dot{q}_j \frac{\partial T}{\partial \dot{q}_j} = 2T
$$

Since $\partial L/\partial \dot{q}_j = \partial T/\partial \dot{q}_j$ (as $V$ is
velocity-independent):

$$
h = \sum_j \dot{q}_j \frac{\partial T}{\partial \dot{q}_j} - T + V = 2T - T + V = T + V
$$

$\blacksquare$

The clearest single picture of what the formalism buys is the rotating hoop of
worked example 3.7, whose equilibria bifurcate as the hoop speeds up.

```text
   stable equilibria of the bead
   versus rotation rate omega

   theta_eq
    pi |                 *  *  *
       |              *
    pi/2             *
      |            *
      0 *-------*            <- bottom stays stable below
      +-------------------------------- omega
                 g/sqrt(R)      omega^2 R > g
```

Below $\omega^2 R = g$ the only equilibrium is the bottom of the hoop. Above
it, the bottom becomes unstable and two new stable equilibria appear at
$\cos\theta = g/(R\omega^2)$ -- a pitchfork bifurcation, and the same
mechanism that keeps a rider upright on a rotating fairground cylinder.

Multiple representations of the same fact, for the same system:

- **Words.** Spin the hoop fast enough and the bead prefers a position off the
  bottom.
- **Equation.** $\ddot\theta = \sin\theta(\omega^2\cos\theta - g/R)$.
- **Equilibria.** $\sin\theta = 0$ always; $\cos\theta = g/(R\omega^2)$ when
  $\omega^2 R > g$.
- **Stability.** The second derivative of the effective potential changes sign
  at $\omega^2 R = g$, which is why the bottom turns over.

## Intuition

The Lagrangian formulation is like giving nature a GPS route planner. Instead of tracking every force individually, you describe the landscape of kinetic and potential energy, and nature automatically picks the path that makes the action stationary. Think of a ball rolling down a hill: you do not need to compute each force component if you know the shape of the terrain. The Lagrangian L = T - V encodes this terrain, and the Euler-Lagrange equations are nature's optimization algorithm. Cyclic coordinates are like flat stretches of the landscape where nothing changes in a particular direction, so the corresponding momentum stays constant. The whole framework is coordinate-independent, meaning you can describe the same physical system using any convenient set of variables without changing the physics.

:::caution
(scleronomic constraints and Velocity-independent potentials). For a bead on a rotating hoop
(rheonomic constraint), $h$ is Conserved but $h \neq T + V$. Always check whether the system is
natural before identifying $h$ With the total energy.
:::

## Counterexamples worth knowing by name

<div class="table-wrap">

| Claim | True? | Counterexample |
| ----- | ----- | -------------- |
| $L = T - V$ always gives correct equations | no | a charged particle in an electromagnetic field needs $L = T - q\phi + q\,\mathbf{v}\cdot\mathbf{A}$ |
| $h$ always equals $T + V$ | no | the rotating hoop: rheonomic constraints make $h \neq T + V$ |
| The action is minimised | no | it is stationary; a saddle point is enough |
| Constraint forces appear in the equations | no | they are eliminated by generalised coordinates |
| Cyclic coordinates always exist | no | the double pendulum has none |

</div>

The electromagnetic Lagrangian is the one to remember. It shows that $T - V$ is
not the definition of a Lagrangian but a special case, and that the general
object is whatever scalar makes the action stationary.

## Interleaving problems

Mix these with material from the generalised coordinates page, Noether's
theorem, and the ODE module -- selecting the method is the part blocked
practice never trains.

1. (Constraints.) A particle slides on a sphere of radius $R$ under gravity.
   Write the Lagrangian, show the constraint is holonomic, and eliminate it.
   At what angle does the particle leave the sphere?
2. (Noether.) Show that translational symmetry of $L$ implies conservation of
   total momentum, and rotational symmetry implies conservation of angular
   momentum, using $\frac{d}{dt}\left(\sum_j \dot q_j \frac{\partial L}{\partial \dot q_j}
   - L\right)$ for the generator of the symmetry.
3. (ODEs.) Linearise the double pendulum equations about the equilibrium
   $\theta_1 = \theta_2 = 0$, find the normal mode frequencies, and show they
   reduce to $\sqrt{g/l}$ and $\sqrt{2g/l}$ when the two bobs are identical.
4. (Calculus of variations.) Show that the shortest path between two points on
   a cylinder is a helix, by writing the arc length as an action and applying
   the Euler-Lagrange equation.
5. (Energy.) For the rotating hoop, compute $h$, show it is conserved, and show
   explicitly that $h \neq T + V$.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Write the Lagrangian of an Atwood machine (masses $m_1 > m_2$, coordinate $x$ = displacement of $m_1$ downward) and derive the acceleration from the Euler-Lagrange equation.
2. (E) Apply the Euler-Lagrange equation to $L = \tfrac{1}{2}m\dot{x}^2 - \tfrac{1}{2}kx^2$ and name the motion.
3. (M) For a spherical pendulum, show that the azimuth $\varphi$ is cyclic, identify the conserved momentum, and give its physical reading.
4. (M) For the bead on a rotating hoop with $\omega^2 R > g$, find both equilibria for the polar angle $\theta$ and decide which is stable.
5. (H) A student writes $L = T + V$ "because energies are positive". Diagnose exactly what breaks, and connect the failure to the conserved quantity $h = T + V$.
6. (M) Show that adding a total derivative $\frac{d}{dt}F(q, t)$ to a Lagrangian leaves every Euler-Lagrange equation unchanged.
7. (M) Define the energy function $h = \sum_k \dot{q}_k \frac{\partial L}{\partial \dot{q}_k} - L$ and show $\frac{dh}{dt} = -\frac{\partial L}{\partial t}$, recovering conservation when $L$ has no explicit time dependence.
8. (H) For a double pendulum with equal masses $m$ and equal lengths $l$, derive the small-angle normal-mode frequencies and verify their sum.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: apply the Euler-Lagrange equation to the student's $L$ and watch
which term flips sign; then ask what $h$ would be in that wrong world.

Slot 8: build the two matrices of the small-angle system (mass matrix and
stiffness matrix), then solve $\det(K - \omega^2 M) = 0$; the answer is a
quadratic in $\omega^2$.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** (E) $L = \tfrac{1}{2}(m_1 + m_2)\dot{x}^2 + (m_1 - m_2)gx$. The
Euler-Lagrange equation gives $(m_1 + m_2)\ddot{x} = (m_1 - m_2)g$, so $a =
\frac{m_1 - m_2}{m_1 + m_2}g$. Estimate first: the answer must vanish at
$m_1 = m_2$ and approach $g$ as $m_2 \to 0$, and it does both.

**2.** (E) $\frac{d}{dt}(m\dot{x}) - (-kx) = 0$ gives $m\ddot{x} = -kx$:
[simple harmonic motion](/glossary/) with $\omega = \sqrt{k/m}$. The sign flip from the
potential's derivative is what makes the motion an oscillation rather than
a runaway.

**3.** (M) $\varphi$ is absent from $L$ (only $\dot{\varphi}$ enters through
the vertical-axis kinetic term), so $p_\varphi = \partial L/\partial
\dot{\varphi} = m l^2 \sin^2\theta \, \dot{\varphi}$ is conserved: the
[angular momentum](/glossary/) about the vertical axis, the one axis gravity cannot
[torque](/glossary/).

**4.** (M) The equation of motion is $\ddot{\theta} = \sin\theta\,
(\omega^2\cos\theta - g/R)$. Equilibria: $\theta = 0$ (bottom) and, when
$\omega^2 R > g$, $\cos\theta_0 = g/(\omega^2 R)$, the pair at $\pm\theta_0$
on the hoop's shoulders. The bottom flips from stable to unstable exactly
when the shoulder pair appears: a pitchfork bifurcation, the same
mechanism that holds a rider on a rotating cylinder.

**5.** (H) The wrong path: the student read $L$ as *the total energy*,
summing the two positive quantities. With $L = T + V$ the Euler-Lagrange
equation gives $m\ddot{x} = +kx$ instead of $-kx$: the particle accelerates
up the potential gradient, away from every equilibrium. The minus sign
encodes that dynamics trade kinetic against *stored* energy, and the
conserved $h = T + V$ is a different object from the Lagrangian: the
quantity that flows between the two stores, not their sum in the action.

**6.** (M) Compute: $\frac{\partial L'}{\partial \dot{q}} =
\frac{\partial L}{\partial \dot{q}} + \frac{\partial^2 F}{\partial q
\partial t}$ and $\frac{\partial L'}{\partial q} = \frac{\partial
L}{\partial q} + \frac{d}{dt}\frac{\partial F}{\partial q}$ (equality of
mixed partials). The extra terms cancel inside the Euler-Lagrange operator:
$\frac{d}{dt}\frac{\partial F}{\partial q} - \frac{\partial^2 F}{\partial
q \partial t} = 0$. The equations of motion are gauge-invariant; provenance
after Landau and Lifshitz, Mechanics, section 2.

**7.** (M) $\frac{dh}{dt} = \sum_k \ddot{q}_k \frac{\partial
L}{\partial \dot{q}_k} + \sum_k \dot{q}_k \frac{d}{dt}\frac{\partial
L}{\partial \dot{q}_k} - \sum_k \dot{q}_k \frac{\partial L}{\partial
q_k} - \frac{\partial L}{\partial t}$. The middle sums cancel through the
Euler-Lagrange equations, leaving $\frac{dh}{dt} = -\frac{\partial
L}{\partial t}$: if time is absent from $L$, $h$ is conserved. For natural
Lagrangians ($V$ velocity-independent) $h = T + V$; for rheonomic
constraints (the rotating hoop) it is conserved but not the total energy,
the caution section 3.7 flags.

**8.** (H) The small-angle kinetic and potential matrices give the
eigenvalue problem $\det\big(K - \omega^2 M\big) = 0$ with $M = ml^2
\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ and $K = mgl
\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$. The determinant is a
quadratic in $\omega^2$ with roots $\omega^2_\pm = \frac{g}{l}(2 \pm
\sqrt{2})$. Verification: the two frequencies are distinct and positive,
their sum $2(2g/l)$ matches the trace relation
$\omega^2_+ + \omega^2_- = g/l \cdot \mathrm{tr}(M^{-1}K) = 4g/l$, and the
low mode is the in-phase swing where the middle rod barely rotates.

</div>
</details>

:::

## Cross-References

- **[Generalised Coordinates and Constraints](/1-classical-mechanics/generalised-coordinates-and-constraints/)**: Generalised coordinates and constraints provide the foundation for formulating the Lagrangian.
- **[Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/)**: The Hamiltonian formalism extends Lagrangian mechanics to phase space and provides energy conservation.
- **[Noether's Theorem](/1-classical-mechanics/noether-s-theorem-and-conservation-laws/)**: Noether's theorem connects symmetries of the Lagrangian to conserved quantities.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)

### 3.11 Common Mistakes

**Mistake 1: Including constraint forces in the Lagrangian**
The Lagrangian formulation eliminates constraint forces (like normal forces or tension in a string) by choosing appropriate generalised coordinates. A common error is adding the constraint force back into the Euler-Lagrange equations. Constraint forces do no [work](/glossary/) in holonomic systems and should not appear in $L = T - V$.

**Mistake 2: Assuming $L = T - V$ always gives the correct equations**
The Lagrangian $L = T - V$ is valid when the potential $V$ is velocity-independent and the coordinate transformation is scleronomic (time-independent). For rheonomic constraints or velocity-dependent potentials, the correct Lagrangian may differ. Always verify the conditions under which $L = T - V$ applies.

**Mistake 3: Forgetting that the action is stationary, not necessarily minimised**
Hamilton's principle states the action is stationary ($\delta S = 0$), not necessarily minimised. The actual path can be a saddle point or even a local maximum of the action. The stationarity condition is what yields the Euler-Lagrange equations, and the second variation determines whether the path is a minimum.

## Related in this track

- [Classical Field Theory](/1-classical-mechanics/classical-field-theory/)
- [Generalised Coordinates and Constraints](/1-classical-mechanics/generalised-coordinates-and-constraints/)
- [Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/)
- [Hamiltonian Mechanics: Advanced Topics](/1-classical-mechanics/hamiltonian-mechanics-advanced-topics/)
