---
title: "K4: The Schrodinger Equation and Probability Amplitudes"
description: "Debye's after-colloquium remark, Schroedinger's Alpine Christmas and four papers in 1926, the wave equation whose amplitudes are probabilities, the"
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-k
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
    {"name": "Stage K", "url": "https://physics.wyattau.com/course/"},
    {"name": "K4: The Schrodinger Equation", "url": "https://physics.wyattau.com/course/k4-the-schrodinger-equation/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does the wavefunction's
square mean? Why is energy quantized? What does the Schrödinger
equation look like? Failure to answer is the signal to read closely.

**The Defect.** The Schrödinger equation is presented as a formula to
apply, with its two real contents compressed. First: it is a wave
equation for an *amplitude*, a complex number at every point whose
squared magnitude (Born's rule) gives probability, and nothing in it
is a classical wave of stuff. Second: quantization is not a postulate
but a *consequence*: demanding the wave fit its boundary conditions
selects discrete allowed energies, exactly as I4's boundary
conditions selected standing waves. A particle in a box quantizes
because its wave must have nodes at the walls; the atom quantizes
because its wave must not blow up at infinity.

**The One-Line Reveal.** Replace the electron's trajectory with an
amplitude $\psi(x,t)$ evolving by $i\hbar\,\partial\psi/\partial t =
\hat{H}\psi$, read $|\psi|^2$ as probability density, and every
allowed energy is an eigenvalue of the boundary-fitting problem:
quantization is standing-wave arithmetic, not a decree.

**History.** At a Zurich colloquium in late 1925, after a talk on de
Broglie's matter waves, Peter Debye remarked that one cannot have a
wave without a wave equation, and Schroedinger should find it.
Schrödinger took the Christmas holidays in the Alps (accompanied, by
his own account, in a way that kept the quantum of biography discreet)
and produced "Quantisierung als Eigenwertproblem," four papers in
early 1926 containing the equation, the hydrogen solution, and the
proof that his wave mechanics and Heisenberg's matrix mechanics
(1925, the earlier and stranger formalism) were the same theory.
Max Born supplied the meaning that summer: the wavefunction's square
is probability, not matter density, a reading Schrödinger himself
resisted and Einstein never accepted ("God does not play dice," and
Schrödinger's 1935 cat was his protest). The equation has never been
repealed: it is the most-verified equation in physics, and every
molecule, chip, and laser this century runs on it.

## 1. The Equation and the Amplitude

$$
i\hbar\,\frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m}
\frac{\partial^2 \psi}{\partial x^2} + U(x)\,\psi
$$

Schrödinger's equation is the amplitude's law of motion: kinetic
term plus potential term, with $i$ making it a wave equation in
phase. The amplitude $\psi$ is complex; nothing observable *is*
$\psi$, and Born's rule reads

$$
P(x) = |\psi(x)|^2
$$

as the probability density of finding the particle at $x$,
normalized so the total probability is one. The structure repeats
C3's landscape with a new tenant: where $U(x)$ has a well, $\psi$
fits standing patterns whose shapes (eigenfunctions) come with
definite energies (eigenvalues), and the ground state always
*oscillates*, never at rest, the quantum jitter that survives at
zero temperature.

## 2. The Particle in a Box: Quantization from Walls

Confine a particle to a segment $0 < x < L$ with infinite walls:
$\psi$ must vanish at both ends, so only standing waves fit:

$$
\psi_n = \sqrt{\frac{2}{L}}\sin\frac{n\pi x}{L}, \qquad
E_n = \frac{n^2 h^2}{8mL^2}, \quad n = 1, 2, 3, \ldots
$$

The energies are discrete because the *boundaries* are, exactly as
I4's pipe selected its harmonics: quantization is boundary-condition
arithmetic. Shrink the box and the energies rise as $1/L^2$, which
is confinement energy (F3's kinetic pressure made quantum), and no
energy lies between the levels: the particle is found with $E_1$,
$E_2$, and never in between, though the *amplitudes* can be any
superposition.

**Ponder (attempt the invention).** Attempt to see what Debye's
remark demanded: given $\lambda = h/p$ and $E = hf$, what variables
must a matter-wave equation relate, and what does the complex $i$
buy that a real wave equation cannot?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The equation must relate energy and momentum (de Broglie's two
relations) to space and time derivatives, with the Planck constant
as exchange rate. The $i$ is the purchase: it makes the equation
first-order in time while second-order in space, so specifying
$\psi$ *now* determines all futures without needing $\partial
\psi/\partial t$, and the phase oscillates rather than the
amplitude: probability flow, not stuff flowing. Schrödinger
originally wrote a real version (the Klein-Gordon equation's
ancestor); the complex version is the one that matches the
atom, and the $i$ is why quantum states are phases as much as
sizes.

</div>
</details>

**Ponder (attempt Born's rule).** Attempt to decide why $|\psi|^2$
and not $\psi$: what happens to probabilities when two paths'
amplitudes add, and why does the double-slit experiment's
single-photon arithmetic (I2's ponder realized) force the square?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Amplitudes add, probabilities multiply: if $\psi$ were itself the
probability, adding a path could only increase it, and dark fringes
(impossible arrivals) could not exist. Squaring lets the
*interference term* go negative, cancelling arrivals that each path
alone would allow: $\psi_1 + \psi_2$ squared carries the cross term
that makes dark bands. The single-photon experiment clinches it:
one dot per photon with fringes in the accumulated statistics is
exactly "amplitude wave, squared probability," Born's rule measured
rather than asserted.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) Compute the ground-state energy of an electron confined to a
   $1\,\text{Å}$ box, and compare with hydrogen's $13.6\,\text{eV}$.
2. (E) The same box, level $n = 3$: compute the energy, and the number
   of nodes in $\psi_3$.
3. (M) Identify the two boundary conditions the box imposes, and why the
   levels must be discrete.
4. (M) Write the time-independent Schrödinger equation for the box, and
   verify $\psi_n$ satisfies it with $E_n$.
5. (M) Trap: "energy is quantized because physics forbids other
   energies." Decide what quantization is, and what a
   superposition of two levels represents.
6. (M) Compute the confinement energy of an electron squeezed to
   $0.1\,\text{nm}$ versus $1\,\text{nm}$, and connect to F3's
   kinetic pressure.
7. (H) State why the ground state cannot be a standing still: what
   does $\psi_1$ look like, and what does its curvature cost?
8. (H) Synthesise with I4's standing waves and E5's eigenfunctions:
   state what the box's $\psi_n$ and the string's modes share, and
   what the Born rule adds that no classical mode ever carried.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the ground state cannot be flat because the walls force curvature; the quantum jitter that survives at zero temperature is structural, not thermal. Slot 8: the Born rule's probabilities come from the amplitude's square, not from the amplitude itself.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $E_1 = h^2/8mL^2 = (6.626\times10^{-34})^2/(8 \times
9.11\times10^{-31} \times 10^{-20}) \approx 6.0\times10^{-18}\,
\text{J} \approx 38\,\text{eV}$, three times hydrogen's ground
state: confinement to atom size costs atom-scale energies, the
right order for free. The tempting shortcut is reading the wavefunction's value as a matter density; the mistake is that the squared modulus is the amplitude rule, and the complex phase is where interference lives.
**2.** $E_3 = 9E_1 \approx 340\,\text{eV}$; $\psi_3$ has two
interior nodes (the sine completes one and a half periods): the
node count is $n - 1$, the level's fingerprint.
**3.** $\psi(0) = 0$ and $\psi(L) = 0$ (the wave cannot leak into
infinite walls); discreteness follows because only wavelengths
that fit an integer number of half-periods satisfy both.
**4.** $-\hbar^2\psi''/2m = E\psi$ inside the box; substituting
$\psi_n$ gives $-\hbar^2(-n\pi/L)^2\psi/2m = (n^2h^2/8mL^2)\psi$,
checking out since $\hbar^2\pi^2/2mL^2 = h^2/8mL^2$.
**5.** Quantization is a boundary-consequence: the *amplitudes* can
be any superposition $\alpha\psi_1 + \beta\psi_2$, so intermediate
states exist as states; what is forbidden is measuring an energy
between the eigenvalues, which is a different sentence from
"other energies don't exist."
**6.** $E \propto 1/L^2$: tenfold squeeze costs a hundredfold
energy, $3800\,\text{eV}$ versus $38\,\text{eV}$: squeezing an
electron is expensive, the quantum origin of degeneracy pressure
that holds up white dwarfs (Stage L).
**7.** $\psi_1$ is a half-sine, curved everywhere, with curvature
$\psi'' \neq 0$: kinetic energy is $\hbar^2\psi''^2/2m$ integrated,
and zero curvature would need $\psi$ flat, incompatible with
vanishing at both walls. The ground state oscillates because
confinement plus smoothness *forces* curvature: the quantum jitter
that no amount of cooling removes.
**8.** Both are boundary-fitted standing waves with eigenvalues,
the same mathematics I4's pipe and E5's string ran; the Born rule
adds that the eigenfunction's square is a probability, a meaning
no classical mode ever carried: the mathematics is old, the
ontology is new.

The trap is reading quantization as a decree forbidding other
energies: the mistake is missing that discreteness is a boundary
consequence, only wavelengths fitting integer half-periods survive
the walls, and the wavefunction's value is an amplitude whose square,
not itself, carries probability.

</div>
</details>

:::

## Worked Example: The Atom-Sized Box

**Problem.** Model a hydrogen atom crudely as an electron confined
to a sphere of radius $0.5\,\text{Å}$ (the Bohr radius). Estimate
the confinement energy, compare with hydrogen's measured
$13.6\,\text{eV}$ ionization energy, and decide what the comparison
says about the atom's structure.

**Solution.** Take $L \sim 1\,\text{Å}$ (a sphere's standing wave
fits roughly in a box of its diameter's scale):

$$
E_1 \approx \frac{h^2}{8mL^2} \approx 38\,\text{eV}
$$

Hydrogen's binding energy is $13.6\,\text{eV}$, the same order: the
crude box says an electron squeezed to atomic size *must* carry
tens of electron-volts, and Coulomb attraction supplies exactly the
well whose bottom sits near that energy. The atom is a standing
wave in a Coulomb well, and the Bohr radius is where the well's
depth and the confinement cost balance: an energy-eigenvalue
argument K4's equation makes precise, and L1's chapter will do
exactly that with the real potential. $\blacksquare$

## Common Pitfalls

- **Picturing $\psi$ as a material wave.** It is a complex amplitude
  in configuration space; its square is probability, and nothing
  observable is $\psi$ itself.
- **Believing quantization is a fundamental decree.** It follows
  from boundary conditions; free particles have continuous
  energies, and bound ones quantize because their waves must fit.
- **Forgetting the superposition rule.** Amplitudes can combine
  levels freely; quantization restricts *measurement outcomes*, not
  the states, and the distinction is the measurement postulate's
  doorway.
- **Ignoring the ground state's motion.** Zero-point energy is
  structural, not thermal: no cooling reaches it, and chemistry's
  stability depends on it.

## Cross-References

- **[K3: Matter Waves](/course/k3-matter-waves-and-the-double-slit/)**:
  the amplitudes this equation evolves.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the wells whose bottoms host these standing states.
- **[E5: The Wave Equation](/course/e5-the-wave-equation/)**: the
  eigenvalue mathematics inherited.
- **[L1: The Hydrogen Atom](/course/l1-the-hydrogen-atom/)**: the
  real potential, and the spectrum that verified it.
