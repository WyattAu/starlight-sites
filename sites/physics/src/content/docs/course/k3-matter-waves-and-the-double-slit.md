---
title: "K3: Matter Waves and the Double Slit"
description: "de Broglie's 1923 thesis extending light's duality to everything, Davisson and Germer's broken-tube accident that scattered electrons off nickel crystals, the Thomson family's particle-and-wave Nobel pair, and the single electrons that build fringes one dot at a time."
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
    {"name": "K3: Matter Waves", "url": "https://physics.wyattau.com/course/k3-matter-waves-and-the-double-slit/"}
  ]
}
</script>

**Recall prompts.** Before reading: does an electron have a
wavelength? Why can an electron microscope resolve viruses? Does a
baseball have a wavelength? Failure to answer is the signal to read
closely.

**The Defect.** Wave-particle duality is presented as light's oddity,
with matter left solid. The physics is symmetrical: if light quanta
carry momentum $p = h/\lambda$ (K2's packets), then by the same
symmetry matter should carry waves of $\lambda = h/p$, and electrons
should diffract through crystals the way X-rays do. The second
defect is the single-particle result: interference is not a crowd
effect; electrons land one at a time as dots, and the fringes build
in the statistics, which is the experiment (I2's ponder realized)
that forces probability amplitudes into physics (K4).

**The One-Line Reveal.** Every particle of momentum $p$ has a wave
of wavelength $\lambda = h/p$: electrons diffract off crystals at
$1.2\,\text{Å}$ wavelengths, single electrons build fringes one dot
per arrival, and a baseball's wavelength is smaller than any
measurable thing by twenty-four orders of magnitude, which is
classical mechanics' hiding place.

**History.** Louis de Broglie, aristocrat turned doctoral student,
proposed in 1923 that light's particle behaviour and matter's wave
behaviour should be symmetries of each other: $\lambda = h/p$, an
equation with no derivation, presented in a thesis his committee
passed to Einstein, whose endorsement ("he has lifted a corner of
the great veil") made the physics world look. Clinton Davisson and
Lester Germer at Bell Labs were scattering electrons off nickel in
1925 when a liquid-air bottle exploded and broke their vacuum tube,
oxidizing the target; re-annealing the nickel accidentally grew it
into large crystals, and the scattered beams immediately showed
diffraction peaks at angles de Broglie's wavelength predicted
(published 1927, Nobel 1937). G. P. Thomson, son of J. J. Thomson
who had *discovered* the electron as a particle, showed electrons
diffracting through thin films the same year: father and son won
Nobels for opposite halves of one object. Jönsson's 1961 double
slit and Tonomura's 1989 single-electron buildup (one dot per
electron, fringes over hours) closed the loop, and neutron, atom,
and molecule interferometry have pushed the same fringes to
25,000-amu molecules.

## 1. The de Broglie Wavelength

$$
\lambda = \frac{h}{p} = \frac{h}{mv} \quad \text{(nonrelativistic)}
$$

An electron accelerated through $100\,\text{V}$ carries
$K = 100\,\text{eV}$, momentum $p = \sqrt{2mK}$, and

$$
\lambda = \frac{6.626\times10^{-34}}{\sqrt{2(9.11\times10^{-31})
(1.60\times10^{-17})}} \approx 1.2\times10^{-10}\,\text{m}
$$

about an ångström, the spacing between atoms in a crystal: electrons
at hundred-volt energies diffract off lattices exactly as X-rays do,
which is Davisson-Germer's result and electron microscopy's
founding trick. A $40\,\text{m/s}$ baseball: $\lambda \approx
1.1\times10^{-34}\,\text{m}$, twenty-four orders below any aperture
in the universe, so no interference is ever observable and classical
mechanics owns the macroscopic world by scale, not by decree.

## 2. The Double Slit, One Electron at a Time

Send electrons through a double slit one at a time: each lands as a
single dot, apparently random; over thousands of arrivals the
fringes accumulate, bright where I2's amplitudes reinforce, dark
where they cancel. No electron "knows" about the others; each one's
amplitude goes through *both slits*, and the arrival probabilities
are the fringe pattern. Detect which slit the electron passes and
the fringes vanish (the path knowledge collapses the interference),
a result measured, not assumed, and the clearest statement of what
quantum mechanics is: a theory of amplitudes whose squares are
probabilities, with no classical trajectory underneath.

**Ponder (attempt the accident).** Attempt to see what the broken
vacuum tube did to Davisson and Germer's experiment: what does
annealing nickel at high temperature do to its crystal structure,
and why did the diffraction peaks appear only after the target
recrystallized?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Polycrystalline nickel is a mosaic of tiny crystals at random
orientations: electron beams scatter in all directions and the
pattern is a blur. Annealing at $900\,\text{K}$ merged the grains
into large single crystals with one lattice orientation, and the
beam suddenly saw an ordered plane of atoms with $0.91\,\text{Å}$
spacing: the Bragg condition ($n\lambda = 2d\sin\theta$, Stage N's
X-ray twin) selected discrete angles, and the peaks appeared. The
breakage turned a surface-scattering study into the first proof of
matter waves, which is the kind of accident A1's models chapter
warns you cannot plan and I3's Poisson spot guarantees happens to
careful people.

</div>
</details>

**Ponder (attempt the baseball).** Attempt to compute the baseball's
de Broglie wavelength and its implication: is the classical world
*fundamentally* classical, or is quantum mechanics everywhere and
merely unobservable at large scales?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\lambda = 6.6\times10^{-34}/(0.145 \times 40) \approx 1.1\times
10^{-34}\,\text{m}$: twenty-four orders below the proton, and no
aperture, detector, or interference path can be built that small.
Quantum mechanics is everywhere and *observably* quantum only when
$\lambda$ is commensurate with the apparatus: electrons at ångströms
diffract, molecules at picometres interfere (C60 has done it),
baseballs never. The classical world is the large-$p$ limit of the
quantum world, the same statement J2's $\gamma \to 1$ made about
relativity: both theories contain their predecessors as limiting
cases, which is why three centuries of physics worked before
anyone noticed the finer structure.

</div>
</details>

:::note[Quick check]

1. (E) Compute the de Broglie wavelength of an electron at $50\,\text{eV}$,
   and compare with atomic spacings.
2. (E) Compute the wavelength of a proton at the same kinetic energy,
   and state why the electron is the preferred probe.
3. (M) State the Bragg condition used in Davisson-Germer, and compute
   the angle for $\lambda = 1.2\,\text{Å}$ off $d = 0.91\,\text{Å}$
   planes (first order).
4. (M) Compute the baseball's wavelength at $40\,\text{m/s}$, and the
   aperture size needed to diffract it measurably.
5. (M) Trap: "matter waves are waves of matter density, the electron
   physically smears through both slits." Decide what actually
   waves, and what the single-electron buildup shows.
6. (M) An electron microscope uses $100\,\text{keV}$ electrons. Compute
   $\lambda$, and the resolution gain over visible light
   ($550\,\text{nm}$).
7. (H) Decide why the which-slit detection kills the fringes, and what
   information's role is in the pattern.
8. (H) Synthesise with K2 and E5: state the symmetry de Broglie asserted
   (light's momentum versus matter's wavelength), and which E5
   machinery the electron's interference runs on.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\lambda = 6.626\times10^{-34}/\sqrt{2 \times 9.11\times
10^{-31} \times 8\times10^{-18}} \approx 1.7\,\text{Å}$, right at
atomic spacings: hundred-volt electrons are atom-scale rulers,
which is why low-energy electron diffraction probes surfaces. The tempting shortcut is asking which slit the particle took and keeping the fringes; the error is that which-path information destroys the superposition, and the fringe disappearance is the measurement's cost.
**2.** $p = \sqrt{2mK}$ scales as $\sqrt{m}$, so the proton's
$\lambda$ is $\sqrt{1836}$ times shorter, about $0.04\,\text{Å}$:
electrons give longer wavelengths per volt, better diffraction per
accelerator dollar, and manageable detection.
**3.** $n\lambda = 2d\sin\theta$: $\sin\theta = 1.2/(2 \times
0.91) = 0.66$, $\theta \approx 41^\circ$: the measured peaks of
1927, matching de Broglie's prediction within his thesis's own
uncertainty.
**4.** $1.1\times10^{-34}\,\text{m}$; a diffracting aperture would
need $d \sim \lambda$, twenty-four orders below a proton's size,
physically absurd: the classical world's hiding place is a scale
statement, not a law change.
**5.** What waves is the *probability amplitude*, a complex number
whose square gives landing odds; the electron never smears, each
arrival is one dot, and thousands of dots draw the amplitude's
interference pattern: the smearing is statistical, which is why
detection cannot be a matter-density snapshot.
**6.** $\lambda = h/\sqrt{2mK} = 6.626\times10^{-34}/\sqrt{2 \times
9.11\times10^{-31} \times 1.6\times10^{-14}} \approx 3.9\,\text{pm}$,
against visible light's $550\,\text{nm}$: a hundred-thousand-fold
shorter wavelength, which is why electron microscopes resolve
viruses and atoms while light stops at cells.
**7.** Path knowledge entangles the electron with the detector:
once *which slit* exists in principle, the amplitudes no longer
recombine, and the interference dies. Information, not physical
touch, decides the pattern, which is K5's subject from the other
side.
**8.** Symmetry: light quanta carry momentum $p = h/\lambda$ (K2),
so matter should carry waves $\lambda = h/p$, one relation read in
two directions. The interference runs on E5's wave mathematics
exactly, amplitudes adding with phases; only the interpretive
content (probability) is new.

</div>
</details>

:::

## Worked Example: The Electron Microscope's Edge

**Problem.** A transmission electron microscope accelerates
electrons through $100\,\text{kV}$ (relativistic corrections minor
at this energy). Compute the wavelength, the theoretical resolution
(I3's $\lambda/2$ rule for the best numerical aperture), and the
practical resolution, and decide why biologists use it frozen.

**Solution.** Relativistic momentum with $\gamma = 1 + K/mc^2 =
1 + 100\,\text{keV}/511\,\text{keV} \approx 1.196$:

$$
p = \frac{1}{c}\sqrt{E^2 - (mc^2)^2}, \quad \lambda =
\frac{h}{p} \approx 3.7\,\text{pm}
$$

The diffraction-limited resolution (best case, near-unity
aperture): about $2\,\text{pm}$, and practical instruments reach
$50$-$100\,\text{pm}$: atomic columns visible, viruses in detail,
DNA's double helix resolvable in frozen samples. Biologists freeze
specimens because the vacuum and the beam cook and ablate living
chemistry: cryo-EM (Nobel 2017) images molecules held in glassy
ice, de Broglie wavelengths probing where visible light's
$550\,\text{nm}$ is a thousand times too coarse. The microscope's
whole advantage is K3's one equation: shorter wavelength, finer
sight. $\blacksquare$

## Common Pitfalls

- **Reading matter waves as matter sloshing.** The wave is the
  probability amplitude; the electron lands whole, and the fringes
  live in the statistics of many arrivals.
- **Forgetting the momentum, not speed, sets $\lambda$.** Heavy
  particles at the same energy have shorter wavelengths; compare
  apples to apples via momentum.
- **Expecting everyday objects to interfere.** The wavelength is
  twenty-four orders below any possible aperture: classical
  mechanics is the large-momentum limit, not a competing theory.
- **Assuming detection is passive.** Which-path information changes
  the outcome; the pattern's death by observation is measured
  physics, not philosophy.

## Cross-References

- **[K2: The Photoelectric Effect](/course/k2-photoelectric-effect/)**:
  the other half of the symmetry de Broglie asserted.
- **[I2: Interference](/course/i2-interference-youngs-experiment/)**:
  the fringes the electrons build one dot at a time.
- **[I3: Diffraction](/course/i3-diffraction-and-resolution/)**: the
  resolution law that gives electron microscopes their edge.
- **[K4: The Schrödinger Equation](/course/k4-the-schrodinger-equation/)**:
  the wave equation these amplitudes obey.
