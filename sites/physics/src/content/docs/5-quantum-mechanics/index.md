---

sources:
  - text: Halliday, Resnick, Walker - Fundamentals of Physics

date: 2026-07-23T21:57:32+01:00
title: "Quantum Mechanics"
tags:
  - Physics
  - University
description: 'UNIVERSITY Physics notes: Quantum Mechanics. Comprehensive study material with definitions, examples, and assessment tools.'
---
sources:
- text: Halliday, Resnick, Walker - Fundamentals of Physics

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "5 Quantum Mechanics", "url": "https://physics.wyattau.com/5-quantum-mechanics"}, {"name": "Index", "url": "https://physics.wyattau.com/5-quantum-mechanics/index"}]
}
</script>

<!-- Course Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Course",
  "name": "Quantum Mechanics",
  "description": "'UNIVERSITY Physics notes: Quantum Mechanics. Comprehensive study material with definitions, examples, and assessment tools.'",
  "provider": {
    "@type": "Organization",
    "name": "Wyatt's Notes",
    "url": "https://physics.wyattau.com"
  },
  "url": "https://physics.wyattau.com",
  "educationalLevel": "Secondary",
  "inLanguage": "en",
  "isAccessibleForFree": true,
  "hasCourseInstance": {
    "@type": "CourseInstance",
    "courseMode": "online",
    "courseWorkload": "PT1H"
  }
}
</script>

## Quantum Mechanics

```mermaid
graph TD
    W[Wave Function] --> P[Probability]
    P --> M[Measurement]
    M --> O[Observable]
```

## Contents

1. [Historical Motivation](/5-quantum-mechanics/1_historical-motivation/)
2. [Postulates of Quantum Mechanics](/5-quantum-mechanics/2_postulates-of-quantum-mechanics/)
3. [Wave Functions and the Schrodinger Equation](/5-quantum-mechanics/3_wave-functions-and-the-schrodinger-equation/)
4. [Operators and Observables](/5-quantum-mechanics/4_operators-and-observables/)
5. [One-Dimensional Problems](/5-quantum-mechanics/5_one-dimensional-problems/)
6. [Angular Momentum and the Hydrogen Atom](/5-quantum-mechanics/6_angular-momentum-and-the-hydrogen-atom/)
7. [Spin](/5-quantum-mechanics/7_spin/)
8. [Approximation Methods](/5-quantum-mechanics/8_approximation-methods/)
9. [Problem Set](/5-quantum-mechanics/9_problem-set/)
10. [Identical Particles and Exchange Symmetry](/5-quantum-mechanics/10_identical-particles-and-exchange-symmetry/)
11. [Variational Methods](/5-quantum-mechanics/11_variational-methods/)
12. [Time-Dependent Perturbation Theory](/5-quantum-mechanics/12_time-dependent-perturbation-theory/)
13. [Scattering Theory](/5-quantum-mechanics/13_scattering-theory/)
14. [WKB Approximation](/5-quantum-mechanics/14_wkb-approximation/)
15. [Density Functional Theory: Conceptual Overview](/5-quantum-mechanics/15_density-functional-theory-conceptual-overview/)

## Suggested reading order

The first nine chapters are the spine and are numbered in teaching order;
the remaining chapters deepen the approximation toolkit and extend the
postulates to many-particle systems. Read in this order:

