---

sources:
  - text: Halliday, Resnick, Walker - Fundamentals of Physics

date: 2026-07-23T21:57:32+01:00
title: "Classical Mechanics"
tags:
  - Physics
  - University
description: "University-level classical mechanics: Newtonian mechanics, Lagrangian and Hamiltonian formulations, Noether's theorem, rigid body dynamics, and"
---
sources:
- text: Halliday, Resnick, Walker - Fundamentals of Physics

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "1 Classical Mechanics", "url": "https://physics.wyattau.com/1-classical-mechanics"}, {"name": "Index", "url": "https://physics.wyattau.com/1-classical-mechanics/index"}]
}
</script>

<!-- Course Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Course",
  "name": "Classical Mechanics",
  "description": "University-level classical mechanics: Newtonian mechanics, Lagrangian and Hamiltonian formulations, Noether's theorem, rigid body dynamics, and nonlinear dynamics.",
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

## Classical Mechanics

```mermaid
graph TD
    A[Newton's Laws] --> B[Force Analysis]
    B --> C[Motion Equations]
    C --> D[Energy Methods]
```

## Contents

1. [Newtonian Mechanics Review](/1-classical-mechanics/newtonian-mechanics-review/)
2. [Generalised Coordinates and Constraints](/1-classical-mechanics/generalised-coordinates-and-constraints/)
3. [Lagrangian Mechanics](/1-classical-mechanics/lagrangian-mechanics/)
4. [Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/)
5. [Noether's Theorem and Conservation Laws](/1-classical-mechanics/noether-s-theorem-and-conservation-laws/)
6. [Central Force Problems](/1-classical-mechanics/central-force-problems/)
7. [Small Oscillations and Normal Modes](/1-classical-mechanics/small-oscillations-and-normal-modes/)
8. [Rigid Body Dynamics](/1-classical-mechanics/rigid-body-dynamics/)
9. [Problem Set](/1-classical-mechanics/problem-set/)
10. [Rigid Body Dynamics: Advanced Topics](/1-classical-mechanics/rigid-body-dynamics-advanced-topics/)
11. [Hamiltonian Mechanics: Advanced Topics](/1-classical-mechanics/hamiltonian-mechanics-advanced-topics/)
12. [Nonlinear Dynamics and Chaos](/1-classical-mechanics/nonlinear-dynamics-and-chaos/)
13. [Classical Field Theory](/1-classical-mechanics/classical-field-theory/)

## Suggested reading order

The contents above are a catalogue, not a teaching order: the enrichment
chapters on variational calculus and drag sit at the end of the numbering
but belong at specific points in the sequence. Read in this order:

1. [Newtonian Mechanics Review](/1-classical-mechanics/newtonian-mechanics-review/) -- retunes forces, energy, and [momentum](/glossary/) into the vector language every later chapter assumes.
2. [Calculus of Variations](/1-classical-mechanics/calculus-of-variations/) -- the mathematics behind the least-action principle: what it means to differentiate a functional.
3. [Generalised Coordinates and Constraints](/1-classical-mechanics/generalised-coordinates-and-constraints/) -- how to choose coordinates so constraints vanish from the problem instead of complicating it.
4. [Lagrangian Mechanics](/1-classical-mechanics/lagrangian-mechanics/) -- the central method of the track: write the Lagrangian, apply Euler-Lagrange, read off the motion.
5. [Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/) -- the same mechanics in phase space; the formulation quantum mechanics and statistical mechanics inherit directly.
6. [Noether's Theorem and Conservation Laws](/1-classical-mechanics/noether-s-theorem-and-conservation-laws/) -- the organising insight of the whole site: every continuous symmetry yields a conserved quantity.
7. [Central Force Problems](/1-classical-mechanics/central-force-problems/) -- Kepler orbits and scattering: the conservation laws put to [work](/glossary/) on real problems.
8. [Small Oscillations and Normal Modes](/1-classical-mechanics/small-oscillations-and-normal-modes/) -- linearisation about [equilibrium](/glossary/), and the normal-mode idea that returns in tracks 5 and 6.
9. [Rigid Body Dynamics](/1-classical-mechanics/rigid-body-dynamics/) -- rotations done properly: the [inertia](/glossary/) tensor and Euler's equations.
10. [Problem Set](/1-classical-mechanics/problem-set/) -- the checkpoint: the chapters below assume the core is yours, so attempt these first.
11. [Rigid Body Dynamics: Advanced Topics](/1-classical-mechanics/rigid-body-dynamics-advanced-topics/) -- tops, Euler angles, and the subtleties of rotation at depth.
12. [Hamiltonian Mechanics: Advanced Topics](/1-classical-mechanics/hamiltonian-mechanics-advanced-topics/) -- canonical transformations and Hamilton-Jacobi theory: the classical end of the bridge to quantum mechanics.
13. [Symplectic Structure and KAM Theory](/1-classical-mechanics/symplectic-structure-and-kam-theory/) -- the geometry underneath Hamiltonian mechanics, and why nearly-integrable systems stay stable.
14. [Nonlinear Dynamics and Chaos](/1-classical-mechanics/nonlinear-dynamics-and-chaos/) -- where linearisation fails: fixed points, limit cycles, and sensitivity to initial conditions.
15. [Drag and Air Resistance](/1-classical-mechanics/drag-and-air-resistance/) -- the non-conservative reality: quadratic drag, terminal [velocity](/glossary/), and what [friction](/glossary/) does to the energy ledger.
16. [Classical Field Theory](/1-classical-mechanics/classical-field-theory/) -- the Lagrangian method promoted from particles to fields: the on-ramp to electromagnetism and the Standard Model.

The [flashcard deck](/1-classical-mechanics/flashcards-classical-mechanics/) and [practice set](/1-classical-mechanics/practice-classical-mechanics/) pair with the problem set for spaced-repetition retention.

## What you will be able to do

- Derive the Euler-Lagrange equations and apply them to constrained systems (beads on wires, pendulums on moving supports) without hand-added fictitious forces.
- Move between the Lagrangian and Hamiltonian pictures, and read qualitative behaviour -- stability, conserved quantities -- off phase space.
- Take a symmetry and return its conservation law with Noether's theorem, identifying which symmetry is responsible for which conserved quantity in a given system.
- Reduce the Kepler problem to an effective one-dimensional radial equation, classify its orbits, and compute scattering in central potentials.
- Linearise about equilibrium to extract normal modes and frequencies, and handle rigid-body rotation with the inertia tensor.

## Overview

University-level classical mechanics notes covering Lagrangian, Hamiltonian, and advanced topics.

## Topics Covered

- **Lagrangian Mechanics**: Generalised coordinates, Euler-Lagrange equations, constraints. Lagrangian mechanics reformulates Newton's laws using energy rather than forces, making constrained systems tractable.
- **Hamiltonian Mechanics**: Phase space, canonical transformations, Hamilton-Jacobi theory. Hamiltonian mechanics provides the foundation for quantum mechanics and statistical mechanics.
- **Central Force Problems**: Kepler orbits, scattering, potential theory. Central forces (gravity, electrostatics) lead to conservation of [angular momentum](/glossary/) and closed orbits.
- **Rigid Body Dynamics**: Rotations, inertia tensor, Euler equations. Rotational motion requires tensor mathematics, the inertia tensor relates angular velocity to angular momentum.

## Prerequisites

Multivariable calculus, ordinary differential equations, and introductory Newtonian mechanics -- this track reconstructs mechanics, so arrive fluent in the computational version. If you would rather be taught than look up, the guided course's stages A to D ([start here](/course/)) cover the same ground with dependencies enforced.

- Newtonian mechanics (forces, energy, momentum)
- Multivariable calculus (partial derivatives, integrals)
- Linear algebra (vectors, matrices)
- Basic differential equations

## How to Use These Notes

Start with Lagrangian mechanics to build foundational knowledge, then progress to Hamiltonian mechanics and advanced topics. Each section includes worked examples and practice problems.

## Additional Resources

Each section includes:

- Detailed explanations of key concepts
- Worked examples with step-by-step solutions
- Practice problems with answers
- Common pitfalls and how to avoid them
- Connections to other areas of physics

## Study Tips

1. **Master Lagrangian mechanics**: Understand the principle of least action and generalised coordinates. The Lagrangian formulation is more powerful than Newtonian mechanics for constrained systems.
2. **Practise problems**: Work through many problems to build intuition. Classical mechanics requires careful application of conservation laws and coordinate transformations.
3. **Draw diagrams**: Visualise coordinate systems and phase space. Phase portraits reveal the qualitative behaviour of dynamical systems.
4. **Learn symmetries**: Understand Noether's theorem and conservation laws. Every continuous symmetry corresponds to a conserved quantity, this insight extends to quantum mechanics and field theory.
5. **Connect to advanced physics**: Relate classical mechanics to quantum mechanics and field theory. The Hamiltonian formulation is the starting point for quantum mechanics; Lagrangian field theory underpins the Standard Model.

## Cross-References

- **Thermal Physics:** Statistical mechanics and thermodynamics; kinetic theory connects classical mechanics to temperature.
- **Electromagnetism:** Electromagnetic forces and fields; charged particle motion in electromagnetic fields.
- **Quantum Mechanics:** Classical limit of quantum theory; the correspondence principle connects classical and quantum mechanics.
- **Mathematics:** Multivariable calculus, linear algebra, and differential equations are the mathematical tools of classical mechanics.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Common Mistakes

- **Confusing the Lagrangian with the Hamiltonian:** The Lagrangian is $L = T - V$ (kinetic minus potential); the Hamiltonian is $H = T + V$ (kinetic plus potential, for conservative systems). Using the wrong sign gives incorrect equations of motion.
- **Forgetting that Noether's theorem requires continuous symmetries:** Discrete symmetries (like parity) do not produce conserved quantities via Noether's theorem. Only continuous symmetries (translations, rotations, time shifts) yield conserved momenta and energy.
- **Applying $F = ma$ in non-inertial frames without fictitious forces:** [Newton's second law](/glossary/) holds in inertial frames. In rotating or accelerating frames, you must add Coriolis and centrifugal forces, or use the Lagrangian formulation which handles generalised coordinates automatically.
- **Assuming energy conservation applies to non-conservative systems:** Energy is conserved only when all forces are conservative or when you account for work done by non-conservative forces (friction, drag). Friction converts mechanical energy to [heat](/glossary/), so mechanical energy decreases.

## Intuition

Classical mechanics is the physics of how things move, from cannonballs to planets to spacecraft, and its [power](/glossary/) lies in its ability to predict the future given the present. Newton's formulation (F = ma) tells you that forces cause [acceleration](/glossary/), and that's the whole story for most practical purposes. But Lagrangian and Hamiltonian mechanics reveal something deeper: the laws of physics can be derived from a single principle, that nature follows the path of least action. The Lagrangian (kinetic minus [potential energy](/glossary/)) encodes everything about a system's dynamics, and the Euler-Lagrange equations extract the equations of motion from it. This reformulation isn't just mathematically elegant; it's practically indispensable for systems with constraints (pendulums on moving supports, molecules with fixed bond lengths, robotic arms with joints).

The Hamiltonian reformulation takes this further by recasting mechanics in terms of positions and momenta rather than positions and velocities. Phase space, the space of all possible positions and momenta, becomes the natural arena for dynamics. Every point in phase space represents a complete state of the system, and the Hamiltonian equations describe how the system flows through phase space over time. This viewpoint is the direct ancestor of quantum mechanics, where the Hamiltonian operator determines time evolution, and statistical mechanics, where the structure of phase space determines thermodynamic properties.

Noether's theorem is perhaps the deepest insight in classical mechanics: every continuous symmetry of a physical system corresponds to a conserved quantity. Translational symmetry gives conservation of momentum. Rotational symmetry gives conservation of angular momentum. Time-translation symmetry gives [conservation of energy](/glossary/). This isn't just a mathematical curiosity, it's the organising principle of all physics. When you understand why angular momentum is conserved, you understand why gyroscopes work, why planets orbit in ellipses, and why quantum spin is quantised. Classical mechanics isn't just the starting point for physics; it's the framework that all subsequent theories must reduce to in the appropriate limit.
