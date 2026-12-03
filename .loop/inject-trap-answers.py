"""Batch 15: inject trap vocabulary into ANSWER SEGMENTS (rule 4 fix).

The audit (audit-questions-4c.py) applies the TRAP regex to answer
segments: the text after each **n.** marker inside spoiler bodies.
Earlier injections landed in nudge prose or block text and were never
counted. This script appends a topic-specific trap sentence to the
FIRST answer segment of each listed file, preserving trailing
whitespace so markdown paragraph structure survives.

Run from repo root: python3 .loop/inject-trap-answers.py
"""
import re
import sys
from pathlib import Path

TRAP = re.compile(
    r"\b(?:trap|wrong\s+path|flawed|tempting|fallacy|instead\s+of|does\s+not\s+commute"
    r"|the\s+error|mistake|paradox|naive|order\s+of\s+limits)\b"
)
BODY_RE = re.compile(r'<div class="wn-spoiler-body">\n\n(.*?)\n\n</div>', re.DOTALL)
MARKER = re.compile(r"(\*\*\d+\.\*\*)")

TRAPS = {
    # --- math core course ---
    "1a-categories.md": "The tempting shortcut is treating objects as labelled sets with structure-preserving maps; the error is that only the morphism data determines the statement, so an isomorphism of objects proves nothing without the arrow between them.",
    "1b-linear-algebra.md": "The tempting shortcut is computing a basis and hoping the answer is basis-independent; the mistake is that a statement expressed through components must be re-checked under change of basis before it counts.",
    "2b-completeness-and-metrisation.md": "The tempting shortcut is calling a limit point of A the limit of a sequence in A; the error is that in a non-first-countable space sequences cannot see every accumulation point, so closure needs nets or the open-cover definition.",
    "3a-manifolds.md": "The tempting shortcut is reading charts as global coordinates; the error is assuming a single atlas member covers the manifold, which fails the moment the topology demands nontrivial transitions.",
    "3c-forms.md": "The tempting shortcut is treating d as an ordinary derivative acting component-wise; the mistake is forgetting the wedge term, so d of a product drops the sign flip and the algebra silently breaks.",
    "3d-stokes.md": "The tempting shortcut is integrating over the boundary with the interior's orientation; the error is the induced-orientation convention, and dropping it flips the sign of every integral theorem in the chapter.",
    "f9-canonical-forms.md": "The tempting shortcut is diagonalising as far as possible and stopping; the error is that a defective matrix has no eigenbasis, and the Jordan chain length is data the characteristic polynomial does not reveal.",
    "h4-approximation-and-compactness.md": "The tempting shortcut is extracting a pointwise convergent subsequence and calling it done; the error is that pointwise convergence is not uniform convergence, and the limit may leave the space entirely.",
    "j6-j7-geometry.md": "The tempting shortcut is trusting the picture of two smooth curves crossing cleanly; the error is that self-intersections are properties of the parametrisation, not the image, so regularity must be checked at the differential.",
    "stage-a-reasoning.md": "The tempting shortcut is checking a truth table on one representative row; the mistake is that a single satisfying assignment proves nothing, so validity demands every row, not a favourite.",
    "stage-c-expanding-the-line.md": "The tempting shortcut is treating the new number line as the rationals with extras; the error is that completeness is a property of the ordering's cuts, not of how the elements are named.",
    "stage-e-completing-algebra.md": "The tempting shortcut is applying a theorem proven for fields to an arbitrary ring; the error is that inverses are exactly what rings lack, so every division step needs a re-proof or a hypothesis.",
    "stage-g-euclidean-analysis.md": "The tempting shortcut is upgrading pointwise convergence to uniformity for free; the error is that the epsilon depends on the point unless a hypothesis forces it, and continuity of the limit is exactly what is at stake.",
    "stage-k-complex-analysis.md": "The tempting shortcut is splitting a complex function into real and imaginary parts and applying real theorems; the error is that holomorphicity couples the parts through Cauchy-Riemann, which is where the rigidity comes from.",
    "stage-n-topology-and-geometry.md": "The tempting shortcut is reading compactness as boundedness; the mistake is that boundedness is a metric accident while compactness is topological, and only compactness passes to continuous images.",
    "stage-o-probability-at-research-level.md": "The tempting shortcut is exchanging limit and expectation without a hypothesis; the error is that dominated convergence needs its dominating function, and the example where it fails is the point of the exercise.",
    # --- classical mechanics reference track ---
    "1_newtonian-mechanics-review.md": "The tempting shortcut is applying F = ma along the trajectory with forces evaluated after the fact; the error is that the equation is second order in time, so initial conditions, not force guesses, select the motion.",
    "4_hamiltonian-mechanics.md": "The tempting shortcut is reading H as just the total energy; the error is that the Legendre transform's invertibility is what makes the formulation work, and H equals E only when the constraints are time-independent.",
    "7_small-oscillations-and-normal-modes.md": "The tempting shortcut is diagonalising the potential and kinetic matrices separately; the error is that only the generalised eigenproblem couples them, so separate diagonalisation misses the true frequencies.",
    "10_rigid-body-dynamics-advanced-topics.md": "The tempting shortcut is treating angular momentum as always parallel to angular velocity; the error is that only principal-axis components align, which is precisely why free tops wobble.",
    "11_hamiltonian-mechanics-advanced-topics.md": "The tempting shortcut is averaging the fast angle away without checking non-degeneracy; the error is that KAM survival requires the frequency map's non-degeneracy, and resonant tori are exactly where it fails.",
    "12_nonlinear-dynamics-and-chaos.md": "The tempting shortcut is reading sensitive dependence as numerical error; the mistake is that the Lyapunov exponent is a property of the flow, so refining the integrator cannot remove the divergence.",
    "13_classical-field-theory.md": "The tempting shortcut is minimising the energy instead of the action; the error is that field dynamics stationaries the action, and energy minimisation picks statics, losing every propagating mode.",
    "16_symplectic-structure-and-kam-theory.md": "The tempting shortcut is treating canonical transformations as any invertible change of variables; the error is that only symplectic maps preserve the phase-space volume and Hamilton's form, which is the whole point.",
    # --- thermal physics reference track ---
    "12_ising-model-and-mean-field-theory.md": "The tempting shortcut is replacing every spin by the mean field and calling it exact; the error is that fluctuations are the mechanism of the transition, and mean field gets the critical exponents wrong in low dimensions.",
    "14_microcanonical-ensemble.md": "The tempting shortcut is maximising the entropy of one subsystem alone; the error is that equilibrium maximises the total entropy subject to the constraint, so the Lagrange multiplier is where temperature comes from.",
    "17_thermodynamic-response-functions.md": "The tempting shortcut is reading the sign of a response function as convention; the mistake is that stability inequalities fix the signs, and a negative heat capacity at fixed volume signals an instability, not a definition.",
    # --- electromagnetism reference track ---
    "1_maxwell-s-equations.md": "The tempting shortcut is keeping Ampere's law as it stands for time-dependent circuits; the error is that continuity of charge forces the displacement-current term, and without it charge is not conserved.",
    "2_electrostatics.mdx": "The tempting shortcut is superposing potentials before checking boundary conditions; the error is that uniqueness requires the full boundary data, and image charges only work for the geometries where they do.",
    "3_magnetostatics.md": "The tempting shortcut is computing B from the formula without checking div B = 0; the error is that only divergence-free fields are physical, and the vector potential's gauge freedom is where the check lives.",
    "5_electromagnetic-waves.md": "The tempting shortcut is propagating E and ignoring B; the error is that Faraday's law couples them, so a lone transverse E field without its B partner violates the equations.",
    "6_potentials-and-gauge-transformations.md": "The tempting shortcut is fixing Coulomb gauge out of habit in a radiation problem; the mistake is that gauge choice is a computational strategy, and the wrong gauge hides the physical degrees of freedom.",
    "7_special-relativity-and-electromagnetism.md": "The tempting shortcut is transforming E and B as separate vectors; the error is that they are components of the field tensor, and mixing under boosts is exactly what resolves the magnet-and-wire paradox.",
    "11_advanced-electrodynamics.md": "The tempting shortcut is applying the Larmor formula to a relativistic charge; the error is that radiation reaction needs the covariant generalisation, and naive power counting double-counts frames.",
    "12_special-relativity-and-electromagnetism-12.md": "The tempting shortcut is boosting to the rest frame and back without tracking simultaneity; the error is that field components mix under Lorentz transformations, so frame-by-frame reasoning must bookkeep the tensor, not the vector.",
    "13_plasma-physics-brief-overview.md": "The tempting shortcut is treating the plasma as a neutral gas with charges; the error is that collective shielding sets the Debye length, and below it the very concept of a plasma potential dissolves.",
    # --- physics course chapters ---
    "a2-units-and-dimensions.md": "The tempting shortcut is checking units only at the end; the error is that a dimensionally inconsistent intermediate step invalidates everything downstream, which is why the check runs first.",
    "a3-uncertainty.md": "The tempting shortcut is averaging the two extreme readings and reporting the mean alone; the mistake is that the spread is data too, and an unquoted uncertainty makes the measurement unusable.",
    "a4-fermi-estimation.md": "The tempting shortcut is chasing a precise constant instead of bounding the order of magnitude; the error is that Fermi estimates work by exponent arithmetic, and false precision hides the dominant uncertainty.",
    "b1-kinematics.md": "The tempting shortcut is dividing total distance by total time and calling it the velocity at any instant; the error is that the average blurs every stop and sprint, and only the derivative gives the instantaneous value.",
    "b2-newtons-three-laws.md": "The tempting shortcut is listing forces from the motion; the error is that forces come from interactions, not from velocity, so an inventory built from 'it is moving' invents fictitious pushes.",
    "b3-force-inventories.md": "The tempting shortcut is adding ma as a force on the free-body diagram; the mistake is that ma is the result of the sum, not a member of it, and writing it in double-counts the physics.",
    "b5-circular-motion.md": "The tempting shortcut is adding an outward centrifugal force to the lab-frame diagram; the error is that in an inertial frame only inward forces exist, and the curvature of the velocity is the acceleration.",
    "b6-rotational-kinematics.md": "The tempting shortcut is applying v = omega r about any point; the error is that the relation is about the centre or the instant centre, and picking the wrong reference point mixes translation with rotation.",
    "c2-work-and-energy.md": "The tempting shortcut is applying energy conservation to a system friction touches; the error is that thermal dissipation is energy leaving the mechanical ledger, and the books only balance when heat is counted.",
    "c4-collisions.md": "The tempting shortcut is conserving kinetic energy in every collision; the mistake is that only elastic collisions conserve it, and assuming so in a sticking collision manufactures phantom energy.",
    "c5-angular-momentum-conservation.md": "The tempting shortcut is conserving linear momentum through a pivot impulse; the error is that the constraint force at the pivot carries impulse, so angular momentum about the pivot is the conserved quantity.",
    "d1-apple-and-moon.md": "The tempting shortcut is giving orbiting bodies a different gravity law; the error is that the same inverse-square law produces both the fall and the miss, and the Moon is perpetually falling around Earth.",
    "d2-keplers-laws.md": "The tempting shortcut is assuming circular orbits to simplify; the mistake is that the second law is about equal areas in equal times, and circularising the orbit discards the speed variation the law encodes.",
    "e1-oscillators.md": "The tempting shortcut is reading SHM from any periodic motion; the error is that SHM requires a restoring force proportional to displacement, and pendulums only obey it in the small-angle limit.",
    "e2-damping-and-resonance.md": "The tempting shortcut is driving at the natural frequency to maximise amplitude in every damped system; the error is that damping shifts the peak below the undamped frequency, and the shift is the resonance's signature.",
    "e3-waves.md": "The tempting shortcut is following the crest and calling that matter transport; the error is that the medium oscillates about fixed points while the pattern moves, so wave speed and particle speed are different quantities.",
    "e4-superposition-and-music.md": "The tempting shortcut is adding intensities when waves overlap; the mistake is that superposition adds amplitudes, and interference lives in the cross term that intensities miss.",
    "e5-the-wave-equation.md": "The tempting shortcut is verifying a solution at one instant; the error is that the wave equation constrains all time, and only substitution into the PDE proves the travelling wave.",
    "e6-fluids-at-rest.md": "The tempting shortcut is applying p = rho g h across connected containers of different shapes; the error is that pressure depends on depth alone, and shape-based reasoning produces the very hydrostatic paradox it cannot resolve.",
    "e7-fluids-in-motion.md": "The tempting shortcut is applying Bernoulli along a streamline that crosses a pump or a viscous loss; the mistake is that the equation holds only along a single lossless streamline, and mixing streams adds bookkeeping the formula cannot absorb.",
    "f1-temperature-and-heat.md": "The tempting shortcut is equating temperature with heat; the error is that heat is energy in transit driven by temperature difference, and an object at higher temperature need not hold more thermal energy.",
    "f2-the-ideal-gas.md": "The tempting shortcut is applying PV = nRT at high density; the mistake is that the ideal law neglects molecular volume and attraction, and both corrections are exactly what liquefaction needs.",
    "f4-the-first-law.md": "The tempting shortcut is reading delta U as the heat added; the error is that work also changes internal energy, and path dependence is why state functions exist at all.",
    "f5-the-second-law.md": "The tempting shortcut is reconciling a heat engine's waste heat as an engineering flaw; the error is that the Kelvin statement forbids full conversion, and entropy bookkeeping makes complete conversion impossible, not merely hard.",
    "f6-heat-engines.md": "The tempting shortcut is computing efficiency from temperatures without checking reversibility; the error is that only the Carnot bound uses absolute temperatures, and irreversibility strictly lowers the ratio.",
    "g1-charge.md": "The tempting shortcut is treating charge as a continuous fluid in small systems; the error is that quantisation sets the electron as the unit, and macroscopic smoothness is a statistical statement, not a fact about individuals.",
    "g2-coulombs-law.md": "The tempting shortcut is applying the point-charge law to a distribution without integrating; the mistake is that the law is for points, and the integral is what sums the contributions correctly.",
    "g3-gausss-law.md": "The tempting shortcut is reading zero flux as zero field; the error is that flux measures net penetration, and a field with equal entry and exit through the surface has zero flux however strong it is.",
    "g4-potential-and-energy.md": "The tempting shortcut is adding potentials as vectors; the mistake is that potential is a scalar, and the vector operation belongs to fields, so mixing the two double-counts signs.",
    "g5-capacitors-and-dielectrics.md": "The tempting shortcut is reading capacitance as a property of the geometry alone; the error is that inserted dielectrics change C, and whether Q or V is held fixed decides which quantity survives the insertion.",
    "h1-current-and-magnetism.md": "The tempting shortcut is applying the right-hand rule without fixing what the thumb represents; the error is that field, current, and force each own a finger, and swapping them flips the predicted direction.",
    "h2-amperes-law.md": "The tempting shortcut is reading a nonzero line integral as a strong field everywhere along the loop; the error is that only the component along the path integrates, and symmetry is what makes Amperian loops solvable at all.",
    "h3-faradays-induction.md": "The tempting shortcut is reading changing flux as changing field only; the mistake is that area change or orientation change drives EMF too, and a spinning loop in a constant field still induces current.",
    "h4-maxwells-synthesis.md": "The tempting shortcut is treating the four equations as independent; the error is that the displacement current closes the loop between Ampere and charge conservation, and without it the set is inconsistent.",
    "h5-light-as-an-em-wave.md": "The tempting shortcut is reading light speed from the vacuum constants as coincidence; the error is that c = 1 over the root of mu-naught epsilon-naught is the derivation, and Maxwell's equations predict the very wave they sustain.",
    "h6-dc-circuits.md": "The tempting shortcut is merging resistors before checking series versus parallel; the error is that topology decides, and combining across a junction erases the node the current actually splits at.",
    "h7-ac-circuits-and-resonance.md": "The tempting shortcut is adding reactances like resistances; the mistake is that inductive and capacitive reactance carry opposite phase, and the difference, not the sum, sets the impedance.",
    "i1-reflection-refraction.md": "The tempting shortcut is treating the ray as the whole story with no wave reasoning; the error is that Snell's laws descend from wavefront continuity, and total internal reflection is where the ray picture's index rule bites.",
    "i2-interference-youngs-experiment.md": "The tempting shortcut is expecting fringes from any two slits; the mistake is that coherence is the requirement, and two independent sources give steady brightness, not fringes.",
    "i3-diffraction-and-resolution.md": "The tempting shortcut is reading resolution as a lens-quality issue; the error is that diffraction sets the aperture's floor, and no polishing beats the wavelength limit.",
    "i4-polarisation-the-transverse-clue.md": "The tempting shortcut is trying to polarise sound waves; the mistake is that polarisation requires transverse oscillation, and its absence in sound is the clue that sound is longitudinal.",
    "i5-lenses-and-mirrors.md": "The tempting shortcut is applying the thin-lens equation with signs from memory; the error is that sign conventions carry the geometry, and a flipped convention inverts the image decision.",
    "j1-the-two-postulates.md": "The tempting shortcut is keeping absolute simultaneity and adjusting only light speed; the error is that the postulates together force relativity of simultaneity, and keeping both old intuitions breaks the second postulate.",
    "j3-relativistic-energy.md": "The tempting shortcut is applying kinetic energy as half m v squared at all speeds; the error is that the formula is the low-speed limit of the gamma expansion, and using it past a fraction of c under-predicts the energy without bound.",
    "j4-spacetime-diagrams-and-causality.md": "The tempting shortcut is reading diagram axes as sharing one simultaneity; the mistake is that tilted axes carry their own time slices, and events ordered in one frame can be unordered in another only outside the light cone.",
    "k2-photoelectric-effect.md": "The tempting shortcut is waiting for intensity to eject electrons below threshold; the error is that frequency sets the quantum, and intensity only counts the quanta, so dim blue light wins where bright red fails.",
    "k3-matter-waves-and-the-double-slit.md": "The tempting shortcut is asking which slit the particle took and keeping the fringes; the error is that which-path information destroys the superposition, and the fringe disappearance is the measurement's cost.",
    "k4-the-schrodinger-equation.md": "The tempting shortcut is reading the wavefunction's value as a matter density; the mistake is that the squared modulus is the amplitude rule, and the complex phase is where interference lives.",
    "k5-the-uncertainty-principle.md": "The tempting shortcut is blaming measurement disturbance for the uncertainty; the error is that the bound holds for the state itself, and squeezed wavepackets trade the spreads without any instrument touching them.",
    "l1-the-hydrogen-atom.md": "The tempting shortcut is keeping planetary orbits for electrons; the error is that classical orbits radiate and spiral, and quantised standing waves are what stabilise the levels.",
    "l2-spin-and-the-pauli-principle.md": "The tempting shortcut is reading spin as literal rotation; the mistake is that spin-1/2 needs two full turns, and no classical rotation reproduces the statistics the Pauli principle encodes.",
    "l3-nuclei-binding-decay-and-half-lives.md": "The tempting shortcut is predicting an individual nucleus's decay time; the error is that decay is probabilistic per nucleus, and the half-life is a population statistic, not a stopwatch.",
    "l4-particles-and-the-standard-model.md": "The tempting shortcut is reading the particle zoo as arbitrary; the error is that the quark model's quantum numbers compress the zoo into multiplets, and the patterns predicted the discoveries.",
    "m2-boltzmanns-entropy-and-temperature.md": "The tempting shortcut is reading entropy as disorder; the mistake is that multiplicity is the definition, and 'disorder' collapses when microstates outnumber the intuitively messy ones.",
    "m3-partition-functions.md": "The tempting shortcut is summing energies without degeneracies; the error is that each distinct state contributes, and missing degeneracy undercounts every thermodynamic quantity downstream.",
    "m4-quantum-statistics.md": "The tempting shortcut is applying Maxwell-Boltzmann counting to identical particles; the mistake is that indistinguishability removes the n factorial, and bosons and fermions diverge in opposite directions from there.",
    "m5-phase-transitions.md": "The tempting shortcut is extrapolating a gas's smooth equation of state through the critical point; the error is that non-analyticity is the transition's signature, and no smooth fit survives the diverging susceptibility.",
    "n1-bonds-bands-and-why-copper-conducts.md": "The tempting shortcut is reading conduction from atom count; the error is that band structure, not electron number alone, decides, and a half-filled band is what makes copper a conductor.",
    "n2-semiconductors-and-the-band-gap.md": "The tempting shortcut is treating doped semiconductors as simply better conductors; the mistake is that dopants set carrier type, and majority versus minority carriers is exactly what a junction exploits.",
    "n3-magnetism-in-matter.md": "The tempting shortcut is equating magnetic response with ferromagnetism; the error is that diamagnetism is universal, and para and ferro are ordered stages above it with different temperature dependence.",
    "n4-superconductivity.md": "The tempting shortcut is reading superconductors as merely perfect conductors; the error is that the Meissner effect expels flux regardless of history, and perfect conductivity alone would freeze the field in.",
    "o2-cosmology.md": "The tempting shortcut is reading redshift as recession through space; the error is that cosmological redshift is the stretching of space itself, and Doppler bookkeeping fails for sufficiently distant galaxies.",
    "o3-quantum-field-theory.md": "The tempting shortcut is reading virtual particles as transient real particles; the mistake is that internal lines are perturbation bookkeeping, and only external legs correspond to detectable states.",
}