1. [Historical Motivation](/5-quantum-mechanics/1_historical-motivation/) -- why classical physics fails: blackbody radiation, the photoelectric effect, and atomic spectra.
2. [Postulates of Quantum Mechanics](/5-quantum-mechanics/2_postulates-of-quantum-mechanics/) -- the rules of the game, stated once and precisely.
3. [Wave Functions and the Schrodinger Equation](/5-quantum-mechanics/3_wave-functions-and-the-schrodinger-equation/) -- states as wavefunctions, and how they evolve in time.
4. [Operators and Observables](/5-quantum-mechanics/4_operators-and-observables/) -- the algebra of measurement: commutators, eigenvalues, and the uncertainty principle.
5. [One-Dimensional Problems](/5-quantum-mechanics/5_one-dimensional-problems/) -- the solvable canon: wells, oscillators, barriers, and tunnelling.
6. [Angular Momentum and the Hydrogen Atom](/5-quantum-mechanics/6_angular-momentum-and-the-hydrogen-atom/) -- the real three-dimensional problem, solved from the angular momentum algebra alone.
7. [Spin](/5-quantum-mechanics/7_spin/) -- the angular momentum that is not motion, carried by the Pauli matrices.
8. [Approximation Methods](/5-quantum-mechanics/8_approximation-methods/) -- perturbation theory: what to do when the problem is not one of the solvable ones.
9. [Problem Set](/5-quantum-mechanics/9_problem-set/) -- the checkpoint: everything past it assumes the spine is yours.
10. [Variational Methods](/5-quantum-mechanics/11_variational-methods/) -- guaranteed upper bounds from trial states: the workhorse of quantum chemistry.
11. [Time-Dependent Perturbation Theory](/5-quantum-mechanics/12_time-dependent-perturbation-theory/) -- transitions and Fermi's golden rule: how systems jump.
12. [WKB Approximation](/5-quantum-mechanics/14_wkb-approximation/) -- the semiclassical limit: tunnelling rates and quantisation conditions.
13. [Scattering Theory](/5-quantum-mechanics/13_scattering-theory/) -- cross sections and phase shifts: how experiments actually interrogate a system.
14. [Identical Particles and Exchange Symmetry](/5-quantum-mechanics/10_identical-particles-and-exchange-symmetry/) -- bosons and fermions: why the periodic table has its shape.
15. [Density Functional Theory: Conceptual Overview](/5-quantum-mechanics/15_density-functional-theory-conceptual-overview/) -- where the track leads: many-electron systems made computable.
16. [Quantum Mechanics II](/5-quantum-mechanics/18_quantum-mechanics-ii/) -- the continuation past the first course.

The [flashcard deck](/5-quantum-mechanics/16_flashcards-quantum-mechanics/) and [practice set](/5-quantum-mechanics/17_practice-quantum-mechanics/) pair with the problem set for spaced-repetition retention.

## What you will be able to do

- State the postulates precisely and compute measurement-outcome probabilities from a state and an observable.
- Solve the canonical one-dimensional systems and derive the hydrogen spectrum from angular momentum algebra and spin.
- Apply time-independent and time-dependent perturbation theory, and say when each approximation is legal.
- Estimate energies and tunnelling rates with variational and WKB methods where exact solutions do not exist.
- Explain exchange symmetry and its consequences, from the periodic table to degenerate gases.

## Overview

University-level quantum mechanics notes covering postulates, operators, and approximation methods.

## Topics Covered

- **Postulates**: State vectors, observables, measurement, time evolution. The postulates of quantum mechanics provide the mathematical framework: states are vectors in Hilbert space, observables are Hermitian operators, and measurement gives eigenvalues.
- **Wave Functions**: Schrödinger equation, probability interpretation, normalisation. The wavefunction encodes all information about a quantum system; |ψ|² gives probability density.
- **Operators**: Commutation relations, uncertainty principle, eigenvalues. Non-commuting operators (like position and momentum) cannot be simultaneously measured, this is the uncertainty principle.
- **Approximation Methods**: Perturbation theory, variational method, WKB. Exact solutions are rare; approximation methods make quantum mechanics practical for real systems.

## Prerequisites

Track 1 through [Hamiltonian Mechanics](/1-classical-mechanics/4_hamiltonian-mechanics/), plus linear algebra (vector spaces, eigenvalues) -- the operator formalism is built in the track's fourth chapter, but prior linear algebra is what makes it read as physics rather than symbol shuffling.

- Classical mechanics (Lagrangian, Hamiltonian)
- Linear algebra (vector spaces, operators, eigenvalues)
- Differential equations (ordinary and partial)
- Complex numbers and Fourier transforms

## How to Use These Notes

