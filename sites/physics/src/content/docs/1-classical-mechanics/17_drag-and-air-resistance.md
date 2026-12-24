---
date: 2026-12-18T00:00:00+00:00
title: "Drag and Air Resistance"
tags:
  - Physics
  - University
description: "Linear drag relaxes exponentially to an attracting terminal velocity; quadratic drag admits no closed-form trajectory. Covers Taylor Chapter 2: projectiles and charged particles, the Reynolds number, and the modelling loop."
---

sources:
- text: "Taylor, J. R. (2005). Classical Mechanics. University Science Books."
- text: "Stokes, G. G. (1851). On the effect of the internal [friction](/glossary/) of fluids on the motion of pendulums. Transactions of the Cambridge Philosophical Society."
- text: "Reynolds, O. (1883). An experimental investigation of the circumstances which determine whether the motion of water shall be direct or sinuous. Philosophical Transactions of the Royal Society."

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "1 Classical Mechanics", "url": "https://physics.wyattau.com/1-classical-mechanics"}, {"name": "17_drag And Air Resistance", "url": "https://physics.wyattau.com/1-classical-mechanics/drag-and-air-resistance"}]
}
</script>

**History.** Newton himself opened the study of air resistance: Book II of the *Principia* reports pendulum-swing decay measurements in air and water, from which he argued that resistance grows roughly as the square of the speed. The linear law came 150 years later, when George Gabriel Stokes (1851) solved the friction-dominated flow around a slow sphere and found a force strictly proportional to [velocity](/glossary/). Osborne Reynolds (1883) then showed that a single dimensionless number, now bearing his name, decides which of the two laws a moving body actually feels. Taylor pairs drag with the charged particle in a magnetic field in his second chapter: both forces depend on velocity rather than position, and the pairing exposes what each does to the particle's energy.

**Ponder (attempt the classification).** Before reading: a raindrop, a falling leaf, and a steel bearing all descend through the same air. Attempt to classify which of them could plausibly feel a drag force proportional to $v$, which one proportional to $v^2$, and what measurement would settle the question.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The naive instinct is to assign the laws by object type (drop, leaf, bearing). The classification is actually by regime: speed and size combine into a Reynolds number, and the Reynolds number -- not the kind of object -- selects the law.

</div>
</details>

## Intuition

Drag is friction with the air, and it is the first force most students meet that cannot be switched off by choosing a better surface. Drop a feather and a coin: the coin wins, but not because gravity pulls it harder -- gravity accelerates every freely falling object identically. The coin wins because drag, which grows with speed, has far less effect on a heavy compact object than on a light spread-out one. Every drag problem is therefore a contest between a constant force (gravity, set by the object's weight) and a velocity-dependent force (drag, set by the object's speed and shape). The contest always settles into one of three stories: the object reaches a steady terminal speed, or it is still climbing toward one when it lands, or it was launched so fast that drag, not gravity, wrote most of the trajectory. The chapter's second force, the magnetic push on a moving charge, is the mirror image of drag: it also grows with speed, but it never slows the particle down -- it only bends the path. Comparing the two is the fastest way to see what "dissipative" really means.

### 17.1 Linear Drag: The Equation of Motion

Linear drag models the resistance of a body moving slowly through a viscous fluid as a force directly opposed to the velocity:

$$
\mathbf{f}_{\mathrm{drag}} = -b\,\mathbf{v}
$$

where the constant $b$ carries units of force per unit speed ($\mathrm{N}{\cdot}\mathrm{s}/\mathrm{m}$). Stokes' solution for a sphere of radius $r$ creeping through a fluid of viscosity $\eta$ fixes the constant:

$$
b = 6\pi\eta r
$$

