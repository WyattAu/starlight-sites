---
title: "K5: The Uncertainty Principle: not Ignorance, Structure"
description: "Heisenberg's 1927 gamma-ray microscope, the Fourier origin of the uncertainty that preceded any measurement, tunnelling and the alpha particle that escapes a forbidden barrier, and the arithmetic that sets the atom's size before the forces are asked."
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
    {"name": "K5: The Uncertainty Principle", "url": "https://physics.wyattau.com/course/k5-the-uncertainty-principle/"}
  ]
}
</script>

**Recall prompts.** Before reading: is the uncertainty principle about
measurement disturbance? Can a particle tunnel through a wall? Why
are atoms the size they are? Failure to answer is the signal to read
closely.

**The Defect.** The uncertainty principle is taught as measurement
disturbance: "looking disturbs the thing," which reduces a structural
law to instrumentation. The physics: the uncertainty is *Fourier
reciprocity* (E5's confinement-versus-spread, with Planck's constant
as the exchange rate), a property of wave amplitudes that exists
before any instrument arrives. The second drop is tunnelling: the
same amplitude mathematics lets particles leak through barriers no
classical energy could clear, the mechanism of alpha decay, the
scanning tunnelling microscope, and the Sun's fusion rate.

**The One-Line Reveal.** Position and momentum are Fourier partners,
so squeezing one spreads the other: $\Delta x\,\Delta p \ge
\hbar/2$ is not ignorance but structure, and its consequences,
zero-point jitter and barrier tunnelling, built the atom, the
star, and the microscope that sees single atoms.

**History.** Werner Heisenberg published the uncertainty relation in
March 1927, at twenty-five, framed through his gamma-ray microscope
thought experiment: measuring position with short-wavelength light
kicks momentum you cannot track. Bohr's complementarity reframed it,
and the Robertson formulation $\Delta x\,\Delta p \ge \hbar/2$
(1929) made it exact. The Einstein-Bohr debates (1927 Solvay
congress, the 1930 photon box) tested whether the uncertainty hid
deeper determinism; Einstein, Podolsky, and Rosen's 1935 paper
argued quantum mechanics must be incomplete, and John Bell's 1964
theorem turned that argument into a measurable inequality: the
experiments (Clauser 1972, Aspect 1982, and onward) found that
nature *violates* Bell's inequality exactly as quantum mechanics
predicts, earning the 2022 Nobel. Tunnelling entered quietly:
Gamow, Gurney, and Condon explained alpha decay in 1928, and the
scanning tunnelling microscope (Binnig and Rohrer, Nobel 1986)
turned the leak into a picture of single atoms.

## 1. Reciprocity, Not Measurement

A wave squeezed into a region $\Delta x$ must be built from waves
whose momenta spread over at least

$$
\Delta x\,\Delta p \ge \frac{\hbar}{2}
$$

