---
title: "L1: The Hydrogen Atom: Spectra and Quantisation"
description: "Balmer's 1885 numerology from four visible lines, Rydberg's constant, Bohr's 1913 trilogy with its quantized orbits, the spectrum that reads stars and quasars, and the Lamb shift that demanded quantum electrodynamics."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-l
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
    {"name": "Stage L", "url": "https://physics.wyattau.com/course/"},
    {"name": "L1: The Hydrogen Atom", "url": "https://physics.wyattau.com/course/l1-the-hydrogen-atom/"}
  ]
}
</script>

**Recall prompts.** Before reading: why do atoms emit specific colours
rather than a smear? What does a spectral line tell you about the
source? What did Bohr's model get right and wrong? Failure to answer
is the signal to read closely.

**The Defect.** Atomic structure is taught through Bohr's orbits and
left there, so the student inherits a model its own inventor treated
as scaffolding. The physics: the Balmer formula predates Bohr by
twenty-eight years, Rydberg generalized it, Bohr's quantized orbits
*reproduced* the formula and gave the energy levels, and the full
Schrödinger treatment replaced the orbits with standing waves while
keeping every number. The second defect is spectra's status: lines
are the universe's fingerprints, reading stellar composition,
quasar redshifts, and laboratory impurities, and the engineering of
reading them (spectroscopy) founded modern astronomy and chemistry's
element-hunting at once.

**The One-Line Reveal.** Hydrogen's electron lives in discrete
energy states $E_n = -13.6/n^2\,\text{eV}$, and a photon of exactly
the difference between two states is emitted or absorbed:
$1/\lambda = R(1/n_1^2 - 1/n_2^2)$, the one-line formula that
Balmer guessed, Rydberg generalized, Bohr derived, and Schrödinger
proved.

**History.** Johann Balmer, a Swiss schoolteacher in his sixties,
was handed four visible wavelengths of hydrogen and, in 1885, found
they fit $\lambda \propto n^2/(n^2 - 4)$ for $n = 3, 4, 5, 6$: a
numerological triumph with no theory. Johannes Rydberg recast it in
1888 as $1/\lambda = R(1/n_1^2 - 1/n_2^2)$ with a constant serving
*all* the series; Niels Bohr's 1913 trilogy combined Rutherford's
nucleus with quantum jumps, angular momentum quantized as $L =
n\hbar$, energy levels $-13.6/n^2\,\text{eV}$, and the emitted
photon's energy as the difference, reproducing Rydberg's constant
from first principles. The model's failures piled up (helium's
spectrum resisted, intensities were beyond it, the orbits had no
justification), and Heisenberg and Schrödinger rebuilt the atom in
1925-26 with K4's equation. The last word came in 1947: Willis Lamb
measured a tiny splitting of hydrogen's $2s$ and $2p$ levels that
Dirac's relativistic theory forbade, forcing quantum
electrodynamics (Feynman, Schwinger, Tomonaga, Nobel 1965) and
opening the standard model's ledger.

## 1. The Spectrum and Its Formula

Hydrogen's lines form series named for their discoverers: the
**Lyman** series (to $n = 1$, ultraviolet, Lyman-alpha at
$121.6\,\text{nm}$), **Balmer** (to $n = 2$, visible, H-alpha at
$656.3\,\text{nm}$), **Paschen** (to $n = 3$, infrared), each a
family of transitions sharing a lower level:

$$
\frac{1}{\lambda} = R_\text{H}\left(\frac{1}{n_1^2} -
\frac{1}{n_2^2}\right), \qquad R_\text{H} = 1.097\times10^7\,
\text{m}^{-1}
$$

