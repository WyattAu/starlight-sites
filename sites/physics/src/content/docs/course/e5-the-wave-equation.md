---
title: "E5: The Wave Equation, Derived"
description: "Newton's second law on a curved string segment produces the wave equation and the speed with it; d'Alembert's 1747 general solution says any shape travels unchanged; and the fight over what counts as a solution forced mathematicians to invent the modern function."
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
    {"name": "E5: The Wave Equation", "url": "https://physics.wyattau.com/course/e5-the-wave-equation/"}
  ]
}
</script>

**Recall prompts.** Before reading: what equation governs small waves on
a string? Where does the wave speed enter, from the medium or from the
motion? Why can two waves be added? Failure to answer is the signal to
read closely.

**The Defect.** The wave equation is presented as a formula,
$v^2\,\partial^2 y/\partial x^2 = \partial^2 y/\partial t^2$, with the
speed quoted from E3 and the equation treated as given. That skips the
only derivation in Stage E that produces a speed rather than assuming
one: Newton's second law on a curved string element, where the net
transverse force comes from the string's *curvature* and the speed
$\sqrt{T/\mu}$ falls out of the arithmetic. The second skip is
linearity: superposition (E4) works because every term in the equation
is proportional to $y$, and saying so turns a mystery into a property.
The third is historical: the equation's general solution triggered a
decades-long dispute over what a "solution" even is, and that dispute
is why "function" has its modern meaning.

**The One-Line Reveal.** A string element pulled by tension on both
ends feels a net transverse force proportional to the string's
curvature, so Newton's law reads $\partial^2 y/\partial t^2 = (T/\mu)
\partial^2 y/\partial x^2$: the speed $\sqrt{T/\mu}$ is derived, not
declared, and the equation's linearity makes every wave on every
string addable.

**History.** Jean le Rond d'Alembert published the wave equation in
1747, in *Recherches sur la courbe que forme une corde tendue mise en
vibration*, deriving it for the vibrating string and solving it in
general form: $y = f(x + vt) + g(x - vt)$, any two shapes travelling
opposite ways. Euler extended the solution to arbitrary profiles, and
then the argument began. Daniel Bernoulli claimed the general solution
was a sum of sinusoids, d'Alembert and Euler objected that a sum of
smooth sinusoids cannot represent a string released from a bent,
angular shape (a pluck has a corner), and the dispute over which
functions are admissible ran for half a century and forced
mathematicians to define what a function *is*. Lagrange sided against
the trigonometric series; Joseph Fourier revived it in 1807 for heat
flow, published the *Théorie analytique de la chaleur* in 1822, and
was fought by Lagrange to the end; Dirichlet's 1829 convergence proof
settled the mathematics. Physics had been right about the string all
along: plucked strings demonstrably vibrate in corners, so the corner
needed to be a solution, and the mathematics grew to fit the physics.

## 1. The String Element, Under Tension

Take a string of tension $T$ and linear density $\mu$, displaced by
$y(x, t)$ with small slopes. An element of length $dx$ is pulled by
$T$ along the string on both sides; the *net* transverse force is the
difference of the two vertical components, which is $T$ times the
slope difference:

$$
F_y = T\left[\frac{\partial y}{\partial x}(x + dx) -
\frac{\partial y}{\partial x}(x)\right] = T\frac{\partial^2
y}{\partial x^2}\,dx
$$

The element's mass is $\mu\,dx$, so Newton's second law gives

$$
\mu\,dx\,\frac{\partial^2 y}{\partial t^2} = T\frac{\partial^2
y}{\partial x^2}\,dx
$$

$$
\boxed{\frac{\partial^2 y}{\partial t^2} = \frac{T}{\mu}
\frac{\partial^2 y}{\partial x^2}}
$$

the wave equation with $v^2 = T/\mu$. The speed came from the medium,
and curvature is the restoring mechanism: a straight string element
feels no net transverse force, a bent one does, which is why a
plucked string's corner immediately splits into two corners running
opposite ways.

## 2. The General Solution and Why Waves Add

D'Alembert's solution,

$$
y(x, t) = f(x - vt) + g(x + vt)
$$

can be checked by substitution: differentiating twice in each variable
returns the equation identically, for *any* twice-differentiable
$f$ and $g$. The interpretation is direct: $f(x - vt)$ is the profile
$f$ shifted right by $vt$ each second, a rigid shape moving at $v$;
$g(x + vt)$ is its mirror traveller. Linearity is the equation's
deeper property: if $y_1$ and $y_2$ are solutions, so is $y_1 + y_2$,
because the equation contains $y$ only through linear terms. That one
sentence is the licence for E4's entire superposition catalogue, and
it fails the moment the string's response becomes nonlinear (a
stretching spring, a large-amplitude whip), which is why two large
waves on a rope can genuinely interact where two small ones cannot.

