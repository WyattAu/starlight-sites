# Rudin Principles of Mathematical Analysis (Ch. 9-11): Exercise Mapping

Maps every exercise in chapters 9 (Functions of Several Variables), 10
(Integration of Differential Forms), and 11 (The Lebesgue Theory) of
Rudin's *Principles of Mathematical Analysis*, 3rd edition, to our QC
ladder corpus. Counts and statements were verified against the 3rd-ed
text: ch 9 exercises 1-31 (pp. 239-244), ch 10 exercises 1-32
(pp. 288-298), ch 11 exercises 1-18 (pp. 332-334). Our ladders are in
the 17-core-course stages; "block" numbers are the numbered sections
inside a stage file.

Coverage: yes = our ladder covers this at comparable rigor; partial =
the missing piece is stated precisely; gap = not covered; divergent =
deliberate divergence (our Lebesgue-first or chart-first route makes
the exercise moot or supersedes it).

## Chapter 9: Functions of Several Variables (31 exercises)

| Rudin # | Topic | Our ladder | Coverage |
| --- | --- | --- | --- |
| 9.1-9.4 | Span, invertibility, kernel and range | 1B blocks 1-3 | yes |
| 9.5 | Linear functionals on R^n, operator norm | 1D block 4 | yes |
| 9.6 | Partials exist everywhere, f discontinuous | Stage G blocks 3-4 | yes |
| 9.7 | Bounded partials imply continuity | Stage G block 5 | partial |
| 9.8 | Local max implies zero derivative | Stage G block 11 | yes |
| 9.9 | f' = 0 on a connected open set | Stage G block 11 | yes |
| 9.10 | D_j f = 0 on convex sets; the horseshoe | Stage G block 11 | partial |
| 9.11 | Gradient product and quotient rules | Stage G block 5 | yes |
| 9.12 | Torus critical points, dense irrational curve | Stage G blocks 5, 10-11 | partial |
| 9.13 | Curves constrained to a sphere | Stage G block 5 | yes |
| 9.14-9.15 | Bounded partials, directional derivatives, line minima | Stage G blocks 3-4 | partial |
| 9.16 | The IFT needs continuous f' (n = 1) | Stage G block 6 | partial |
| 9.17 | Polar and complex local inverses | Stage G block 6 | yes |
| 9.18 | Linear IFT: which variables to solve for | 1B blocks 3-4 | yes |
| 9.19-9.21 | Implicit solving for polynomial equations | Stage G block 13 | yes |
| 9.22 | Partials of an implicit function | Stage G blocks 12-13 | yes |
| 9.23 | Rank and range of a rational map | Stage G block 13 + 1B | partial |
| 9.24-9.25 | Projections, rank-nullity | 1B block 3 | yes |
| 9.26-9.28 | Mixed partials that disagree | Stage G blocks 5, 14 | yes |
| 9.29 | C^k derivatives under index permutation | Stage G blocks 5, 11 | yes |
| 9.30 | Taylor's theorem in n variables | Stage G block 11 | yes |
| 9.31 | Second-derivative test from degree-2 Taylor | Stage G blocks 11, 14 | yes |

**Coverage: 20/31 yes, 11/31 partial, 0 gap** -- the IFT pipeline (blocks 6,
12-13) is fully laddered, and block 6's quick check uses Rudin's own
example (e^x cos y, e^x sin y). The gaps are Rudin's pathology gallery:
9.14-9.16 and 9.26-9.28 (the triangle-wave construction) are examples
of theorems we ladder (Clairaut, IFT hypotheses) whose sharpness is
not; 9.31's Hessian classification criterion is the one proof-level
piece block 11 does not isolate.

## Chapter 10: Integration of Differential Forms (32 exercises)

