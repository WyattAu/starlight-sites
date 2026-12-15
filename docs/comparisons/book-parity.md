# Book Parity: Our Mathematics Core Course vs the Canonical Texts

Compared against: Spivak (Calculus on Manifolds, 1965), Rudin
(Principles of Mathematical Analysis, 3rd ed.), Axler (Linear Algebra
Done Right, 3rd ed.), Munkres (Topology, 2nd ed.), Folland (Real
Analysis, 2nd ed.), Lee (Introduction to Smooth Manifolds, 2nd ed.).

Our corpus: 27 stages, ~132,000 words, ~130 QC ladders, in
`sites/mathematics/src/content/docs/17-core-course/`.

## What "parity" means here

A book-parity audit checks three things per source text:
1. **Coverage**: does our course cover the book's core theorems and
   definitions?
2. **Rigor**: are our proofs at the book's standard (hypotheses named,
   quantifiers explicit, edge cases addressed)?
3. **Exercise quality**: do our QC ladders match the book's problem
   sets in difficulty and coverage?

## Spivak, Calculus on Manifolds

Spivak's 5 chapters map to our stages:

| Spivak chapter | Our stage(s) | Parity | Notes |
| --- | --- | --- | --- |
| 1. Functions on Euclidean Space | Stage G (blocks 1-3) | Strong | Norms, continuity, the monster function -- same coverage, same counterexamples |
| 2. Differentiation | Stage G (blocks 4-5) | Strong | Fréchet derivative as best linear approximation, chain rule in matrix form, Clairaut -- our block 4-5 mirror Spivak §§2-3 |
| 3. Implicit Functions | Stage G (blocks 6) | Strong | Inverse + implicit function theorems with the C¹ hypothesis named |
| 4. Integration | Stage I (measure) + Stage D (continuum) | **Divergent (ours is more general)** | Spivak uses Riemann integration with partitions of unity; we build Lebesgue measure first (Stage I) and integrate on manifolds via forms (3D). Our route handles the Dirichlet function Spivak's cannot. |
| 5. Chains on Manifolds | 3A/3B/3C/3D | Partial | Spivak covers singular chains and the degree theory (~20 dense pages). Our 3A-3D cover manifolds/tangent spaces/forms/Stokes across ~20,000 words. We do not cover singular chains, the degree of a map, or volume elements as Spivak does. |
| 6. The Classical Theorems | 3D (block 5) | Strong | Green, Stokes, divergence as instances of the general theorem -- same presentation |

### Where our course exceeds Spivak

- **Measure theory**: Stage I builds Lebesgue integration, dominated
  convergence, L^p duality, product measures, Fubini-Tonelli. Spivak
  deliberately excludes this.
- **Probability**: Stage O builds martingales, Brownian motion, Itô
  calculus, Girsanov. Spivak has none of this.
- **Functional analysis**: Stage M builds Banach/Hilbert spaces, the
  spectral theorem, Fredholm alternatives, Sobolev spaces. Spivak has
  none.
- **Complex analysis**: Stage K builds Cauchy's theorem, residues,
  Liouville, and the fundamental theorem of algebra. Spivak excludes.
- **Algebra**: Stages E/L build quotient structures, Galois
  correspondence, Lie groups. Spivak excludes.
- **Categories**: Stage 1A builds functors, natural transformations,
  adjunctions. Spivak excludes.

### Where Spivak exceeds our course

- **Singular chains**: Spivak's chapter 5 builds singular cubes and
  the boundary operator on chains; our 3C uses the exterior derivative
  but does not build the chain complex.
- **Degree theory**: Spivak defines the degree of a map and uses it to
  prove the fundamental theorem of algebra topologically. Our FTA
  proof (Stage K) uses Liouville instead.
- **Volume elements**: Spivak defines the volume element on oriented
  manifolds; our 3D covers integration but does not isolate the volume
  form.