For vertical fall with the $y$-axis pointing up, [Newton's second law](/glossary/) reads

$$
m\dot{v} = -mg - bv
$$

This is a first-order linear equation, and its structure is worth seeing explicitly. There is one special velocity at which the two forces cancel, $v = -mg/b$, and whenever the velocity sits exactly there nothing changes. Away from it, the difference between $v$ and that special value decays exponentially. Writing the solution for a body released from rest:

$$
v(t) = -v_{\mathrm{ter}}\left(1 - e^{-t/\tau}\right)
$$

with the two derived quantities

$$
v_{\mathrm{ter}} = \frac{mg}{b}, \qquad \tau = \frac{m}{b}
$$

The speed therefore climbs from zero and flattens onto $v_{\mathrm{ter}}$ within a few multiples of $\tau$. Position follows by one more integration, and the entire trajectory is a pair of elementary functions. No approximation was made along the way: for the linear law, the problem is exactly solvable in any number of dimensions, because the components of the equation never couple to each other.

### 17.2 Terminal Velocity as an Attracting Fixed Point

The velocity $v_{\mathrm{ter}}$ is not merely the final speed of one solution -- it is a fixed point of the equation of motion, and an attracting one. Substitute $v = -v_{\mathrm{ter}} + u$ into the equation of motion and the disturbance $u$ obeys

$$
\dot{u} = -\frac{b}{m}\,u = -\frac{1}{\tau}\,u
$$

so every initial velocity, whatever its direction or magnitude, relaxes onto terminal descent with the same time constant $\tau$. Three consequences follow.

First, terminal velocity is an [equilibrium](/glossary/) in the ordinary sense of Chapter 7's stability language: displacing the velocity from it produces a restoring trend, here an exponential one. Second, the relaxation time $\tau = m/b$ is the single timescale of the whole problem -- light objects with strong drag have small $\tau$ and are effectively at terminal speed almost immediately, while heavy sleek objects have large $\tau$ and may never reach it during a fall of practical interest. Third, the exponential shape is universal for linear drag: a body launched downward faster than $v_{\mathrm{ter}}$ decelerates toward it along the same $e^{-t/\tau}$ curve that a dropped body accelerates along. That universality is exactly why the linear case is the solvable one: linearity buys superposition, superposition reduces every solution to one transient plus one steady state, and one number ($\tau$) controls the transient. A raindrop of radius $0.5\,\mathrm{mm}$ in air has $\tau \approx 0.03\,\mathrm{s}$ -- it reaches terminal speed within a few centimetres of release, which is why rain arrives at a steady pace set by its size rather than by the height of the cloud.

### 17.3 Quadratic Drag and the Reynolds Number

At higher speeds the flow around the object separates and becomes turbulent, and the resistance stops being proportional to $v$. The inertial law is

$$
f_{\mathrm{drag}} = \tfrac{1}{2}\,C_D\,\rho\,A\,v^2 \equiv c\,v^2
$$

where $\rho$ is the fluid density, $A$ the frontal area, $C_D$ a dimensionless drag coefficient, and $c = \tfrac{1}{2}C_D\rho A$ collects the object's properties into one constant with units $\mathrm{kg}/\mathrm{m}$. Which law applies is decided by the Reynolds number,

$$
\mathrm{Re} = \frac{\rho\,v\,L}{\eta}
$$

the ratio of inertial to viscous effects, with $L$ a characteristic size. At $\mathrm{Re} \ll 1$ viscosity dominates and Stokes' linear law holds. At $\mathrm{Re} \gg 1$ [inertia](/glossary/) dominates and the quadratic law holds. The crossover between the regimes is broad, but for a millimetre-scale object in air it sits at ordinary falling speeds -- which is why raindrops leave the linear regime almost immediately after release.

For pure vertical fall from rest, the quadratic equation of motion $m\dot{v} = mg - cv^2$ is still integrable by separation of variables:

$$
v(t) = v_{\mathrm{ter}}\,\tanh\!\left(\frac{g\,t}{v_{\mathrm{ter}}}\right), \qquad v_{\mathrm{ter}} = \sqrt{\frac{mg}{c}}
$$

The motion has two regimes rather than one timescale: early on ($v \ll v_{\mathrm{ter}}$) it is indistinguishable from [free fall](/glossary/), and only after the crossover does it bend over and saturate. Note what changed for terminal velocity: under the quadratic law $v_{\mathrm{ter}} \propto \sqrt{m}$, so heavier objects again fall faster, but more weakly than the linear law's direct proportion.

The genuine difficulty arrives with two-dimensional projectile motion. Because the drag magnitude involves the total speed,

$$
\dot{v}_x = -\frac{c}{m}\,v\,v_x, \qquad \dot{v}_y = -g - \frac{c}{m}\,v\,v_y, \qquad v = \sqrt{v_x^2 + v_y^2}
$$

the two component equations are coupled through $v$, the coupling is nonlinear, and no superposition exists. The full trajectory has no closed-form solution. Two honest tools replace the lost formula. Numerical integration steps the coupled pair directly and is the method of record for real projectiles. Analytic understanding survives in limiting regimes: for purely horizontal motion ($g$ neglected over a short time), $v_x$ obeys an exactly separable equation with solution

$$
v_x(t) = \frac{v_{x0}}{1 + \frac{c\,v_{x0}}{m}\,t}
$$

a hyperbolic, inverse-in-time decay rather than an exponential -- and that algebraic tail persists for the horizontal component even in the full two-dimensional problem, as the vertical motion approaches terminal descent. Perturbative expansions in the small parameter $v_0/v_{\mathrm{ter}} \ll 1$ cover the weak-drag regime. Between "small enough to expand" and "large enough to need a computer" lies the regime where physical judgement, not formula memorisation, does the [work](/glossary/).

### 17.4 Projectiles with Drag

The dimensionless number that organises projectile-with-drag behaviour is the drag ratio: the drag force at launch measured against the weight,

$$
R_f = \frac{c\,v_0^2}{mg} = \left(\frac{v_0}{v_{\mathrm{ter}}}\right)^2
$$

Three regimes follow. If $R_f \ll 1$, drag is a small correction and vacuum ballistics hold: the range is nearly the vacuum parabola's, with leading corrections of order $R_f$. If $R_f \sim 1$, drag and gravity compete throughout the flight and the trajectory must be computed numerically. If $R_f \gg 1$ the vacuum parabola is qualitatively wrong from the first moments.

Drag reshapes the trajectory in two visible ways. Because drag bleeds the horizontal velocity continuously while gravity and drag together steepen the descent, the flight is asymmetric: the descending branch is steeper than the ascending one, the impact angle exceeds the launch angle, and both the range and the maximum height fall short of vacuum values. Taylor's worked examples make the magnitudes concrete. A hard-hit baseball leaves the bat at roughly twice its terminal speed, so $R_f$ is of order four: its range collapses to roughly half the vacuum value, and the vacuum-parabola estimate is not a small error but a fantasy. A raindrop released from a cloud, by contrast, spends almost its entire fall at terminal speed, so its impact energy is set by $v_{\mathrm{ter}}$ alone and is independent of how far it fell -- the practical content of the attracting fixed point.

### 17.5 The Mirror Problem: Charged Particle in a Magnetic Field

Taylor's chapter title pairs projectiles with charged particles, because the magnetic force is the second great velocity-dependent force of mechanics:

$$
\mathbf{F} = q\,\mathbf{v}\times\mathbf{B}
$$

In a uniform field $\mathbf{B}$ pointing in the $z$-direction, the components of $\mathbf{F} = m\mathbf{a}$ decouple cleanly: $v_z$ never changes, while $v_x$ and $v_y$ rotate. The transverse motion is uniform circular motion with the magnetic force playing the centripetal role:

$$
|q|\,v_{\perp}B = \frac{m\,v_{\perp}^2}{r_c} \quad\Longrightarrow\quad r_c = \frac{m\,v_{\perp}}{|q|B}, \qquad \omega_c = \frac{|q|B}{m}
$$

The radius $r_c$ grows with speed, but the cyclotron frequency $\omega_c$ does not: the speed cancels, so every particle of a given charge-to-mass ratio circles at the same rate regardless of how fast it moves -- the property that makes cyclotron accelerators and mass spectrometers possible. With a velocity component along the field the circle becomes a helix wound around $\mathbf{B}$.

The structural contrast with drag is the physics lesson of the pairing. The magnetic force is perpendicular to the velocity at every instant, so its [power](/glossary/) vanishes identically:

$$
P = \mathbf{F}\cdot\mathbf{v} = q(\mathbf{v}\times\mathbf{B})\cdot\mathbf{v} = 0
$$

No work is done, the [kinetic energy](/glossary/) is constant, and the field steers without slowing. Drag is also velocity-dependent, but it is antiparallel to the motion: it drains kinetic energy monotonically and drives the speed toward the attracting fixed point. So the pairing isolates the real meaning of "dissipative": not "velocity-dependent", but "velocity-dependent with negative power". It also explains why the charged-particle problem is exactly solvable despite its curved trajectories -- the force is linear in $\mathbf{v}$ -- while quadratic drag resists every analytic attempt.

### 17.6 Real Drag and the Modelling Loop

The honest summary is that no object obeys either law globally. Real drag interpolates the two regimes: the same sphere feels Stokes' law at low Reynolds number, the inertial quadratic law at high Reynolds number, and a broad crossover in between where the effective drag coefficient $C_D$ itself drifts with $\mathrm{Re}$. A raindrop begins its fall in one regime and ends in another; a badminton shuttlecock operates deep in the quadratic regime while a sedimenting cell operates deep in the linear one. Choosing a drag law is therefore not a fact to recall but a decision with a stated domain of validity -- precisely the modelling loop the course opened with in Chapter 1: propose a model, state the regime where it claims to hold, measure, and revise. In practice the loop runs on the Reynolds number. Compute $\mathrm{Re}$ at the speeds of interest; if it is small, use $-b\mathbf{v}$ and enjoy the exponential relaxation; if it is large, use $c v^2$ and accept the numerical integration or a perturbative regime. If the measurements refuse to fit either, that refusal is the result: the model's domain of validity has been found, and a better one is owed. For flow past a solid body Section 17.7 names the missing physics: the boundary layer, a thin viscous coat that the two-law picture of this section never mentions.

### 17.7 The Boundary Layer: Where the Inviscid Ideal Meets the Wall

**The no-slip condition.** Viscosity does one thing no inviscid theory can
model: it pins the fluid to the wall. The layer of air touching a moving solid
moves with that solid, so the velocity is continuous across the surface, the
fluid's speed at the wall equal to the wall's own. The condition is
experimentally universal for ordinary fluids, and it is exactly the condition
the Euler equations of inviscid flow cannot impose: with no shear stress in
the model, nothing forbids the fluid from sliding past the wall at full
speed. That single unbridgeable gap between theory and wall is the seed from
which the boundary-layer concept grew.

**Prandtl's split.** Ludwig Prandtl's 1904 proposal divides high-Reynolds
number flow past a body into two regions. The bulk of the flow is effectively
inviscid and obeys the Euler equations. Near the wall, however, the velocity
must climb from zero (no-slip) up to the inviscid outer value $U$, and if the
climb happens over a thin layer of thickness $\delta$, the viscous term,
scaling as $\nu\,U/\delta^2$ per unit mass, returns to importance exactly
there. Balance the layer's inertia, of order $U^2/x$ over streamwise distance
$x$, against that viscous retardation:

$$
\frac{U^2}{x} \sim \frac{\nu\,U}{\delta^2}
\quad\Longrightarrow\quad
\delta \sim \sqrt{\frac{\nu\,x}{U}},
$$

so the layer thickens like $\sqrt{x}$ along the body. The local Reynolds
number built on the layer itself is
$\mathrm{Re}_\delta = U\delta/\nu \sim \sqrt{\mathrm{Re}_x}$, of order one:
the layer is precisely where viscous and inertial effects tie. For air
($\nu \approx 1.5\times10^{-5}\,\mathrm{m^2/s}$) moving at
$10\,\mathrm{m/s}$, a tenth of a metre along a surface gives
$\mathrm{Re}_x \approx 6.7\times10^4$ and $\delta \approx 0.4\,\mathrm{mm}$:
a fraction of a millimetre wrapped around an entire flow field.

**Why the split works.** The two regions leave no gap. Wherever the local
Reynolds number is large, viscosity is negligible and the Euler equations are
the asymptotically correct description; wherever it collapses toward unity,
the layer's viscous balance takes over; and the two solutions share their
data, the layer driving off the outer flow's velocity at its edge while
slightly displacing the outer streamlines. Every point of the fluid belongs
to a region whose equation it can obey. The same picture explains why the
Reynolds number of Section 17.3 selects the drag law. At $\mathrm{Re} \ll 1$
the viscous region swallows the whole body, every part of the flow is
shear-dominated, and Stokes' linear law governs. At $\mathrm{Re} \gg 1$ the
body wears a thin viscous coat in an inviscid sea, and the quadratic law takes
over. The regime selector is a statement about where the viscous layer sits
relative to the body.

**The d'Alembert paradox dies at the wall.** d'Alembert proved in 1752 that
inviscid flow past a body produces exactly zero drag: the pressure is
symmetric fore and aft, everything cancels, and theory flatly contradicts
every thrown ball. The resolution is not a repair of the exterior solution
but the layer it ignored. First, the layer carries shear:
$\tau_w = \eta\,\partial u/\partial y$ at the wall, integrated over the
wetted surface, is a genuine skin-friction drag that inviscid theory could
never produce. Second, and dominant at high speed, the layer separates:
decelerated by the pressure rise toward the body's rear, it lifts off the
surface, drags the outer flow with it, and leaves a broad turbulent wake
whose pressure never recovers. Front-to-back symmetry dies, the rear pressure
deficit survives, and the resulting form drag is the $c\,v^2$ law of Section
17.3, complete with a $C_D$ that drifts with $\mathrm{Re}$ as the separation
point wanders. The paradox was never refuted; it was answering a question
about a flow that the wall forbids.

**The honest frame.** A full treatment, the Blasius exact profile, turbulent
layers, and separation prediction, belongs to fluid dynamics, and Section
17.10 hands the subject over there. What mechanics buys is the scaling and
the diagnosis: the boundary layer is the mechanism behind the modelling
loop's regime test, and it explains why a measurement fitting neither drag
law is a finding rather than a failure, reporting on a layer whose behaviour
has shifted.

:::note[Quick check]

1. (E) For air ($\nu = 1.5\times10^{-5}\,\mathrm{m^2/s}$) flowing at $U = 10\,\mathrm{m/s}$ along a plate, compute the layer thickness at $x = 0.1\,\mathrm{m}$ and express it as a fraction of $x$.
2. (M) Balance the layer's inertia against its viscous retardation to derive $\delta \sim \sqrt{\nu x/U}$, and state how the thickness grows with distance $x$.
3. (M) Explain why the inviscid equations cannot enforce the no-slip condition, and name the physical ingredient that does enforce it.
4. (M) Show that the two-region split leaves no point of the flow uncovered, by evaluating the local Reynolds number in each region.
5. (H) Sketch how inviscid theory arrives at exactly zero drag on a symmetric body, and name the two mechanisms by which the layer restores a drag force.
6. (H) Trap: "the layer is a fraction of a millimetre thick, so ignoring it costs nothing at high Reynolds number." Dissect the claim.
7. (M) Attempt the regime diagnosis: connect the Stokes linear law and the quadratic law to the two possible placements of the viscous region relative to the body.
8. (H) Explain how the boundary-layer picture turns the modelling loop of Section 17.6 from a rule of thumb into a mechanism.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 6: ask where on the body the drag is actually produced, then what happens
to the wall shear as the thickness sitting in its denominator shrinks.

Slot 8: restate each step of the loop (choose a law, state its domain, measure,
revise) as a statement about where the viscous region sits and what it is doing
there.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\delta \approx \sqrt{1.5\times10^{-5} \times 0.1 / 10} = \sqrt{1.5\times10^{-7}} \approx 0.4\,\mathrm{mm}$, about $0.4\%$ of the distance travelled: thin, but present, and growing. **2.** Over the distance $x$ the fluid decelerates at scale $U^2/x$ through inertia while viscosity removes [momentum](/glossary/) across the thickness at scale $\nu U/\delta^2$; equating the two gives $\delta^2 \sim \nu x/U$, so the thickness doubles when the distance quadruples. **3.** The inviscid model contains no shear stress, so nothing in its equations distinguishes sliding from sticking at the wall and the tangential velocity stays free. It is viscosity itself, present only inside the layer, that pins the fluid to the surface. **4.** The local Reynolds number built on the layer thickness is $\mathrm{Re}_\delta \sim \sqrt{\mathrm{Re}_x}$, of order one, so viscosity matters exactly there; built on the body length it is $\mathrm{Re}_x \gg 1$, so the exterior is inviscid to excellent approximation. Each region runs the equation its own ratio of effects selects, and the two match their data at the layer's edge. **5.** Without viscosity the pressure on a symmetric body is fore-aft symmetric: the rear pressure rise cancels the front push and the net surface force is zero. The layer breaks the cancellation twice over, first through the wall shear that integrates to a skin-friction force, then through separation, which abandons the rear surface to a low-pressure wake and adds form drag. **6.** Thickness is the wrong measure of importance. Drag is manufactured at the wall, and the wall shear goes as $\eta U/\delta$, so the shrinking layer concentrates rather than dilutes the viscous action; the wake left by a separated layer is also no small object, being exactly what the quadratic drag coefficient is quoting. **7.** At low Reynolds number the viscous region engulfs the entire body, shear rules every part of the flow, and resistance is linear in speed. At high Reynolds number only a thin coat of viscous action surrounds the body within an inviscid sea, separation produces a wake, and resistance goes quadratic; the regime selector decides which geometry the viscous region takes. **8.** Choosing a law becomes checking where the layer sits (compute $\mathrm{Re}$); stating the domain of validity becomes stating the layer's placement; a measurement fitting neither law means the layer itself has shifted, through transition to turbulence or a moved separation point, which is information about the mechanism rather than a failed model.

The block-specific trap is judging the layer by its thickness: it is thin, but drag is manufactured inside it, at the wall and in the wake it leaves behind, so the negligible-looking region is where this whole subject lives.

</div>
</details>

:::

### 17.8 Common Mistakes

**Mistake 1: Treating terminal velocity as a force balance that "turns on" at terminal speed.** The drag force exists at every speed; the balance $mg = bv_{\mathrm{ter}}$ is simply the state where it equals the weight. Before that state is reached, the body accelerates at less than $g$, not at zero.

**Mistake 2: Carrying the vacuum parabola into drag problems.** With drag the flight is asymmetric and the range formulas of vacuum ballistics do not apply, even as approximations, once $R_f \sim 1$. Estimating a baseball's range from the vacuum formula is wrong by a factor of two.

**Mistake 3: Crediting the magnetic field with work.** A charged particle moving in a circle in a uniform field has constant kinetic energy even though its direction changes continuously. The force is always perpendicular to the velocity, so the power is exactly zero at every instant.

### 17.9 Key Results Summary

<div class="table-wrap">

| Result | Statement |
| --- | --- |
| Linear drag law | $\mathbf{f} = -b\mathbf{v}$, with $b = 6\pi\eta r$ for a Stokes sphere |
| Terminal speed (linear) | $v_{\mathrm{ter}} = mg/b$, an attracting fixed point |
| Relaxation time | $\tau = m/b$; velocity transients decay as $e^{-t/\tau}$ |
| Quadratic drag law | $f = c v^2$ with $c = \tfrac{1}{2}C_D\rho A$; holds at $\mathrm{Re} \gg 1$ |
| Terminal speed (quadratic) | $v_{\mathrm{ter}} = \sqrt{mg/c}$; fall profile $v_{\mathrm{ter}}\tanh(gt/v_{\mathrm{ter}})$ |
| Horizontal velocity tail | $v_x \propto 1/t$ at late times; no closed form for the full 2D trajectory |
| Drag ratio | $R_f = (v_0/v_{\mathrm{ter}})^2$ selects vacuum, perturbative, or numerical treatment |
| Cyclotron motion | $r_c = m v_{\perp}/|q|B$, $\omega_c = |q|B/m$ independent of speed; no work done |

</div>

:::note[Quick check]

1. (E) For vertical fall with linear drag, how does the terminal speed depend on the mass, the drag constant $b$, and $g$?
2. (E) Interpret the relaxation time $\tau = m/b$: what does it set, and what does a small value imply about the fall?
3. (M) Two raindrops of the same material have radii $a$ and $2a$. Compare their terminal speeds under Stokes (linear) drag, then under quadratic drag.
4. (M) Explain why the linear drag problem is exactly solvable while the quadratic one is not, given that both equations of motion are first order.
5. (M) In vertical fall under quadratic drag, how does the approach to terminal speed differ structurally from the linear case's exponential relaxation?
6. (M) Show the functional shape of $v_x(t)$ after a horizontal launch under quadratic drag, and give the physical reason for that shape.
7. (H) Define the drag ratio that organises projectile behaviour, and state its small and large limits.
8. (H) Attempt the diagnosis: a coffee filter reaches terminal speed within a few centimetres of release while a steel ball bearing of equal diameter needs metres. Diagnose the regime each obeys.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 7: write the ratio as a comparison of two forces at the instant of launch, then rewrite it using the terminal-speed formula for whichever law you assume.

Slot 8: compare each object's weight to the drag it feels at the observed speeds -- the area-to-weight ratio, not the material, is what separates them.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $v_{\mathrm{ter}} = mg/b$: the weight grows with mass while drag grows only with speed, so doubling the mass doubles the terminal speed and also stretches the relaxation time by the same factor. **2.** It sets the timescale on which the velocity forgets how it started: after a few multiples of $\tau$ the descent is indistinguishable from steady terminal motion, and a small $\tau$ means the transient dies almost at once, so effectively the whole fall happens at terminal speed. **3.** Stokes: $b \propto a$ but $m \propto a^3$, so $v_{\mathrm{ter}} \propto a^2$ and the larger drop falls four times faster. Quadratic: $c \propto a^2$, so $v_{\mathrm{ter}} \propto \sqrt{a}$ and it is only about $\sqrt{2}$ times faster -- the scaling test discriminates the regimes. **4.** Linearity makes superposition available: general solution equals one transient exponential plus the steady state, and in two dimensions the components decouple entirely. Quadratic drag multiplies the components together through the total speed, so they re-couple and no superposition principle exists to rebuild solutions. **5.** The quadratic profile has two regimes rather than one timescale: early on ($v \ll v_{\mathrm{ter}}$) the motion mimics free fall, and only after crossing over does it saturate; the linear case instead has a single exponential with one universal time constant from the first instant. **6.** $v_x(t) = v_{x0}\,m/(m + c\,v_{x0}t)$: a hyperbolic inverse-in-time decay, not an exponential. The deceleration is proportional to $v_x$ times the total speed, so as $v_x$ shrinks the braking weakens only partly, leaving a long algebraic tail (and a logarithmic horizontal [displacement](/glossary/)). **7.** $R_f = c v_0^2/(mg) = (v_0/v_{\mathrm{ter}})^2$: the drag force at launch measured against the weight. As $R_f \to 0$ vacuum ballistics hold with corrections of that order; at $R_f \gtrsim 1$ drag dominates the flight shape and the vacuum parabola fails qualitatively. A hard-hit baseball sits near or above unity, which is why its range is roughly half the vacuum estimate. **8.** The filter is light with large frontal area: its drag ratio is large immediately, its terminal speed is small, and it sits squarely in the quadratic regime, saturating within centimetres. The bearing is dense: gravity outruns drag over the whole observed distance ($R_f \ll 1$), so it falls near-free-fall and its terminal speed is unreachable in a room-sized drop.

The block-specific trap is mixing the regimes: applying the exponential relaxation formula to a quadratic-drag fall, or reading the inverse-time horizontal tail as exponential, is the error that throws terminal speeds off by factors set by the object's size.

</div>
</details>

:::

:::note[Quick check]

1. (E) Describe how a projectile's trajectory under drag differs in shape from the vacuum parabola.
2. (E) Explain why a uniform magnetic field changes a charged particle's direction but never its speed.
3. (M) Derive the cyclotron frequency from the circular-orbit condition, and identify the physical quantity it does not depend on.
4. (M) Explain, in terms of the two velocity components, why the horizontal range under drag falls short of the vacuum range at the same launch speed and angle.
5. (M) Taylor treats the charged particle in a magnetic field in the same chapter as drag. Attempt the structural pairing: what do the two problems genuinely share?
6. (M) State where Stokes' linear drag law holds and where the quadratic law takes over, in terms of the Reynolds number.
7. (H) Attempt the modelling loop: given a measured $v(t)$ curve for an unknown sphere descending in air, decide which drag law applies and how.
8. (H) What does the no-closed-form lesson prescribe for choosing between perturbation theory and numerical integration?

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 7: the Reynolds number is computable straight from the recorded speeds -- start there, and let the shape of the relaxation curve confirm what it suggests.

Slot 8: ask what each method assumes about the size of the drag-to-weight ratio, and which assumption survives when that ratio approaches unity.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Symmetry is lost: the peak migrates toward the launch side, the way down is steeper than the way up was, the particle lands at a sharper angle than it was fired at, and both range and peak height come in below the drag-free numbers at equal launch speed. **2.** The force $q\mathbf{v}\times\mathbf{B}$ stands perpendicular to $\mathbf{v}$ at every instant, so its power, the dot product $\mathbf{F}\cdot\mathbf{v}$, vanishes identically: zero work is done, the kinetic energy is fixed, and the field only steers the motion. **3.** Setting the magnetic force equal to the mass times centripetal [acceleration](/glossary/) gives $|q|v_{\perp}B = m v_{\perp}^2/r_c$, so $r_c = m v_{\perp}/(|q|B)$ and $\omega_c = v_{\perp}/r_c = |q|B/m$. The speed cancels in the ratio: the frequency is independent of how fast the particle travels. **4.** Drag bleeds $v_x$ without pause while gravity plus drag steepen the descent, so the projectile both advances more slowly and stays aloft for less time; the two losses multiply, compounding the range shortfall beyond what either factor alone would predict. **5.** Both forces depend on velocity rather than position, so energy bookkeeping alone cannot deliver the trajectory -- the equations of motion must be integrated in time. Both couple the velocity components to each other, and both hand the problem a characteristic scale (the relaxation time $\tau$, the inverse cyclotron frequency) that organises the solution. **6.** Stokes' law holds at $\mathrm{Re} \ll 1$, the creeping-flow limit where viscosity beats inertia. The quadratic law describes $\mathrm{Re} \gg 1$, where separated, turbulent flow makes resistance scale with the square of the speed. For millimetre-scale objects in air the crossover sits at everyday falling speeds, so raindrops abandon the linear regime almost at once. **7.** Compute the Reynolds number at the observed speeds first -- it is the regime selector. Then test the curve's shape: a single-exponential relaxation with one time constant indicates the linear law, while early free-fall behaviour bending into a plateau identifies the quadratic law, with the plateau itself fixing $v_{\mathrm{ter}} = \sqrt{mg/c}$ as a consistency check. **8.** Perturbation theory earns its keep when the drag ratio is small: expand range and height in powers of $R_f \ll 1$, keep the leading corrections, and the results stay interpretable. Numerical integration takes over once $R_f$ reaches order unity: the expansion drifts from the true trajectory, and stepping the coupled equations is cheaper than pretending the series still converges to anything useful.

The block-specific trap is the vacuum carry-over: reusing the symmetric parabola once $R_f \sim 1$, or crediting the magnetic field with work because the particle curves, is the mistake this chapter exists to break.

</div>
</details>

:::

### 17.10 From Point Masses to Continua: Elasticity and Viscosity

Every force law this course has used acted on ideal point particles or rigid lumps. Real bodies
deform, and the spring constant $k$ that chapter after chapter took as given is not a property
of any material -- it is a continuum property compressed into a lump. One short bridge connects
the point-mass course to that continuum, and it runs through the same two characters this
chapter has been chasing: the elastic response that stores energy and the viscous response that
dissipates it.

**Stress and strain in one dimension.** Pull a rod of length $L$ and cross-sectional area $A$
with a force $F$ along its axis. Divide out the geometry: the **stress** is the force per area,
$\sigma = F/A$, measured in $\mathrm{N/m^2}$ (pascals); the **strain** is the fractional
stretch, $\varepsilon = \Delta L/L$, dimensionless. Hooke's law generalises from "force
proportional to extension" to a statement independent of the specimen's size:

$$
\sigma = Y\,\varepsilon
$$

The proportionality constant $Y$ is **Young's modulus**, a property of the material alone
(steel sits near $2 \times 10^{11}\,\mathrm{Pa}$; aluminium near a third of that). The linear
law holds up to the yield point, past which deformation turns plastic and permanent. Hooke
himself published the relation in 1676 as the anagram *ut tensio, sic vis* -- as the stretch,
so the force -- to hold the priority claim until he could reveal the sentence.

**The spring constant as a continuum limit.** Multiply the stress back by the area and the
strain back by the length:

$$
F = \sigma A = \frac{YA}{L}\,\Delta L
\quad\Longrightarrow\quad
k = \frac{YA}{L}
$$

Every introductory spring constant is this expression in disguise: $Y$ carries the material,
$A/L$ carries the geometry, and the two are cleanly separable. The energy story checks too.
Integrating the work done per unit volume gives the elastic energy density
$u = \tfrac12 Y\varepsilon^2$, which spreads over the rod to the familiar
$\tfrac12 k(\Delta L)^2$ -- the continuum statement contains the discrete one exactly.

**A number to anchor the bridge.** Take a steel rod a metre long with a one-square-centimetre
cross-section carrying a ten-kilonewton load. The stress is
$\sigma = 10^4\,\mathrm{N}/10^{-4}\,\mathrm{m^2} = 10^8\,\mathrm{Pa}$; with
$Y = 2\times10^{11}\,\mathrm{Pa}$ the strain is $\varepsilon = 5\times10^{-4}$, so the rod
stretches half a millimetre. The same rod read as a spring has
$k = YA/L = 2\times10^7\,\mathrm{N/m}$ -- twenty million newtons per metre, six orders of
magnitude beyond a laboratory spring. That gap is why buildings read as rigid while springs
read as soft, although both obey the same law: the difference is geometry times modulus, never
a different physics.

**Generalised Hooke's law, in one line each.** In three dimensions stress and strain become
symmetric tensors related linearly, and an isotropic solid needs two moduli rather than one: a
**shear modulus** $G$ answering twists and tangential tractions, and a **bulk modulus** $B$
answering uniform compression. Young's modulus is a derived combination of the two (with
Poisson's ratio fixing the lateral contraction). The one-dimensional law above is the diagonal,
rod-axis slice of that tensor relation.

**Viscosity as the dissipative analogue.** Replace the elastic rod with a fluid layer of
thickness $d$ sheared between two plates moving at relative speed $v$. The stress the fluid
demands is proportional not to the deformation but to its rate:

$$
\sigma = \eta\,\frac{v}{d}
$$

with $\eta$ the dynamic viscosity in $\mathrm{Pa\cdot s}$ (air near $2\times10^{-5}$, water
$10^{-3}$, honey around $10$). The contrast with elasticity is the whole story: an elastic
stress stores work and hands it back on unloading, while a viscous stress converts the work of
deformation into [heat](/glossary/) at rate $\sigma\dot\varepsilon$ -- the fluid remembers nothing and
returns nothing. This is the molecular origin of the chapter's lumped constants: the Stokes
coefficient $b = 6\pi\eta r$ of Section 17.1 is continuum viscosity dressed as a force law,
and the Reynolds number of Section 17.3 is a stress ratio -- inertial stress $\rho v^2$
measured against viscous stress $\eta v/L$:

$$
\mathrm{Re} = \frac{\rho v L}{\eta} = \frac{\text{inertial stress}}{\text{viscous stress}}
$$

so the regime selector this chapter leaned on throughout was a continuum statement all along.

**Real materials mix both.** Polymers, flesh, and solder sit between the two ideal responses:
their stress depends on strain and strain rate together, the simplest model being
$\sigma = Y\varepsilon + \eta\,\dot\varepsilon$. Loaded quickly such a material responds
elastically; held under load it creeps as the viscous term bleeds the stored energy away. The
pairing this chapter has drawn -- storage against dissipation -- is therefore not a dichotomy
but a mixing ratio, with the elastic solid and the Newtonian fluid as its two ideal ends.

**The honest boundary.** Continuum mechanics is its own field: elasticity theory owns stress
fields, fracture, and elastic waves; fluid dynamics owns the Navier-Stokes equation, boundary
layers, of which Section 17.7 gave the first sketch, and turbulence.
The shared language of both successor fields is dimensionless numbers: this chapter's
$\mathrm{Re}$ is the first of a family (Froude, Mach, Cauchy follow) in which every member is a
ratio of stresses or forces and each one a regime selector in the mould of Section 17.3.
None of that is expressible in point-mass language, and this course stops at the hand-off.
What the bridge buys is interpretability: every spring constant, drag coefficient, and load
limit met so far is a continuum answer seen from outside, and a student who can pass between
$\sigma = Y\varepsilon$ and $k = YA/L$ in both directions owns the connection rather than
memorising either end.

:::note[Quick check]

1. (E) Define stress and strain for a stretched rod, including units, and write the
   one-dimensional Hooke law that links them.
2. (M) Show how the spring constant emerges from the continuum law as $k = YA/L$, and separate
   the material property from the geometric factor.
3. (M) Two rods share length and material, but one has twice the cross-sectional area of the
   other. Compare their stresses under equal load, their strains, and their stored elastic
   energy densities.
4. (M) Attempt the dimensional bridge: express the Reynolds number as a ratio of two stresses,
   and name which regime each stress dominates.
5. (H) Contrast elastic and viscous response to the same shearing deformation: what each does
   with the work done on it, and where that work ends up.
6. (H) Explain why viscosity, not elasticity, fixes the Stokes drag constant of Section 17.1,
   and which regime assumption sits behind that choice.
7. (M) State the honest boundary of this course at the continuum hand-off: name the two fields
   that take over and one phenomenon each owns that point-mass language cannot express.
8. (H) Predict where the linear Hooke law fails for a steel rod under rising load and what
   replaces it beyond that point.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 3: equal load spread over twice the area halves one quantity directly, and everything else
follows through the chain stress, strain, energy density -- keep the algebra ordered. Slot 5:
ask the memory question -- which medium gives the work back on unloading, and which one has
already turned it into molecular motion before the unloading happens.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Stress is the axial force per cross-sectional area, $\sigma = F/A$ in $\mathrm{N/m^2}$;
strain is the fractional elongation, $\varepsilon = \Delta L/L$, dimensionless. The elastic law
binds them as $\sigma = Y\varepsilon$ with $Y$ the Young's modulus of the material. **2.**
Multiply the continuum law through by the area and substitute into the definition of stress:
$F = \sigma A = (YA/L)\Delta L$, so the lumped stiffness is $k = YA/L$. Young's modulus holds
the material content while the slenderness ratio $A/L$ holds the geometry -- a fat short rod is
stiff because of $A/L$, not because its steel differs. **3.** The thicker rod carries half the
stress ($\sigma = F/A$), so its strain halves too through $\sigma = Y\varepsilon$. Energy
density goes as $\tfrac12 Y\varepsilon^2$, so it falls to one quarter -- halving the strain
squares the effect, which is why slender members store more energy per volume at the same load.
**4.** Write $\mathrm{Re} = \rho v L/\eta$ as $\rho v^2/(\eta v/L)$: the numerator is the
inertial stress -- momentum flux scale -- and the denominator is the viscous stress from
Newton's shear law. At $\mathrm{Re} \ll 1$ the viscous stress rules and Stokes' linear drag
holds; at $\mathrm{Re} \gg 1$ the inertial stress rules and the quadratic law takes over. **5.**
The elastic solid parks the work in reversible strain energy and returns it fully on unloading,
like a spring. The viscous fluid has no restoring reference: the work of shearing becomes heat
at rate $\sigma\dot\varepsilon$, warming the fluid, and nothing mechanical comes back. That
asymmetry -- storage versus dissipation -- is the dividing line between the two stress laws.
**6.** A slowly moving sphere drags a creeping flow whose resistance comes from internal shear,
so the force is assembled from the viscosity and the geometry, giving $b = 6\pi\eta r$. The
hidden assumption is $\mathrm{Re} \ll 1$: inertia is neglected entirely, and at ordinary speeds
for everyday objects that assumption fails fast, handing the drag law to the quadratic regime.
**7.** Elasticity theory inherits stress fields, fracture, and elastic waves; fluid dynamics
inherits Navier-Stokes, boundary layers, and turbulence. Point-mass mechanics can express
neither a stress field nor a boundary layer, which is why the course closes with the hand-off
rather than a final formula. **8.** Beyond the yield point the linear relation
$\sigma = Y\varepsilon$ stops holding: deformation turns plastic, the rod takes a permanent
set, and the stress-strain curve bends over -- hardening at first, then failing at the ultimate
stress. None of the elastic formulas, including $k = YA/L$, describe anything past that point.

The block-specific trap is quoting a spring constant as if it were a material property: $k$
mixes Young's modulus with the geometry $A/L$, so comparing rods by their $k$ values alone says
nothing about which material is stiffer.

</div>
</details>

:::

## Cross-References

- **[Newtonian Mechanics Review](/1-classical-mechanics/newtonian-mechanics-review/)**: The modelling loop invoked here (propose, state the domain of validity, measure, revise) is introduced with Newton's second law in the course's opening chapter.
- **[Small Oscillations and Normal Modes](/1-classical-mechanics/small-oscillations-and-normal-modes/)**: Terminal velocity is an attracting fixed point in velocity space, the same equilibrium-and-stability language used there for potentials.
- **[Nonlinear Dynamics and Chaos](/1-classical-mechanics/nonlinear-dynamics-and-chaos/)**: The coupled quadratic-drag equations are a concrete nonlinear system where fixed-point language and numerical integration pay off.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Vector Calculus](https://mathematics.wyattau.com/2-linear-algebra/)
- [Differential Equations](https://mathematics.wyattau.com/docs/differential-equations)

## Related in this track

- [Newtonian Mechanics Review](/1-classical-mechanics/newtonian-mechanics-review/)
- [Nonlinear Dynamics and Chaos](/1-classical-mechanics/nonlinear-dynamics-and-chaos/)
- [Classical Field Theory](/1-classical-mechanics/classical-field-theory/)
- [Small Oscillations and Normal Modes](/1-classical-mechanics/small-oscillations-and-normal-modes/)