Every spectral line *is* an energy difference: read the wavelength,
know the jump. Spectroscopy weaponizes this. Kirchhoff and Bunsen
(1859) showed each element carries its own line set, discovered
cesium and rubidium by the lines no known element had, and founded
chemical analysis by light; astronomers read stellar composition,
stellar motion (H3's Doppler), and, through quasar Lyman-alpha
redshifts, the universe's expansion history, all from lines.

## 2. The Bohr Model, Then the Wave Treatment

Bohr's model: the electron orbits with quantized angular momentum
$L = n\hbar$, giving energy

$$
E_n = -\frac{13.6\,\text{eV}}{n^2}
$$

matched by centripetal Coulomb balance (B5 and G2's arithmetic),
radiation only on jumps. It reproduced Rydberg's constant from
fundamental constants, an astonishing hit, and its **correspondence
principle** (quantum results approach classical ones as $n$ grows)
became the era's compass. The full Schrödinger treatment keeps
$E_n$, replaces orbits with standing-wave clouds, adds angular
quantum numbers ($n$, $l$, $m$) whose degeneracy explains the
levels' fine structure, and, with QED, the Lamb shift: the atom is
a Coulomb well's eigenfunctions (C3's landscape, K4's mathematics),
and the orbits are the model that found the levels before the
language existed.

**Ponder (attempt the numerology).** Attempt Balmer's task with the
four visible wavelengths (656, 486, 434, 410 nm): try additive
patterns, then squares, until $n^2/(n^2 - 4)$ fits, and decide what
the successful guess licenses and what it cannot.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Squares appear because the wavelengths involve differences of
reciprocal squares: Balmer's form gives $1/\lambda \propto (1/4 -
1/n^2)$, and the fit to four lines within a part in a thousand is
too good for accident. What the guess licenses: a prediction (more
lines, in the ultraviolet, at computable wavelengths), which
Lyman's 1906 series confirmed exactly. What it cannot: the constant's
value, the mechanism, the intensities. Balmer's formula is physics'
cleanest case of pattern-before-theory, and Rydberg's
generalization plus Bohr's derivation show the three-step ladder
from numerology to law: fit, generalize, derive.

</div>
</details>

**Ponder (attempt the failure list).** Attempt to catalogue Bohr's
model's successes and failures honestly, and decide which failure
drove the 1925 reconstruction versus which were cosmetic.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Successes: hydrogen's levels exactly, Rydberg's constant from
fundamental constants, the correspondence limit, the photon-as-
difference structure. Failures: helium (two electrons) resisted all
ad-hoc repairs, line intensities were inaccessible, fine structure
needed arbitrary elliptical-orbit rules, and the orbits themselves
had no justification beyond working. The decisive failure was
conceptual: a theory that *postulates* quantization explains
nothing else's quantization, while K4's wave equation *derives*
discreteness from boundary conditions. Helium and intensities
drove the reconstruction; the orbit picture was the cosmetic
casualty.

</div>
</details>

:::note[Quick check]

1. (E) Compute the Balmer series' first four wavelengths from Rydberg's
   formula, and compare with Balmer's 1885 measurements.
2. (E) Compute the energy of the $n = 3$ and $n = 2$ levels, and the
   H-alpha photon's energy.
3. (M) State which series is visible, which is ultraviolet, and which
   the quasar redshifts read.
4. (M) Derive $E_n = -13.6/n^2\,\text{eV}$'s radius counterpart,
   $r_n = n^2 \times 0.529\,\text{Å}$, and state how the orbits'
   spacing behaves as $n$ grows.
5. (M) Trap: "Bohr's orbits show the electron circling like a planet."
   Decide what the modern picture is and why the circling must go.
6. (M) An absorption line at $121.6\,\text{nm}$ appears at
   $486.4\,\text{nm}$ in a quasar's spectrum. Compute the redshift,
   and what it measures.
7. (H) Decide why Kirchhoff and Bunsen could discover new elements by
   spectrum, and which two they found.
8. (H) Synthesise with K4 and C3: state what the atom's eigenfunctions
   are in C3's landscape language, and what the Lamb shift's demand
   for QED added to K4's equation.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $1/\lambda = R(1/4 - 1/n^2)$: $n = 3$: $656.3\,\text{nm}$;
$n = 4$: $486.1$; $n = 5$: $434.0$; $n = 6$: $410.2\,\text{nm}$,
matching Balmer's four lines to his 1885 precision: the formula was
right twenty-eight years before anyone knew why. The tempting shortcut is keeping planetary orbits for electrons; the error is that classical orbits radiate and spiral, and quantised standing waves are what stabilise the levels.
**2.** $E_2 = -3.4\,\text{eV}$, $E_3 = -1.51\,\text{eV}$; the
difference $1.89\,\text{eV}$ is H-alpha's photon ($\lambda =
1240/1.89 \approx 656\,\text{nm}$, consistent: three routes, one
number).
**3.** Balmer to $n = 2$ is visible; Lyman to $n = 1$ is
ultraviolet; quasar surveys read Lyman-alpha's redshift as their
expansion ruler, because $121.6\,\text{nm}$ is a sharp, universal
marker.
**4.** $r_n = n^2\hbar^2/(mke^2) = n^2 a_0$ with $a_0 = 0.529\,
\text{Å}$: the orbits space quadratically, so high-$n$ levels crowd
together, which is why the series lines converge toward the
ionization edge.
**5.** The modern picture: standing-wave probability clouds, no
trajectory, angular momentum quantized by the wave's fitting
requirements. The circling must go because an orbiting charge
radiates (classical electrodynamics kills it in nanoseconds), and
because no orbit experiment survives scrutiny: the cloud *is* the
data.
**6.** $z = \lambda_\text{obs}/\lambda_0 - 1 = 486.4/121.6 - 1 = 3$:
the light stretched fourfold in transit, a redshift reading that
dates the quasar's light and measures the expansion's cumulative
stretch, astronomy's tape measure.
**7.** Each element's lines are unique and sharp, so an unknown
line set in a flame or mineral means an unknown element: they found
cesium (1860) and rubidium (1861) by the blue and red lines no
table contained, and spectral discovery outpaced chemistry for a
generation.
**8.** The eigenfunctions are standing waves in C3's Coulomb well:
spherically symmetric for $l = 0$, lobed for higher $l$, with the
well's curvature setting the energies. The Lamb shift demanded
QED's vacuum fluctuations (the electron sampling the quantized
field), which is the addition beyond K4's equation: the atom as the
meeting point of quantum mechanics and the quantum field.