## 3. From General Solution to Standing Waves

Impose boundary conditions, $y = 0$ at both ends of length $L$, and
the continuous family of travelling solutions collapses to a discrete
set: standing waves with $L = n\lambda/2$, the harmonics of E4. The
procedure, separation of variables, turns the wave equation into an
eigenvalue problem whose eigenfunctions are the sinusoids and whose
eigenvalues are the allowed frequencies. Any allowed motion of the
string is a sum of those modes with mode-dependent amplitudes, which
is the spectrum viewpoint: a plucked string's angular corner is
analysed into sinusoids, each ringing at its own frequency with its
own Q from E2, and the ear hears the whole recipe at once.

**Ponder (attempt the corner).** A string is plucked into a triangular
kink, not a smooth curve. Attempt to explain why the kink is a valid
initial shape for the wave equation's solution, and what happens to
the corner the instant the string is released.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

At the corner the curvature $\partial^2 y/\partial x^2$ is undefined,
but that is a technicality the physics resolves: the ideal corner is a
limit of sharp bends, and each bend feels a transverse force. On
release, the corner does not persist as a corner; it splits into two
corners of half the height running in opposite directions along the
string, reflecting from the ends and returning, the shape d'Alembert's
$f(x - vt) + g(x + vt)$ describes with $f = g$ a triangle. The ear
never hears a corner travel, because the ear hears the mode spectrum:
the triangle's spectrum is rich in harmonics, and the corner is what
the harmonics' sum looks like at $t = 0$.

</div>
</details>

**Ponder (attempt the Fourier claim).** Attempt to see Lagrange's
objection: how can a sum of smooth sinusoids represent a shape with a
sharp corner, and what does the answer say about what "represent"
means?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Each sinusoid is smooth everywhere, so any finite sum is smooth, and
no finite sum can produce a corner: Lagrange's objection was sound
against finite sums. The resolution is that the sum is infinite, and
convergence is only pointwise: with enough terms, the sum matches the
corner everywhere except an ever-shrinking neighbourhood of the kink,
where the partial sums overshoot (the Gibbs phenomenon) and settle.
"Represent" means convergence in the mean, not equality term by
term. The physics did not care: the string's energy resides in the
modes, and the mode decomposition was right before the mathematics
caught up, which is why Fourier analysis now runs everything from
MP3 to MRI.

</div>
</details>

:::note[Quick check]

1. (E) Verify by substitution that $f(x - vt)$ solves the wave equation
   for any twice-differentiable $f$, and state what this says about
   wave shapes.
2. (E) A string has $T = 700\,\text{N}$ and $\mu = 6.2\,\text{g/m}$.
   Compute $v$, and the fundamental for $L = 0.50\,\text{m}$.
3. (M) Derive the net transverse force $T\,dx\,\partial^2 y/\partial x^2$
   on a string element, and state the two approximations used.
4. (M) A wave $y = A\sin(kx - \omega t)$: compute the wave equation's two
   sides explicitly, and read off the dispersion relation.
5. (M) Trap: "the wave equation's solution is a sinusoid." Decide what is
   true, what the sinusoid is, and what d'Alembert's contribution
   was.
6. (M) Two waves $y_1 = A\sin(kx - \omega t)$ and $y_2 = A\sin(kx - \omega
   t + \pi)$ overlap. Compute the sum, and state the energy's
   whereabouts.
7. (H) Decide why the ideal string is non-dispersive and water is not,
   from the form of each medium's equation.
8. (H) Synthesise with E1 and E2: the string's modes are coupled
   oscillators. Decide what the mode frequencies depend on, what the
   pluck sets, and why a low-Q string's note dies before a high-Q
   one's.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\partial^2 f/\partial t^2 = v^2 f''$ and $\partial^2 f/