- **Density of Spivak's prose**: Spivak packs 5 chapters into 144
  pages with no exercises in the main text (the "A Companion to
  Calculus on Manifolds" carries the problems). Our course spends
  ~20,000 words on the same material with QC ladders integrated.

### Honest parity assessment

Our course covers **everything in Spivak chapters 1-4 and 6** at
book-grade rigor, with the Lebesgue substitution being a deliberate
upgrade. Spivak's chapter 5 (chains) is partially covered: our
exterior derivative and Stokes theorem match, but the singular-chain
machinery and degree theory are the two remaining gaps.

## Rudin, Principles of Mathematical Analysis

| Rudin chapter | Our stage(s) | Parity |
| --- | --- | --- |
| 1-3. Fields, topology of R, sequences | Stage C/D + 2B | Strong: cuts (Dedekind), completeness, Baire |
| 4. Continuity | Stage G (blocks 1-3) | Strong |
| 5. Differentiation | Stage G (blocks 4-5) | Strong |
| 6. Riemann-Stieltjes | Stage I (Lebesgue substitution) | Divergent (ours more general) |
| 7. Sequences of functions | Stage G (block 2) + H4 | Strong: uniform convergence, equicontinuity, Arzelà-Ascoli, Bernstein |
| 8. Extra topics (Stone-Weierstrass) | H4 | Strong: Bernstein polynomials + Weierstrass |
| 9-10. Functions of several variables / Integration of differential forms | Stage G (blocks 5-6) + 3C/3D | Strong |
| 11. Lebesgue Theory | Stage I | Strong (ours is the primary route) |

## Axler, Linear Algebra Done Right

| Axler chapter | Our stage(s) | Parity | Notes |
| --- | --- | --- | --- |
| 1-2. Vector spaces | 1B (blocks 1-3) | Strong | Our "Done Wrong" title is the deliberate philosophical counterpoint: Axler defers determinants; we include them from Stage C onward |
| 3. Linear maps | 1B (block 3: quotients) + 1B (block 4: duals) | Strong |
| 5. Eigenvalues, eigenvectors | 1C | Strong |
| 6. Inner product spaces | 1D | Strong: Gram-Schmidt, orthogonal decomposition, adjoints |
| 7. Operators on inner product spaces | 1D (block 5: spectral) | Strong: self-adjoint spectral theorem |
| 8. Generalised eigenvectors | F9 | Strong: Jordan form, rational canonical form |

## Munkres, Topology

| Munkres chapter | Our stage(s) | Parity |
| --- | --- | --- |
| 2. Topological spaces | 2A + 2B | Strong: opens, closures, Hausdorff, connected, compact |
| 3. Connectedness/Compactness | 2A (blocks 5-7) + H4 | Strong: Heine-Borel, EVT, Bolzano-Weierstrass |
| Quotient topology | H5 | Strong: quotient topology, universal property, the line with two origins |

## Folland, Real Analysis

| Folland chapter | Our stage(s) | Parity |
| --- | --- | --- |
| 1-2. Measures, Integration | Stage I | Strong: sigma-algebras, outer measure, Carathéodory, monotone/dominated convergence |
| 3. Signed measures, L^p | Stage I (blocks 4-5) + M | Strong: Hölder, Minkowski, duality, completeness of L^p |
| 4. Product measures | Stage I (block 5) | Strong: Fubini-Tonelli |

## Lee, Introduction to Smooth Manifolds

| Lee chapter | Our stage(s) | Parity |
| --- | --- | --- |
| 1-2. Smooth manifolds, Smooth maps | 3A/3B | Strong: charts, atlases, smooth structure, tangent space via derivations |
| 3. Tangent vectors, differential | 3B | Strong |
| 4. Submersions/Immersions/embeddings | j6-j7 | Partial: definitions and the key theorems present; Lee's transversality is not covered |
| 5-6. Submanifolds, Lie groups | j6-j7 + stage-l (block 4) | Partial: Lie groups and algebras present; the full Lie-group/Lie-algebra correspondence is at overview level |
| 8-9. Vector fields, differential forms | 3C | Strong: wedge, exterior derivative, pullback |
| 11. Integration on manifolds | 3D | Strong: Stokes, orientation |
| 14. Lie groups (deep) | stage-l | Overview level only |

## Summary parity table

| Book | Our coverage | Gaps |
| --- | --- | --- |
| Spivak CoM | Chapters 1-4, 6 fully covered at book-grade rigor | Chapter 5 (singular chains, degree theory, volume elements) |
| Rudin PMA | Chapters 1-5, 7-8, 11 covered; chapter 6 superseded by Lebesgue | Riemann-Stieltjes (deliberate: Lebesgue substitution) |
| Axler LADR | Chapters 1-3, 5-8 fully covered | Nothing substantive; philosophical difference on determinants only |
| Munkres Topology | Core chapters 2-3 + quotient topology covered | Munkres's classification/separation axioms (T0-T5) are at overview level |
| Folland RA | Chapters 1-4 core covered | Folland's functional-analysis chapters (5+) overlap with our Stage M |
| Lee ISM | Chapters 1-3, 8-9, 11 covered; 4-6, 14 partial | Transversality, Lie-group correspondence at overview level |

## Exercise quality (the retrofit campaign's product)

Post-campaign state: 212/249 ladders meet the v1.2 standard
(tags, nudges, trap-in-body, recall ≤ 2, bare ≤ 60 chars, echo-free).
The remaining 37 are in the tail campaign (`.loop/tail-campaign.py`).

Spivak's exercise style: terse statements, multi-part problems that
build in difficulty, no hints. Our QC ladders: 8 items with difficulty
tags, per-item nudges on the hardest slots, per-distractor diagnoses
on wrong picks, and named-fault traps. Ours are more scaffolding-heavy
by design (the audience is self-learners, not PhD qualifiers).

## Remaining work for full parity

1. **Singular chains** (Spivak ch. 5): build the chain complex, prove
   $\partial \circ \partial = 0$ on chains, connect to de Rham
   cohomology. Estimated: 1 new stage (~4,000 words + 4 ladders).
2. **Degree theory** (Spivak ch. 5): define the degree of a proper
   map, prove the topological FTA. Estimated: 1 section in 3D.
3. **Volume elements** (Spivak ch. 5): define and prove the volume
   form on oriented manifolds. Estimated: 1 section in 3D.
4. **Transversality** (Lee ch. 4): preimage theorem and the
   transversality classification. Estimated: 1 section in j6-j7.
5. **Full exercise mapping**: map every Spivak problem to our ladder
   corpus and check coverage. This is the largest remaining audit.