because a superposition localized in position demands many momenta
(E5's Fourier reciprocity, with $\hbar$ as the currency). The
uncertainty is *in the amplitude*, present before and without
measurement: confine an electron to an atom and its momentum spread
is at least $\hbar/\Delta x$, whatever you do or fail to do. The
same bookkeeping pairs energy and time, $\Delta E\,\Delta t \ge
\hbar/2$, which lets short-lived states borrow energy (virtual
particles, the natural linewidth of excited atoms). Two consequences
carry civilization: **zero-point energy** (confinement costs
kinetic energy, K4's ground-state jitter) and **tunnelling** (an
amplitude leaking through a classically forbidden barrier gives a
nonzero probability of arrival on the far side).

## 2. Tunnelling: the Leak in the Wall

A particle facing a barrier higher than its energy has an amplitude
inside the barrier that decays exponentially instead of dying:
$\psi \propto e^{-\kappa x}$ with $\kappa = \sqrt{2m(U - E)}/\hbar$.
Beyond the barrier, some amplitude remains, so transmission has
probability

$$
T \approx e^{-2\kappa d}
$$

sensitive to barrier height, width, and the particle's mass. Alpha
decay is exactly this: an alpha particle rattles inside a nucleus
against a Coulomb barrier it classically cannot cross, and leaks
with a half-life set by the exponential, from microseconds to
billions of years for nearly identical barriers: the Geiger-Nuttall
law's steepness is the exponent's steepness. The Sun's fusion runs
on it too: protons at the core's $15$ million kelvin lack the
classical energy to touch, and tunnelling through the Coulomb
barrier is what lets stars burn at all (Eddington's 1920 retort to
the cold-core objection: "not till we learn to take a less
parochial view of the importance of high temperatures").

**Ponder (attempt the microscope).** Attempt Heisenberg's gamma-ray
microscope: to see an electron's position sharply you need short
wavelength, which delivers momentum you cannot track. Attempt the
argument's limits, then attempt the modern framing: does the
uncertainty survive if no one looks?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The microscope shows measurement *disturbance*: better position
resolution costs momentum knowledge, because the photon's kick is
untrackable. But the modern formulation is stronger: the electron's
amplitude *already* carries a position-momentum spread, photon or
no photon; confine it in a crystal and its momentum distribution
broadens by Fourier's law with no observer present. The microscope
is the historical doorway, the Fourier reciprocity is the room:
the uncertainty is structure, and measurement merely confronts it.

</div>
</details>

**Ponder (attempt the leak).** Attempt to compute the alpha
particle's tunnelling probability through a $30\,\text{MeV}$,
$30\,\text{fm}$ barrier at $5\,\text{MeV}$, and decide why
half-lives span from microseconds to billions of years across
nuclei whose barriers differ by a few per cent.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\kappa = \sqrt{2m(U-E)}/\hbar = \sqrt{2 \times 6.6\times10^{-27}
\times 25\times1.6\times10^{-13}\,\text{J}}/1.055\times10^{-34}
\approx \sqrt{5.3\times10^{-39}}/1.055\times10^{-34} \approx
2.2\times10^{15}\,\text{m}^{-1}$. Over $d = 30\,\text{fm}$:
$T \approx e^{-2\kappa d} = e^{-2(2.2\times10^{15})(3\times
10^{-14})} = e^{-132} \approx 10^{-57}$ per attempt: absurdly
small, but the alpha makes $10^{21}$ attempts per second at the
wall, so the escape takes $10^{36}$ attempts, about $10^{15}$
seconds: tens of millions of years, the observed order. The
exponential's steepness is the answer to the half-life spread: a
few per cent change in height or width multiplies $e^{-2\kappa d}$
by many orders of magnitude, so decay constants vary from
microseconds to $10^{10}$ years across neighbours.

</div>
</details>

:::note[Quick check]

1. (E) Compute the momentum uncertainty of an electron confined to
   $0.5\,\text{Å}$, and its speed uncertainty.
2. (E) Compute the kinetic energy that uncertainty implies
   ($\hbar^2/2m\Delta x^2$), and compare with hydrogen's
   $13.6\,\text{eV}$.
3. (M) State what pairs with what in the two uncertainty relations, and
   which constant prices the exchange.
4. (M) Derive why the uncertainty is Fourier reciprocity, connecting to
   E5's aperture-spread trade.
5. (M) Trap: "the uncertainty principle means we can't measure precisely
   because instruments are imperfect." Decide the error.
6. (M) Compute the STM current change when the tip-sample gap shrinks
   by $1\,\text{Å}$ ($\kappa \approx 10\,\text{nm}^{-1}$).
7. (H) Decide why the Sun burns at $15$ million kelvin instead of the
   billions the classical barrier demands, and which law supplies
   the discount.
8. (H) Synthesise with J4 and K3: state what the uncertainty shares with
   E5's Fourier pair, what Bell's experiments said about hidden
   variables, and why entanglement carries no signal (J4's cone).


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Delta p \approx \hbar/\Delta x = 1.055\times10^{-34}
/5\times10^{-11} \approx 2.1\times10^{-24}\,\text{kg}\,\text{m/s}$;
$\Delta v = \Delta p/m \approx 2.3\times10^6\,\text{m/s}$: confined
to atomic size, an electron *must* carry million-metre-per-second
uncertainty. The tempting shortcut is blaming measurement disturbance for the uncertainty; the error is that the bound holds for the state itself, and squeezed wavepackets trade the spreads without any instrument touching them.
**2.** $\hbar^2/(2m\Delta x^2) = (1.055\times10^{-34})^2/(2
\times9.11\times10^{-31} \times 2.5\times10^{-21}) \approx
2.4\times10^{-18}\,\text{J} \approx 15\,\text{eV}$, hydrogen's
$13.6\,\text{eV}$ to within one electron-volt: the uncertainty
principle *sets* the atom's size, with Coulomb attraction supplying
the well.
**3.** Position with momentum, energy with lifetime (and
orientation components of angular momentum with each other); the
price is $\hbar/2$, the quantum's own constant.
**4.** A position-localized wave packet is a superposition of many
momentum waves; squeezing the packet by factor $n$ widens the
momentum distribution by $1/n$, and the product bottoms at
$\hbar/2$: E5's aperture-spread trade, quantized.
**5.** The uncertainty is in the *state itself*: the amplitude's
position and momentum distributions are jointly bounded before and
without any measurement, and perfect instruments only reveal what
nature does not have.
**6.** STM current varies as $e^{-2\kappa d}$: shrinking the gap
$1\,\text{Å}$ multiplies current by $e^{2 \times 10^9 \times
10^{-10}} = e^{2} \approx 7.4$: a factor of seven per ångström,
which is why the microscope maps atomic topography and why its
feedback loop earns the atomic picture.
**7.** Classically, protons need billions of kelvin to climb the
Coulomb barrier; quantum tunnelling through it happens at core
temperatures of $15$ million kelvin, the discount supplied by the
amplitude's exponential tail: stars shine because the barrier leaks.
**8.** The uncertainty is Fourier reciprocity with $\hbar$ as
currency, the same confinement-spread law E5 proved; Bell's
experiments showed no local hidden variables can reproduce quantum
correlations, ruling out the classical escape; and entanglement's
correlations propagate no signal (J4's cone), which is why
violating Bell is compatible with causality.

</div>
</details>

:::

## Worked Example: Why Atoms Are 0.5 Angstroms Wide

**Problem.** Use the uncertainty principle to estimate the size of a
hydrogen atom: balance the confinement kinetic energy against
Coulomb attraction $E_C = -ke^2/r$, and compute the radius that
minimizes the total.

**Solution.** Confinement to radius $r$ costs roughly

$$
K \approx \frac{\hbar^2}{2mr^2}
$$

and Coulomb attraction supplies

$$
U = -\frac{ke^2}{r}
$$

Total energy $E(r) = \hbar^2/2mr^2 - ke^2/r$. Minimize:

$$
\frac{dE}{dr} = -\frac{\hbar^2}{mr^3} + \frac{ke^2}{r^2} = 0
\quad\Rightarrow\quad r = \frac{\hbar^2}{mke^2} \approx
5.3\times10^{-11}\,\text{m}
$$

the Bohr radius, $0.53\,\text{Å}$, derived from the uncertainty
principle plus Coulomb's law with no Bohr postulates at all. Atoms
are the size where the electron's confinement bill balances the
proton's attraction: smaller, and the uncertainty principle charges
more kinetic energy than attraction recovers; larger, and
attraction wins and the atom shrinks. The uncertainty principle is
not a limit on knowledge here; it is the load-bearing wall of every
molecule in the room, and L1's Schrödinger treatment will confirm
the number to five significant figures. $\blacksquare$

## Common Pitfalls

- **Framing uncertainty as measurement error.** The spread lives in
  the amplitude; instruments confront it, they do not create it.
- **Ignoring which pairs are conjugate.** Position with momentum,
  energy with time: unrelated observables (like position and
  angular momentum's different components) have no such bound.
- **Forgetting tunnelling's exponential selectivity.** Small changes
  in barrier height or width produce enormous changes in rate,
  which is why alpha decay's half-life table looks chaotic and is
  arithmetic.
- **Reading the uncertainty principle as philosophy.** It is
  quantitative ($\hbar/2$), experimental (Bell violations), and
  load-bearing (the atom's size, the Sun's fire, the STM's
  picture): a working tool, not a mood.

## Cross-References

- **[K4: The Schrödinger Equation](/course/k4-the-schrodinger-equation/)**:
  the amplitudes whose reciprocity this is.
- **[E5: The Wave Equation](/course/e5-the-wave-equation/)**: the
  Fourier pair the quantum version quantizes.
- **[J4: Spacetime and Causality](/course/j4-spacetime-diagrams-and-causality/)**:
  the cone Bell's correlations respect.
- **[L3: Nuclei](/course/l3-nuclei-binding-decay-and-half-lives/)**:
  the decay law tunnelling explains.