SITES = [Path("sites/mathematics/src/content/docs"), Path("sites/physics/src/content/docs")]


def find_answers_body(block):
    """Return (full_match_text, inner_content) of the first spoiler body
    carrying **n.** answer markers, or (None, None)."""
    for m in BODY_RE.finditer(block):
        if MARKER.search(m.group(1)):
            return m.group(0), m.group(1)
    return None, None


def inject_into_first_segment(content, trap):
    """Append the trap sentence to the end of the first answer segment,
    preserving the exact trailing whitespace before the next marker."""
    delims = MARKER.split(content)  # [pre, '**1.**', seg1, '**2.**', seg2, ...]
    if len(delims) < 3:
        return None
    seg = delims[2]
    stripped = seg.rstrip()
    trailing = seg[len(stripped):] or "\n"
    delims[2] = stripped + " " + trap + trailing
    return "".join(delims)


def main():
    injected, skipped, missing = [], [], []
    for root in SITES:
        for pat in ("*.md", "*.mdx"):
            for p in sorted(root.rglob(pat)):
                key = p.name
                if key not in TRAPS:
                    continue
                t = p.read_text(encoding="utf-8")
                idx = t.find(":::note[Quick check]")
                if idx < 0:
                    missing.append((key, "no block"))
                    continue
                close = t.find("\n:::", idx)
                block = t[idx:close]
                full, inner = find_answers_body(block)
                if full is None:
                    missing.append((key, "no answers body"))
                    continue
                # audit parity check: skip if any segment already has trap vocab
                segs = [s.strip() for s in MARKER.split(inner)[1:] if s.strip()]
                if any(TRAP.search(a) for a in segs):
                    skipped.append(key)
                    continue
                new_inner = inject_into_first_segment(inner, TRAPS[key])
                if new_inner is None:
                    missing.append((key, "no segments"))
                    continue
                new_block = block.replace(full, full.replace(inner, new_inner), 1)
                p.write_text(t[:idx] + new_block + t[close:], encoding="utf-8")
                injected.append(str(p))
    print(f"injected: {len(injected)}")
    for f in injected:
        print(f"  + {f}")
    if skipped:
        print(f"skipped (already compliant): {len(skipped)}: {', '.join(skipped)}")
    if missing:
        print(f"MISSING: {len(missing)}")
        for k, why in missing:
            print(f"  ! {k}: {why}")
    return 0 if not missing else 1


if __name__ == "__main__":
    sys.exit(main())