Start with the historical motivation to understand the context, then progress to postulates and operators. Each section includes worked examples and practice problems.

## Navigation

## Additional Resources

Each section includes:

- Detailed explanations of key concepts
- Worked examples with step-by-step solutions
- Practice problems with answers
- Common pitfalls and how to avoid them
- Connections to other areas of physics

## Study Tips

1. **Master the postulates**: Understand the physical meaning of each postulate. The postulates define the mathematical framework, states, observables, measurement, and time evolution.
2. **Practise problems**: Work through many problems to build intuition. Quantum mechanics is counterintuitive; practice is essential for developing physical intuition.
3. **Draw diagrams**: Visualise wave functions and probability distributions. Probability densities show where particles are likely to be found.
4. **Learn symmetries**: Understand conservation laws and selection rules. Symmetries determine which transitions are allowed and which are forbidden.
5. **Connect to applications**: Relate quantum mechanics to atomic, molecular, and particle physics. Quantum mechanics explains the periodic table, chemical bonding, and particle interactions.

## Cross-References

- **Classical Mechanics:** Classical limit of quantum mechanics; the correspondence principle connects quantum to classical.
- **Electromagnetism:** Quantum electrodynamics; the quantum theory of electromagnetic interactions.
- **Particle Physics:** Quantum field theory and particle physics; quantum mechanics is the foundation.
- **Thermal Physics:** Statistical mechanics uses quantum theory to explain thermodynamic properties.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Common Mistakes

- **Confusing the uncertainty principle with measurement disturbance:** The uncertainty principle is a fundamental property of quantum states, not a limitation of measuring instruments. Even with perfect instruments, $\Delta x \Delta p \geq \hbar/2$ holds for any quantum state.
- **Assuming superposition means the particle is in multiple places:** Superposition means the particle's state is a linear combination of basis states. It does not mean the particle physically exists in multiple locations simultaneously, measurement yields one outcome with a definite probability.
- **Treating the wavefunction as physically observable:** The wavefunction $\psi$ itself is not observable; only $|\psi|^2$ (probability density) is. The overall phase of $\psi$ has no physical consequences.
- **Forgetting that measurement is irreversible and collapses the state:** After measurement, the system is in the eigenstate corresponding to the measured eigenvalue. You cannot "undo" a measurement to recover the original superposition.

## Intuition

Quantum mechanics is the theory of what happens when you look very closely at very small things, and the answer is that things behave very differently from what our everyday experience suggests. The core idea is that physical quantities like position, momentum, and energy don't have definite values until they're measured. Instead, a quantum system exists in a superposition, a combination of all possible states simultaneously. The wavefunction describes this superposition, and its square gives the probability of finding a particular measurement outcome. This isn't a statement about our ignorance; it's a fundamental feature of reality. The universe genuinely doesn't "decide" what a particle is doing until we measure it.

The mathematical framework is surprisingly clean once you accept its premises. States are vectors in an abstract Hilbert space. Observables are Hermitian operators on that space. Measurement gives eigenvalues with probabilities determined by the state. Time evolution follows the Schrödinger equation, which is deterministic, the wavefunction evolves smoothly and predictably. The weirdness enters only when you measure, and even that has precise rules. The uncertainty principle isn't about measurement limitations; it's a mathematical consequence of the fact that position and momentum operators don't commute. You can know both precisely in principle, but not simultaneously, because the wavefunctions that are sharply peaked in position are necessarily spread out in momentum.

The power of quantum mechanics is that it unifies an enormous range of phenomena under one framework. The periodic table, chemical bonding, semiconductor behaviour, laser operation, nuclear structure, particle interactions, all are consequences of the same postulates. When you understand why the hydrogen atom has discrete energy levels, you understand the same physics that makes neon signs glow and fibre-optic cables carry data. The approximation methods, perturbation theory, variational methods, WKB, are what make quantum mechanics practical for real systems where exact solutions don't exist. Learning quantum mechanics isn't just learning a subject; it's learning the language in which nature writes at its most fundamental level.
