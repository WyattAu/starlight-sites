---
title: "E1: Oscillators: the Harmonic Model and Its Limits"
description: "Why every potential near a minimum behaves like a spring, the derivation from F = -kx to sinusoidal motion, the pendulum's amplitude-dependent period that Galileo got wrong, and the small-oscillation approximation that built spectroscopy."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-e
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
    {"name": "Stage E", "url": "https://physics.wyattau.com/course/"},
    {"name": "E1: Oscillators", "url": "https://physics.wyattau.com/course/e1-oscillators/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is the defining property of
simple harmonic motion? Does a pendulum's period depend on its
amplitude? On its mass? Failure to answer is the signal to read closely.

**The Defect.** Simple harmonic motion is delivered as a formula,
$x = A\cos(\omega t)$, plus a table of look-alike equations for the
spring, the pendulum, and the LC circuit. Three defects follow. The
derivation, that $F = -kx$ forces sinusoidal motion by substitution, is
skipped, so the student cannot tell which systems obey the model and
which merely resemble it. The pendulum's isochronism is stated as exact,
when Galileo knew his measurement had an amplitude correction and
Huygens built cycloidal cheeks precisely to remove it. And the model's
deepest claim, that *every* potential near a minimum is approximately
harmonic, is never made, so the chapter reads as one example among many
instead of the near-universal first approximation it is.

**The One-Line Reveal.** A restoring force proportional to displacement
has sinusoidal motion with $\omega^2 = k/m$, and because every smooth
potential has a parabolic bottom, every system displaced slightly from
stable equilibrium is a simple harmonic oscillator with frequency set by
the curvature $U''$.

**History.** Galileo discovered the pendulum's isochronism around 1602,
watching a suspended lamp swing in Pisa's cathedral, and proposed timing
with it; his accounts claim the period is amplitude-independent, and his
own tables show a small amplitude correction that he recorded without
resolving. Christiaan Huygens solved the problem in 1656 by patenting
the pendulum clock, and in the *Horologium Oscillatorium* (1673) proved
that exact isochronism requires the bob to follow a cycloid, fitting his
clocks with cycloidal cheeks that constrain the string. The spring law
is Robert Hooke's, published in 1676 as the anagram "ut tensio, sic
vis", as the force of a spring is proportional to its tension; Hooke
and Newton were enemies, and the law that powers this chapter is the
one Hooke kept. The mathematics of the solution is Euler's, from the
1740s, using the exponential form of the trigonometric functions.

## 1. From $F = -kx$ to Sine Waves

A mass on a spring obeys $F = -kx$, so Newton's second law gives

$$
m\frac{d^2x}{dt^2} = -kx \quad\Longrightarrow\quad
\frac{d^2x}{dt^2} + \omega^2 x = 0, \qquad \omega^2 = \frac{k}{m}
$$

Substituting $x = A\cos(\omega t + \varphi)$ satisfies the equation
identically, because differentiating twice brings down $\omega^2$ and
the cosine returns. No other function does: the sinusoid is forced by
the equation, not chosen for convenience. The amplitude $A$ and phase
$\varphi$ are set by the initial conditions; the frequency is not, it
is set by the system's own $k$ and $m$. That is the model's signature:
change how far you pull and the motion scales in size but not in time.

## 2. The Energy Ledger

The oscillator's energy is

$$
E = \tfrac{1}{2}kx^2 + \tfrac{1}{2}mv^2 = \tfrac{1}{2}kA^2
$$

constant, sloshing between potential (full at the turning points) and
kinetic (full at the centre) twice per period. This is C3's parabolic
well inhabited by a marble, and the energy formula is why amplitude
enters as a square: doubling the swing stores four times the energy,
while the period stays put.

## 3. The Pendulum, and Its Small Print

A pendulum's restoring force comes from gravity's tangential component,
$-mg\sin\theta$, and $\sin\theta \approx \theta$ only for small angles:

$$
mL\frac{d^2\theta}{dt^2} = -mg\sin\theta \;\xrightarrow{\text{small } \theta}\;
\frac{d^2\theta}{dt^2} + \frac{g}{L}\theta = 0
$$

so $T_0 = 2\pi\sqrt{L/g}$, independent of mass and, in this
approximation, of amplitude. The exact period involves an elliptic
integral,

$$
T = T_0\left(1 + \frac{\theta_0^2}{16} + \frac{11\theta_0^4}{3072} + \cdots\right)
$$

which grows with amplitude: a $30^\circ$ swing runs about $1.7\%$ slow.
This is why Huygens' cycloidal cheeks mattered for a precision clock and
why "the period does not depend on amplitude" is an approximation with
a known error, not a law.

## 4. Why the Model Is Nearly Universal

Expand any smooth potential about a stable minimum: $U(x) = U_0 +
\tfrac{1}{2}U''(x_0)\,\delta^2 + \cdots$, the linear term vanishing at
an equilibrium. The leading term is a parabola with effective spring
constant $k = U''(x_0)$, so small oscillations about *any* stable
equilibrium are simple harmonic with $\omega = \sqrt{U''/m}$. C3's
argon dimer vibrates harmonically for the same reason a tuning fork
does: every well has a parabolic bottom. The model's limits are the
size of the domain: large amplitudes sample the cubic and quartic terms,
the frequency becomes amplitude-dependent (anharmonicity), and the
motion is no longer sinusoidal.

**Ponder (attempt the paradox).** A $1\,\text{kg}$ bob and a
$5\,\text{kg}$ bob on identical $1\,\text{m}$ strings have the same
period. Attempt to explain why mass cancels, and then predict what
changes for the same pendulum on the Moon and what does not.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The restoring force is $mg\sin\theta$, proportional to $m$, and the
inertia is $mL\ddot\theta$, also proportional to $m$: mass sits on both
sides and cancels, leaving $T = 2\pi\sqrt{L/g}$. On the Moon,
$g_\text{Moon} \approx 1.62\,\text{m/s}^2$, so the period grows to
$2\pi\sqrt{1/1.62} \approx 4.9\,\text{s}$, about $2.5$ times Earth's:
weaker gravity is a weaker spring. What does not change is the mass
independence, which comes from the cancellation, not from gravity's
strength. The same logic is why grandfather clocks keep time on the
Moon with long pendulums, and why a pendulum clock carried to orbit
stops entirely, with no gravity to restore.

</div>
</details>

**Ponder (attempt the slow pendulum).** A pendulum released at $90^\circ$
from vertical runs measurably slower than its small-amplitude period.
Attempt to explain the slowdown from the shape of $U(\theta)$, using
C3's curvature language, and decide whether the model's frequency can
be saved by any single number.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$U(\theta) = mgL(1 - \cos\theta)$ has curvature $mgL$ at the bottom and
falls away at larger angles, since $\cos$ flattens: the well is
steeper than a parabola near its bottom and shallower outward, so the
bob spends more of its cycle in the slow outer region and the average
speed effect lengthens the period. The expansion's first correction,
$\theta_0^2/16$, is that flattening made quantitative. No single
number saves the frequency, because the period now depends on
amplitude: anharmonicity is the loss of the model's signature, that
changing the swing changes only the size and not the time.

</div>
</details>

:::note[Quick check]

1. (E) A spring with $k = 50\,\text{N/m}$ carries $0.20\,\text{kg}$.
   Compute $\omega$, the period, and the frequency.
2. (E) The same spring is pulled $0.10\,\text{m}$ and released. Compute the
   maximum speed and the total energy.
3. (M) Derive $T_0 = 2\pi\sqrt{L/g}$ from the small-angle pendulum
   equation, and state the two approximations used.
4. (M) Compute the period of a $1.0\,\text{m}$ pendulum at $5^\circ$ and at
   $60^\circ$ amplitude, and state the percentage difference.
5. (M) Trap: "the pendulum's period is independent of amplitude because
   Galileo proved it." Decide what is true, what the proof is worth,
   and what Huygens did about the error.
6. (M) A $0.30\,\text{kg}$ block on $k = 120\,\text{N/m}$ passes the centre
   at $1.5\,\text{m/s}$. Compute the amplitude and the energy.
7. (H) A torsional oscillator (balance wheel) with $I = 5\times
   10^{-7}\,\text{kg}\,\text{m}^2$ and torsion constant $\kappa =
   8\times10^{-6}\,\text{N}\,\text{m/rad}$ beats at what frequency?
   State why a watch's balance wheel must be temperature-compensated.
8. (H) Synthesise with C3: state the curvature-to-frequency rule
   $\omega = \sqrt{U''/m}$, apply it to the Lennard-Jones potential
   ($U''(r_0) \approx 57\varepsilon/\sigma^2$), and explain why the
   same rule makes *every* molecule vibrate when barely excited.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\omega = \sqrt{50/0.20} = 15.8\,\text{rad/s}$;
$T = 2\pi/\omega \approx 0.40\,\text{s}$; $f \approx 2.5\,\text{Hz}$. The tempting shortcut is reading SHM from any periodic motion; the error is that SHM requires a restoring force proportional to displacement, and pendulums only obey it in the small-angle limit.
**2.** $E = \tfrac{1}{2}kA^2 = \tfrac{1}{2}(50)(0.01) = 0.25\,\text{J}$;
$v_\text{max} = A\omega = 0.10 \times 15.8 \approx 1.6\,\text{m/s}$.
**3.** $\ddot\theta + (g/L)\theta = 0$ matches the harmonic equation
with $\omega^2 = g/L$, so $T_0 = 2\pi\sqrt{L/g}$; approximations: the
small-angle sine replacement and the massless, inextensible string.
**4.** $T_0 = 2.01\,\text{s}$; at $5^\circ$ ($0.087\,\text{rad}$),
correction $\approx 0.0005$, period $2.01\,\text{s}$; at $60^\circ$
($1.047\,\text{rad}$), $1 + 1.047^2/16 \approx 1.068$, period
$2.14\,\text{s}$: about $7\%$ slower, unmistakable to a clock.
**5.** True within the small-angle approximation, which Galileo's
tables exceeded: his claim outran his data, and the exact period grows
with amplitude. Huygens built clocks whose bob follows a cycloid,
where the isochronism is exact; the correction is the difference
between a toy and an instrument. **6.** $E = \tfrac{1}{2}mv^2 =
\tfrac{1}{2}(0.30)(2.25) = 0.34\,\text{J}$, so $A = \sqrt{2E/k}
= \sqrt{0.00563} \approx 0.075\,\text{m}$. **7.** $\omega =
\sqrt{\kappa/I} = \sqrt{16} = 4\,\text{rad/s} \approx 0.64\,\text{Hz}$;
the torsion constant drifts with temperature, and a watch gaining or
losing seconds per day is a drifting $k$, so alloys are chosen whose
$\kappa$ cancels the thermal expansion. **8.** $\omega =
\sqrt{U''/\mu}$ with $\mu$ the reduced mass; for argon it gave
$\approx 5\times10^{12}\,\text{rad/s}$. Every smooth potential has a
parabolic bottom, so any molecule displaced slightly from its bond
length feels a restoring force proportional to the displacement and
vibrates harmonically: the approximation on which all of vibrational
spectroscopy is built.

</div>
</details>

:::

## Worked Example: Measuring $g$ with a Pendulum

**Problem.** A student times $50$ swings of a $1.000\,\text{m}$ pendulum
released at $5^\circ$ and measures $100.3\,\text{s}$. Compute $g$, the
amplitude correction, and the experiment's dominant uncertainty.

**Solution.** The period is $T = 100.3/50 = 2.006\,\text{s}$. Ignoring
amplitude:

$$
g = \frac{4\pi^2 L}{T^2} = \frac{39.478 \times 1.000}{4.024} =
9.811\,\text{m/s}^2
$$

The amplitude correction at $5^\circ$ ($0.0873\,\text{rad}$) is
$\theta_0^2/16 \approx 4.8\times10^{-4}$, about $0.05\%$, shifting $g$
by $0.005$, far below the timing uncertainty. The dominant uncertainty
is the timing itself: $0.1\,\text{s}$ over $100.3\,\text{s}$ is
$0.1\%$, which propagates as $2 \times 0.1\% = 0.2\%$ into $g$, about
$0.02\,\text{m/s}^2$. Timing many swings divides the human reaction
error by the count, which is why the method beat single-swing timing
for two centuries: the physics was known, the statistics were the
instrument. $\blacksquare$

## Common Pitfalls

- **Assuming isochronism at all amplitudes.** The exact period grows
  with amplitude, and the correction is measurable above roughly
  $10^\circ$.
- **Reading $T = 2\pi\sqrt{m/k}$ for a pendulum.** The pendulum's
  period has no mass in it; the spring's does, and the difference is
  whether gravity or the spring supplies the restoring force.
- **Forgetting that $\omega$ is not $\omega_0$ when damping or driving
  exists.** The natural frequency belongs to the undamped model;
  E2's driven response peaks slightly below it.
- **Applying the model outside its domain.** Large swings, stiff
  bending, or strongly nonlinear potentials need the higher terms, and
  the sinusoid stops being a solution.

## Cross-References

- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the parabolic bottom that makes every well a spring.
- **[E2: Damping and Forcing](/course/e2-damping-and-resonance/)**: what
  friction and a periodic push do to this motion.
- **[E3: Waves](/course/e3-waves/)**: the oscillator coupled to its
  neighbours becomes a wave.
- **[B5: Circular Motion](/course/b5-circular-motion/)**: the other
  place $\omega$ appears, and why uniform circular motion projects onto
  a sinusoid.