| Rudin # | Topic | Our ladder | Coverage |
| --- | --- | --- | --- |
| 10.1-10.2 | Cell integration, iterated-integral order | Stage I block 5 | divergent |
| 10.3-10.4 | Primitive mappings, flips, the 10.7 proof route | Stage I §5 (primitive route laddered) | yes |
| 10.5-10.6 | Partition of unity: metric-space version, C^∞ | 3D block 3 | partial |
| 10.7-10.8 | Simplex convexity, affine maps, Jacobians | 3E block 1 + Stage I block 5 | yes |
| 10.9-10.11 | Polar coordinates, Gaussian and beta integrals | Stage I §5 (polar, Gaussian, Gamma laddered) | yes |
| 10.12-10.13 | Simplex sweep map, Gamma ratio | Stage I §5 + Stage M | partial (Beta-Gamma and Gamma laddered; simplex sweep not) |
| 10.14-10.15 | Wedge anticommutation and pairing | 3C blocks 1-2 | yes |
| 10.16 | Boundary squared is zero | 3E block 1 | yes |
| 10.17-10.20 | Unit square and unit cube as chains | 3E block 1 | partial |
| 10.21 | Integration by parts for forms | 3C block 2 + 3D block 5 | yes |
| 10.22 | Winding form, index of a closed curve | 3E §2 + 3C §4 | yes |
| 10.23 | Solid angle form on R^3 - {0} | 3C §4 | yes |
| 10.24 | Poincaré lemma on convex sets | 3C §4 (homotopy operator) | yes |
| 10.25-10.27 | Period criterion; exactness off R^3 - {0}; homotopy primitives | 3C §4 | yes |
| 10.28 | Stokes check on the annulus | 3D blocks 4-5 | yes |
| 10.29 | The auxiliary function inside Theorem 10.38 | 3D block 3 | partial |
| 10.30 | Gram determinant equals \|N\|^2 | 3E §3 | partial |
| 10.31 | Green's identities, harmonic uniqueness | 3D block 6 | partial |
| 10.32 | The Möbius band: nonorientability | 3D block 2 | partial |

**Coverage: 18/32 yes, 12/32 partial, 0/32 gap, 2/32 divergent** (2026-12-18: 3C §4 and the Stage I change-of-variables route closed all four uncovered rows and seven partials) -- the Stokes-side
machinery is strong: wedge algebra, ∂∂ = 0, Stokes on chains, and
integration by parts are laddered at proof level. Two thin spots.
First, the change-of-variables route: we state and apply the formula
(Stage I block 5), but Rudin's primitive-mapping factorisation and his
polar/Gaussian/beta/Gamma computations are not laddered. Second, the
closed-forms cluster 10.22-10.27: the degree-side winding technology
exists (3E §2: z ↦ z^n on S^1, the topological FTA), but the explicit
forms η, Ω, ω_k, the Poincaré lemma, and the period criterion do not.
10.1-10.2 is divergent: Stage I block 5 (Fubini-Tonelli) proves
order-independence for Lebesgue-integrable functions, strictly more
general than Rudin's continuous-on-a-cell Definition 10.3.

## Chapter 11: The Lebesgue Theory (18 exercises)

| Rudin # | Topic | Our ladder | Coverage |
| --- | --- | --- | --- |
| 11.1-11.2 | Integral zero implies f = 0 a.e. | Stage I block 4 | yes |
| 11.3 | The convergence set is measurable | Stage I blocks 1-3 | partial |
| 11.4 | fg integrable for bounded measurable g | Stage I block 3 | yes |
| 11.5-11.6 | Fatou and dominated-convergence sharpness | Stage I block 3 | partial |
| 11.7 | Criterion for f' in L on [a, b] | Stage I (Lebesgue-first) | divergent |
| 11.8-11.9 | F(x) = ∫f: a.e. derivative, continuity | Stage G block 8 + Stage I | partial |
| 11.10 | L^2 implies L^1 on finite measure | Stage I block 4 | yes |
| 11.11 | L^1 is a complete metric space | Stage I block 4 | yes |
| 11.12 | Separate continuity vs continuity of g = ∫ f dy | Stage I block 5 | partial |
| 11.13 | Closed and bounded but not compact in L^2 | Stage M | yes |
| 11.14 | Complex measurability via plane open sets | Stage I block 1 | partial |
| 11.15 | Additive but not countably additive | Stage I blocks 1-2 | partial |
| 11.16-11.17 | sin n_k x: null convergence set; Bessel bounds | Stage I block 7 | partial |
| 11.18 | Equality case in Hölder | Stage I block 4 | yes |