</div>
</details>

:::

## Worked Example: Reading the Balmer Lines

**Problem.** A star's spectrum shows hydrogen absorption at
$656.3\,\text{nm}$, $486.1\,\text{nm}$, and $434.0\,\text{nm}$, with
each line shifted $+0.5\,\text{nm}$ compared with the laboratory
values. Compute the star's radial velocity, and state what the
*strength* of the lines adds about the star.

**Solution.** The fractional shift:

$$
\frac{\Delta\lambda}{\lambda} = \frac{0.5}{656.3} \approx
7.6\times10^{-4} \quad\Rightarrow\quad v \approx c\frac{\Delta\lambda}
{\lambda} \approx 230\,\text{km/s}
$$

receding (redshifted) at two hundred thirty kilometres per second,
read from three lines agreeing to a part in a thousand. The lines'
*strength* is independent information: strong Balmer absorption
marks hydrogen-rich atmospheres at the temperatures ($8{,}000$-$
10{,}000\,\text{K}$) where hydrogen's $n = 2$ level is populated
enough to absorb, so the line set plus its depth classifies the
star (an A-type dwarf, in this case) with no sample ever taken.
Velocity from position, composition and temperature from strength:
spectroscopy is two measurements per line, and the star's whole
dossier fits on one photographic plate. $\blacksquare$

## Common Pitfalls

- **Treating Bohr's orbits as physical.** The model is a
  scaffolding: it computed the levels, and the standing-wave cloud
  replaced it, keeping the numbers and retiring the picture.
- **Confusing emission with absorption lines.** Emission needs
  excitation (a hot source); absorption needs a cool gas between
  you and a continuum: the two spectra's shapes tell you the
  geometry.
- **Forgetting the Rydberg constant's material dependence.** The
  reduced mass shifts $R$ slightly between hydrogen and deuterium,
  which is how deuterium was discovered: one part in six thousand
  in a constant, weighed from lines.
- **Reading spectra without contexts.** Line *positions* give
  composition and velocity; line *strengths and widths* give
  temperature, density, and fields: the full dossier needs both,
  and citing one as "the answer" loses half the physics.

## Cross-References

- **[K4: The Schrödinger Equation](/course/k4-the-schrodinger-equation/)**:
  the machinery the atom's clouds run on.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the Coulomb well the waves inhabit.
- **[H3: Faraday's Induction](/course/h3-faradays-induction/)**: the
  Doppler read of spectral positions.
- **[L2: Spin and Pauli](/course/l2-spin-and-the-pauli-principle/)**:
  the quantum numbers beyond $n$, and why helium resists.