\partial x^2 = f''$, so both sides match the equation. Any rigid
profile travels unchanged: the ideal string is nondispersive and
shape-preserving. The tempting shortcut is verifying a solution at one instant; the error is that the wave equation constrains all time, and only substitution into the PDE proves the travelling wave. **2.** $v = \sqrt{700/0.0062} \approx 336\,
\text{m/s}$; $f_1 = v/2L = 336/1.0 \approx 336\,\text{Hz}$, about the
fourth guitar fret's E. **3.** The slope difference across $dx$ is
$\partial^2 y/\partial x^2\,dx$, multiplied by tension; the
approximations are small slope (tension constant along the string)
and small displacement (the string's length changes negligibly).
**4.** $\partial^2 y/\partial t^2 = -\omega^2 y$ and $v^2\partial^2
y/\partial x^2 = -v^2k^2 y$, so the equation requires $\omega^2 =
v^2k^2$, the dispersion relation $\omega = vk$. **5.** True only as a
building block: sinusoids are the eigenfunctions that satisfy the
boundary conditions, and the general solution is their superposition.
D'Alembert's contribution was the general travelling solution, which
is what makes the sinusoid decomposition optional rather than
mandatory. **6.** $y_1 + y_2 = 0$ everywhere: complete cancellation
on a line. The energy is not destroyed; this exact cancellation needs
the two waves to be exactly counter-phased, and in any real setup the
cancelled field reappears in the surrounding constructive regions or
is absorbed by the sources that cancelled it. **7.** The ideal
string's equation has a single constant $v^2$, so every wavelength
travels at the same speed. Water's gravity-wave equation carries a
$k$-dependent speed ($v^2 = g/k$ for deep water), so different
wavelengths separate: the dispersion lives in the equation's
structure, not in a correction term. **8.** Mode frequencies $f_n =
nv/2L$ depend on tension, density, and length; the pluck sets each
mode's amplitude (a pluck near the $n$th-mode antinode feeds that
mode most); and the ring-down time is $Q/\pi f$ per mode, so a low-Q
mode dies first and the string's recipe shortens, which is why an
old string's sound loses its brightness before its pitch.

</div>
</details>

:::

## Worked Example: The Piano's Plain Steel String

**Problem.** A piano's plain steel string is $1.0\,\text{mm}$ in
diameter, $0.50\,\text{m}$ long, tensioned at $700\,\text{N}$. Compute
its linear density, wave speed, and fundamental, then decide what the
bass strings' copper winding is for.

**Solution.** Steel's density is $7860\,\text{kg/m}^3$, so the linear
density is

$$
\mu = \rho\,\pi r^2 = 7860 \times \pi(5.0\times10^{-4})^2 \approx
6.2\times10^{-3}\,\text{kg/m}
$$

$$
v = \sqrt{\frac{T}{\mu}} = \sqrt{\frac{700}{6.2\times10^{-3}}}
\approx 337\,\text{m/s}, \qquad f_1 = \frac{v}{2L} \approx 337\,\text{Hz}
$$

Bass notes need $f_1$ down around $30\,\text{Hz}$, and with plain steel
that needs $L \approx 5.6\,\text{m}$ at this tension: a piano-sized
impossibility. The winding adds mass per length without adding
stiffness, dropping $v = \sqrt{T/\mu}$ while keeping $T$ high enough
for a workable string: a wound bass string at ten times the linear
density runs at about $107\,\text{m/s}$ and reaches $30\,\text{Hz}$ in
$1.8\,\text{m}$. The wave equation's ratio is the whole design:
tension buys speed for treble clarity, mass buys length for bass
reach. $\blacksquare$

## Common Pitfalls

- **Memorising the equation without the derivation.** The derivation
  is where $v = \sqrt{T/\mu}$ comes from, and it is short: skip it and
  the speed becomes a magic number.
- **Assuming superposition is universal.** It is a property of linear
  equations; nonlinear media (shock waves, solitons, strong fields)
  violate it, and E4's catalogues are idealisations.
- **Confusing the wave equation's $v$ with the particles' speed.** The
  equation governs the pattern; the medium's pieces oscillate with
  speeds of order $\omega A$, unrelated to $v$.
- **Expecting corners to be excluded.** The ideal equation admits
  non-smooth initial data in the pointwise-convergence sense, and the
  physics of a real pluck was ahead of the mathematics for fifty
  years.

## Cross-References

- **[E3: Waves](/course/e3-waves/)**: the speeds this chapter derives.
- **[E4: Superposition and Music](/course/e4-superposition-and-music/)**:
  the standing waves that are the equation's eigenfunctions.
- **[E2: Damping and Resonance](/course/e2-damping-and-resonance/)**:
  what losses do to each mode the equation produces.
- **[Stage G: Light](/hub/)**: where the same equation appears with
  electric and magnetic fields in place of $y$.