**Coverage: 7/18 yes, 10/18 partial, 0 gap, 1/18 divergent** -- the core ladders land
exactly: Stage I block 4's quick check proves ‖f‖_1 = 0 implies
f = 0 a.e. (11.1-11.2) and states Hölder with its equality condition
(11.18). 11.7 is divergent: Rudin's criterion exists to reconcile derivatives
with his ch 6 Riemann-Stieltjes development, which Stage I deliberately
replaces (book-parity records this substitution); the surviving
content, the a.e. fundamental theorem (11.8-11.9), is only
statement-adjacent here -- Stage G block 8 proves FTC for continuous
integrands, not for f ∈ L.

---

## TOTAL: 49/81 fully covered (60%), 29 partial, 0 uncovered, 3 divergent

2026-12-18: 3C §4 (winding/solid-angle forms, Poincaré lemma, period
criterion), the Stage I change-of-variables route, and Stage G §14
(pathologies + Hessian test) closed every uncovered row and 11 partials.
The remaining partials are named in their rows.

81 exercises mapped (31 + 32 + 18). The yes share is honest for a course
whose centre of gravity is this material: the IFT pipeline, Stokes, and
the Lebesgue convergence/L^p core are laddered at proof level. The partial
mass sits in three shapes: sharpness counterexamples for theorems we
do ladder (mixed partials, Fubini, convergence theorems), explicit
computations inside proved frameworks (cube chains, polar/beta change
of variables), and the de Rham closed-form cluster.

## Gaps

| Uncovered / thin range | What is missing | Where the ladder belongs | Effort |
| --- | --- | --- | --- |
| 9.7, 9.10 | bounded-partials continuity; convex-dependence sharpness | Stage G block 5 QC items | S |
| 9.14-9.16, 9.26-9.28, 9.31 | pathology gallery + Hessian classification | Stage G blocks 5-6, 11 | M |
| 10.3-10.4, 10.9-10.13 | primitive-mapping proof; polar, Gaussian, beta, Gamma computations | Stage I block 5 additions or new block | L |
| 10.17-10.20 | square and cube chain tilings | 3E block 1 addition | S |
| 10.22-10.27 | Poincaré lemma, periods, canonical forms η, Ω, ω_k | new 3C block 4 | M |
| 10.29-10.32 | declared-fact proof, Gram identity, Green identities, Möbius | 3D blocks 2-3, 6 | M |
| 11.3, 11.5-11.6, 11.8-11.9, 11.12, 11.14-11.15 | convergence sharpness, a.e. FTC, Fubini caution, measurability basics | Stage I blocks 2-5 additions | M |
| 11.16-11.17 | orthogonality applications | Stage I block 7 additions | S |

## Recommended next ladders (prioritised)

1. **3C block 4: the Poincaré lemma and the canonical closed forms.**
   Closed-but-not-exact on star-shaped sets, the winding form η, the
   solid angle form Ω, the ω_k family, and the period criterion for
   exactness. Closes the 10.22-10.27 cluster (7 exercises, the largest
   single gap) and bridges naturally to 3F's homology.
2. **Stage I block 3 addendum: convergence-theorem sharpness and the
   a.e. FTC.** The Fatou and dominated-convergence counterexamples
   (11.5-11.6) plus F' = f a.e. for f ∈ L (11.8-11.9). These are the
   proofs a Lebesgue-first course is most expected to carry.
3. **Stage G block 11 addendum: the second-derivative test.** Hessian
   sign criterion for max/min/saddle from the degree-2 Taylor expansion
   (9.31), feeding the torus critical-point exercise (9.12).
4. **Stage I block 5 addendum: change of variables, proof route and
   applications.** The primitive-mapping factorisation (10.3-10.4) and
   the polar/Gaussian/beta/Gamma computations (10.9-10.13).
5. **3E block 1 addendum: square and cube chains.** The J^2/J^3
   tilings (10.17-10.20) as concrete practice for the boundary
   operator; small effort.
6. **3D block 2 addition: the Möbius band.** Parametrise it, show the
   orientation convention fails, connect to ∂Φ ≠ boundary (10.32).
