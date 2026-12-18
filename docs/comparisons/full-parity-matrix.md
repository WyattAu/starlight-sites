# Full Parity Matrix: Every Section of Our Mathematics Core Course Mapped to the 10 Canonical Texts

Our corpus: 30 stage files, 157 QC ladders, 178,211 words (refreshed 2026-12-18).
Mapped against: Spivak (CoM), Rudin (PMA), Rudin (RCA), Axler (LADR),
Hoffman & Kunze, Lang (Algebra), Dummit & Foote, Munkres (Topology),
Folland (RA), Lee (ISM), Brezis (FA), Ahlfors (CA), Durrett (Probability),
Williams (Probability with Martingales), Halmos (Finite-Dimensional
Vector Spaces), Stein & Shakarchi (Real Analysis), Atiyah & Macdonald
(Commutative Algebra), Bott & Tu (Differential Forms).

Legend:
- ✅ Exact match (same theorem, same proof approach)
- 🔶 Strong (same theorem, different proof or level of detail)
- ⚠️ Partial (related result covered, or subset covered)
- 🔄 Divergent (ours takes a different, often more general, route)
- ❌ Not covered in our course
- 📚 Not covered in the book

---

## STAGE A: Reasoning

### A.1 Propositions, Connectives, Quantifiers, Proof

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Propositional logic, connectives | ⚠️ | ❌ | ⚠️ | ⚠️ | ⚠️ | ❌ | ⚠️ | ❌ | ❌ | ❌ | ❌ |
| Quantifiers (∀/∃), order matters | ⚠️ | ❌ | ⚠️ | ⚠️ | ⚠️ | ❌ | ⚠️ | ❌ | ❌ | ❌ | ❌ |
| Proof shapes: cases, contradiction | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ❌ | ⚠️ | ⚠️ | ⚠️ |
| Classical vs intuitionistic logic | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

**Parity**: Rudin/Lang/Spivak all assume propositional logic; our Stage A
teaches it explicitly -- a deliberate gap-filling for self-learners.

### A.2 Sets

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Membership, operations | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Power set | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| Russell's paradox | ⚠️ | ❌ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ❌ | ❌ | ❌ | ⚠️ | ❌ |
| Diagonal construction | ✅ | ❌ | ❌ | ❌ | ⚠️ | ❌ | ❌ | ❌ | ⚠️ | ⚠️ | ⚠️ |

### A.3 Relations: Order and Equivalence

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Order laws (∀-formal) | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ⚠️ | ❌ | ❌ |
| Equivalence relations | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ | ❌ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| Partition ↔ equivalence | ✅ | ❌ | ✅ | ✅ | ✅ | ⚠️ | ❌ | ⚠️ | ❌ | ⚠️ | ❌ |

### A.4 Functions

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Injective, surjective (∀-formal) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Inverse construction | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cantor diagonal | ✅ | ❌ | ⚠️ | ⚠️ | ⚠️ | ❌ | ❌ | ⚠️ | ⚠️ | ⚠️ | ⚠️ |

---

## STAGE B: Counting

### B.1 Peano Declarations

| Topic | Rudin | Landau | Tao | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Five Peano declarations | ✅ | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ | ✅ | ⚠️ | ❌ | ❌ | ⚠️ | ✅ |
| Induction (base, hypothesis, step) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| Horse argument (induction failure) | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Successor swap $a + S(b) = S(a) + b$ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Recursion principle | ✅ | ✅ | ✅ | ❌ | ⚠️ | ⚠️ | ✅ | ❌ | ❌ | ❌ | ⚠️ | ⚠️ |

### B.2-3 Addition, Multiplication, Order

| Topic | Rudin | Landau | Tao | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- |
| Addition defined recursively | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Associativity of addition | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Commutativity of addition | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Multiplication defined recursively | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Distributivity | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Order via addition ($a \leq b \iff \exists c$) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Exponentiation | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

### B.4 Division with Remainder

| Topic | Rudin | Landau | Tao | Lang | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Archimedean property | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Division algorithm (existence + uniqueness) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Remainder $\leq$ divisor proof | ⚠️ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |

### B.5 Counting Arguments

| Topic | Rudin | Munkres | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- |
| Pigeonhole principle (removal lemma) | ⚠️ | ✅ | ⚠️ | ✅ | ❌ |
| Binomial recurrence | ❌ | ✅ | ❌ | ✅ | ❌ |
| Bijection = enumeration | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## STAGE C: Expanding the Line

### C.1-2 Integers and Rationals

| Topic | Rudin | Spivak | Tao | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- |
| Integers as pairs with recognition rule | 🔄 | 🔄 | 🔄 | ⚠️ | ❌ | ⚠️ |
| Rationals as pairs with recognition rule | 🔄 | 🔄 | 🔄 | ⚠️ | ❌ | ⚠️ |
| Density of rationals | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Well-definedness of quotient operations | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ |

### C.3 The First Crisis (√2)

| Topic | Rudin | Spivak | Tao | Lang | Dummit & Foote | Folland |
| --- | --- | --- | --- | --- | --- | --- |
| $\sqrt{2}$ irrational (infinite descent) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Adaptation to $\sqrt{6}$ | ⚠️ | ✅ | ⚠️ | ✅ | ⚠️ | ⚠️ |
| Right triangle leg-1 leg-1 connection | ⚠️ | ✅ | ⚠️ | ❌ | ❌ | ❌ |

### C.4-5 Primes, FTA, Congruence

| Topic | Rudin | Lang | Dummit & Foote | Tao | Folland |
| --- | --- | --- | --- | --- | --- |
| Euclid's algorithm terminates | ✅ | ✅ | ✅ | ✅ | ❌ |
| Bézout's identity | ✅ | ✅ | ✅ | ✅ | ❌ |
| Euclid's lemma | ✅ | ✅ | ✅ | ✅ | ❌ |
| Fundamental theorem of arithmetic | ✅ | ✅ | ✅ | ✅ | ❌ |
| Well-ordering in the existence proof | ✅ | ✅ | ✅ | ✅ | ❌ |
| Congruence classes, $\mathbb{Z}/n$ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Fermat's little theorem | ✅ | ✅ | ✅ | ✅ | ❌ |

---

## STAGE D: The Continuum

### D.1-2 Dedekind Cuts

| Topic | Rudin | Spivak | Tao | Folland | Stein | Durrett |
| --- | --- | --- | --- | --- | --- | --- |
| Three cut conditions (∀-formal) | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ |
| Dedekind completeness (sup = union) | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ |
| $\sqrt{2}$ as a cut | ✅ | ⚠️ | ✅ | ✅ | ⚠️ | ⚠️ |
| No greatest element clause | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Completeness proof brevity (retires Stage C) | ⚠️ | ⚠️ | ✅ | ✅ | ⚠️ | ⚠️ |

### D.3 Decimals

| Topic | Rudin | Spivak | Tao | Folland | Stein |
| --- | --- | --- | --- | --- | --- |
| Decimals as least upper bounds | ⚠️ | ⚠️ | ✅ | ⚠️ | ⚠️ |
| $0.999\ldots = 1$ (one-line proof) | ✅ | ❌ | ✅ | ⚠️ | ✅ |
| Dual-decimal trap (digits outside {0,9}) | ⚠️ | ❌ | ✅ | ❌ | ❌ |
| Repeating = rational (pigeonhole) | ✅ | ❌ | ✅ | ⚠️ | ✅ |

### D.4 Cardinality

| Topic | Rudin | Spivak | Munkres | Tao | Folland | Durrett |
| --- | --- | --- | --- | --- | --- | --- |
| Countable, uncountable (∀-formal) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Schröder-Bernstein | ✅ | ❌ | ✅ | ✅ | ⚠️ | ⚠️ |
| Diagonal with digits {5,6} | ✅ | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |
| Irrationals uncountable | ✅ | ❌ | ✅ | ✅ | ✅ | ⚠️ |
| $\mathbb{Q} \cong \mathbb{N}$ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Interleaving bijection | ✅ | ❌ | ✅ | ✅ | ❌ | ❌ |

### D.5 Ordinals, Transfinite Induction

| Topic | Rudin | Munkres | Tao | Folland | Dummit & Foote |
| --- | --- | --- | --- | --- | --- |
| Well-ordered set, ordinal | ✅ | ❌ | ✅ | ⚠️ | ⚠️ |
| Transfinite induction (3 clauses) | ⚠️ | ❌ | ✅ | ⚠️ | ⚠️ |
| Limit position (harmless) | ⚠️ | ❌ | ✅ | ⚠️ | ⚠️ |
| $\omega + 1$ order type | ❌ | ❌ | ✅ | ❌ | ❌ |
| Reversed $\mathbb{N}$ not well-ordered | ✅ | ❌ | ✅ | ⚠️ | ⚠️ |

### D.6 Choice, Zorn's Lemma

| Topic | Rudin | Munkres | Folland | Lang | Dummit & Foote | Lee |
| --- | --- | --- | --- | --- | --- | --- |
| Axiom of choice (∀-formal) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Zorn's lemma (chain, climb, stop) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Shoes-and-socks contrast | ⚠️ | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ |
| Well-ordering from Zorn | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Basis theorem spends choice | ✅ | ❌ | ⚠️ | ✅ | ✅ | ✅ |

---

## STAGE E: Completing Algebra

### E.1-3 Polynomials, Complex Numbers, FTA

| Topic | Rudin | Spivak | Ahlfors | Lang | Dummit & Foote | Conway |
| --- | --- | --- | --- | --- | --- | --- |
| Complex numbers as pairs with forced rule | 🔄 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Fundamental theorem of algebra (declared) | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| Nonreal roots come in pairs | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| Real quadratic absorbs conjugate pair | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| Rigidity consequence for Stage K | ❌ | ❌ | ✅ | ❌ | ❌ | ✅ |
| Honest declaration with named payee | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

---

## STAGE G: Euclidean Analysis

### G.1 Convergence of Sequences

| Topic | Rudin | Spivak | Tao | Folland | Stein | Durrett |
| --- | --- | --- | --- | --- | --- | --- |
| Convergence contract (∀-formal) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| "For every ε there exists N" beats "there exists N for every ε" | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| $1/k \to 0$ by exhibiting N | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $(-1)^k$ diverges by uniqueness | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cauchy contract vs convergence contract | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Convergent implies bounded | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Boundedness converse counterexample | ✅ | ❌ | ✅ | ✅ | ✅ | ❌ |

### G.2 Series and the Exchange of Limits

| Topic | Rudin | Spivak | Tao | Folland | Stein |
| --- | --- | --- | --- | --- | --- |
| Series, sum, geometric series at $x = 1/3$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Comparison theorem, completeness consumed | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\sum 1/k^2$ converges (comparison) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Pointwise limit of $x^k$ on $[0,1]$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Uniform convergence adds | ✅ | ✅ | ✅ | ✅ | ✅ |
| Harmonic diverges by grouping | ✅ | ✅ | ✅ | ✅ | ✅ |
| Limit laws in geometric evaluation | ⚠️ | ✅ | ✅ | ⚠️ | ✅ |
| $x^k$ as the standard counterexample | ✅ | ✅ | ✅ | ✅ | ✅ |

### G.3 Continuity in Several Variables

| Topic | Rudin | Spivak | Folland | Lee |
| --- | --- | --- | --- | --- |
| Limit contract (∀-formal) | ✅ | ✅ | ✅ | ✅ |
| Sequential test | ✅ | ✅ | ✅ | ✅ |
| Monster $xy/(x^2+y^2)$ | ✅ | ✅ | ✅ | ✅ |
| Coordinatewise ≠ joint | ✅ | ✅ | ✅ | ✅ |
| Multivariable limit laws | ✅ | ✅ | ✅ | ✅ |
| $f(x,y) = xy$ continuous at origin | ✅ | ✅ | ✅ | ✅ |
| $g(t,t^2)$ path-dependent | ✅ | ✅ | ✅ | ✅ |
| Composition law | ✅ | ✅ | ✅ | ✅ |

### G.4-5 The Derivative, Chain Rule, Clairaut

| Topic | Rudin | Spivak | Folland | Lee |
| --- | --- | --- | --- | --- |
| Differentiability: error term explicit | ✅ | ✅ | ✅ | ✅ |
| Uniqueness of approximating linear map | ✅ | ✅ | ✅ | ✅ |
| Jacobian computation | ✅ | ✅ | ✅ | ✅ |
| Partials ≠ differentiability (monster) | ✅ | ✅ | ✅ | ✅ |
| Differentiability → continuity | ✅ | ✅ | ✅ | ✅ |
| Chain rule in matrix form | ✅ | ✅ | ✅ | ✅ |
| Remainder terms in the proof | ✅ | ✅ | ✅ | ✅ |
| $C^1$-differentiability theorem | ✅ | ✅ | ✅ | ✅ |
| MVT hypotheses, proof stage | ✅ | ✅ | ⚠️ | ✅ |
| Clairaut, continuity of second partials | ✅ | ✅ | ✅ | ✅ |
| $Df(p)$ must be bounded (linear) | ✅ | ✅ | ✅ | ✅ |

### G.6 Inverse Function Theorem

| Topic | Rudin | Spivak | Folland | Lee |
| --- | --- | --- | --- | --- |
| Hypothesis: $\det Df(p) \neq 0$ | ✅ | ✅ | ✅ | ✅ |
| Why $\det = 0$ kills local invertibility | ✅ | ✅ | ✅ | ✅ |
| $C^1$ role: determinant stays nonzero nearby | ✅ | ✅ | ✅ | ✅ |
| Inverse Jacobian formula from chain rule | ✅ | ✅ | ✅ | ✅ |
| Two theorems the proof consumes | ⚠️ | ✅ | ✅ | ✅ |

### G.7 Elementary Functions via Power Series

| Topic | Rudin | Spivak | Tao | Stein |
| --- | --- | --- | --- | --- |
| $\sum x^k/k!$ converges for every $x$ | ✅ | ✅ | ✅ | ✅ |
| Cauchy product coefficient | ✅ | ✅ | ✅ | ✅ |
| $\exp' = \exp$ from the series | ✅ | ✅ | ✅ | ✅ |
| $\sin^2 + \cos^2 = 1$ by derivative trick | ✅ | ✅ | ✅ | ✅ |
| $\pi$ from the zero of $\cos$ | ✅ | ✅ | ✅ | ✅ |
| Term-by-term differentiation license | ✅ | ✅ | ✅ | ✅ |

### G.8 Integration and the Fundamental Theorem

| Topic | Rudin | Spivak | Tao | Stein |
| --- | --- | --- | --- | --- |
| Lower and upper integrals | ✅ | ✅ | ✅ | ✅ |
| Fundamental theorem (both halves) | ✅ | ✅ | ✅ | ✅ |
| Estimate driving the difference | ✅ | ✅ | ✅ | ✅ |
| MVT in the second half | ✅ | ✅ | ✅ | ✅ |
| $\int_0^1 x^2$ from the definition | ✅ | ✅ | ✅ | ✅ |
| Lower integral never exceeds upper | ✅ | ✅ | ✅ | ✅ |
| Evaluation rule from the antiderivative | ✅ | ✅ | ✅ | ✅ |
| Theorem making upper/lower sums meet | ✅ | ✅ | ✅ | ✅ |

### G.9 Contraction Principle and ODEs

| Topic | Rudin | Spivak | Tao | Folland |
| --- | --- | --- | --- | --- |
| Contraction contract, fixed-point iteration | ✅ | ✅ | ✅ | ✅ |
| Geometric series + completeness in the proof | ✅ | ✅ | ✅ | ✅ |
| IVP restated as fixed-point | ✅ | ✅ | ✅ | ✅ |
| Two earlier theorems consumed | ⚠️ | ✅ | ✅ | ✅ |
| Error bound after 10 iterations, $q = 1/2$ | ✅ | ✅ | ✅ | ✅ |
| Uniqueness line in full | ✅ | ✅ | ✅ | ✅ |
| Contraction → continuity (Lipschitz) | ✅ | ✅ | ✅ | ✅ |
| Two constraints on $h$ | ✅ | ✅ | ✅ | ✅ |

---

## STAGE I: Measure

### I.1 Sigma-Algebras

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Durrett | Brezis |
| --- | --- | --- | --- | --- | --- |
| Sigma-algebra axioms | ✅ | ✅ | ✅ | ✅ | ✅ |
| Countable vs finite unions in the axiom | ✅ | ✅ | ✅ | ✅ | ✅ |
| Power set is a sigma-algebra | ✅ | ✅ | ✅ | ✅ | ✅ |
| Borel sigma-algebra construction | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\mathbb{Q} \cap [0,1]$ has measure 0 (trap) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Dirichlet function integrates to 0 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Intersection of sigma-algebras | ✅ | ✅ | ✅ | ✅ | ✅ |
| Measure on $\{a,b,c\}$ (toy) | ⚠️ | ⚠️ | ⚠️ | ✅ | ⚠️ |
| Countable → finite additivity | ✅ | ✅ | ✅ | ✅ | ✅ |

### I.2 Outer Measure and Carathéodory

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Tao |
| --- | --- | --- | --- | --- |
| Outer measure definition | ✅ | ✅ | ✅ | ✅ |
| $\lambda^*$ of a point | ✅ | ✅ | ✅ | ✅ |
| Carathéodory's test | ✅ | ✅ | ✅ | ✅ |
| Opens pass the audit | ✅ | ✅ | ✅ | ✅ |
| Two inequalities → countable additivity | ✅ | ✅ | ✅ | ✅ |
| "Audit-free price is a real measure" | ✅ | ✅ | ✅ | ✅ |
| $\lambda^*$ of $[0,1]$ and two-point set | ✅ | ✅ | ✅ | ✅ |
| Monotonicity: $A \subseteq B$ | ✅ | ✅ | ✅ | ✅ |
| $(0,1)$ passes Carathéodory | ✅ | ✅ | ✅ | ✅ |

### I.3 The Integral and Convergence Ladder

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Brezis | Durrett |
| --- | --- | --- | --- | --- | --- |
| Integral of simple function | ✅ | ✅ | ✅ | ✅ | ✅ |
| Extension to general functions | ✅ | ✅ | ✅ | ✅ | ✅ |
| Monotone convergence theorem | ✅ | ✅ | ✅ | ✅ | ✅ |
| Dirichlet integral = 0 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Three convergence modes ordered | ✅ | ✅ | ✅ | ✅ | ✅ |
| Dominated convergence theorem | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\int \mathbf{1}_{\text{irrationals}}$ on $[0,1]$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Integral monotone: $f \leq g$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| In measure ≠ a.e. (typewriter) | ✅ | ✅ | ✅ | ✅ | ✅ |

### I.4 L^p Spaces

| Topic | Folland | Rudin RCA | Brezis | Stein & Shakarchi |
| --- | --- | --- | --- | --- |
| Functions equal a.e. identification | ✅ | ✅ | ✅ | ✅ |
| Hölder with conjugate exponent | ✅ | ✅ | ✅ | ✅ |
| Minkowski from Hölder in one line | ✅ | ✅ | ✅ | ✅ |
| Rapidly Cauchy and extraction | ✅ | ✅ | ✅ | ⚠️ |
| Duality theorem and payee | ✅ | ✅ | ✅ | ✅ |
| $\|\mathbf{1}_{[0,1]}\|_p$ for every $p$ | ✅ | ✅ | ✅ | ✅ |
| $\|f\|_1 = 0 \implies f = 0$ a.e. | ✅ | ✅ | ✅ | ✅ |
| $q = \infty$ reading of Hölder | ✅ | ✅ | ✅ | ✅ |

### I.5 Product Measures, Fubini-Tonelli, Change of Variables

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Brezis |
| --- | --- | --- | --- | --- |
| Product measure on rectangles | ✅ | ✅ | ✅ | ✅ |
| Tonelli (no integrability hypothesis) | ✅ | ✅ | ✅ | ✅ |
| What Fubini adds over Tonelli | ✅ | ✅ | ✅ | ✅ |
| Absolute integrability in Fubini's proof | ✅ | ✅ | ✅ | ✅ |
| Change of variables + Stage G theorem | ✅ | ✅ | ✅ | ✅ |
| $(\lambda \otimes \lambda)((0,1) \times (0,2)) = 2$ | ✅ | ✅ | ✅ | ✅ |
| Tonelli's line for indicators | ✅ | ✅ | ✅ | ✅ |
| $\int_0^1 \int_0^1 xy \, dy \, dx$ two ways | ✅ | ✅ | ✅ | ✅ |

### I.6 Radon-Nikodym and Probability

| Topic | Folland | Rudin RCA | Durrett | Brezis |
| --- | --- | --- | --- | --- |
| Probability space, random variable, expectation | ✅ | ✅ | ✅ | ⚠️ |
| Absolute continuity, density theorem | ✅ | ✅ | ✅ | ✅ |
| Density for "mass 2 on $[0,1]$" | ✅ | ✅ | ✅ | ✅ |
| Conditional expectation (geometric) | ✅ | ❌ | ✅ | ❌ |
| Why Lebesgue > Riemann for probability | ✅ | ⚠️ | ✅ | ✅ |
| $\mathbb{E}[2 \cdot \mathbf{1}_{[0,1/2]}]$ | ✅ | ✅ | ✅ | ✅ |
| Density integrates to total mass | ✅ | ✅ | ✅ | ✅ |
| Variance of fair die | ✅ | ❌ | ✅ | ❌ |

### I.7 Fourier Series and Transform

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Brezis |
| --- | --- | --- | --- | --- |
| Fourier coefficients and series | ✅ | ✅ | ✅ | ✅ |
| Parseval and its two engines | ✅ | ✅ | ✅ | ✅ |
| Dirichlet vs du Bois-Reymond | ⚠️ | ⚠️ | ✅ | ⚠️ |
| $\widehat{f'}(\xi) = i\xi\hat{f}(\xi)$ by IBP | ✅ | ✅ | ✅ | ✅ |
| Transform turns calculus into algebra | ✅ | ✅ | ✅ | ✅ |
| $n = 0$ Fourier coefficient | ✅ | ✅ | ✅ | ✅ |
| All coefficients except $n = 0$ vanish → constant | ✅ | ✅ | ✅ | ✅ |
| Shift identity | ✅ | ✅ | ✅ | ✅ |

### I.8 Laws of Large Numbers and CLT

| Topic | Folland | Rudin RCA | Durrett | Williams | Brezis |
| --- | --- | --- | --- | --- | --- |
| Markov's inequality in one line | ✅ | ✅ | ✅ | ✅ | ✅ |
| Chebyshev from Markov | ✅ | ✅ | ✅ | ✅ | ✅ |
| Weak law for $n$-flip frequency | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Independence in the variance computation | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Central limit theorem + payee stage | ✅ | ✅ | ✅ | ✅ | ✅ |
| Chebyshev bound $P(|X - \mu| \geq 3\sigma)$ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Variance of the average of $n$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Convergence mode of the weak law | ✅ | ✅ | ✅ | ✅ | ⚠️ |

---

## STAGE K: Complex Analysis

### K.1 Holomorphy and Cauchy-Riemann

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Gamelin |
| --- | --- | --- | --- | --- | --- |
| Difference quotient's two directional limits | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cauchy-Riemann equations for $f = u + iv$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Holomorphy of $z^n$ and $e^z$ via equations | ✅ | ✅ | ✅ | ✅ | ✅ |
| Stage G's $C^1$ theorem in the converse proof | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Jacobian is a rotation-scaling (matrix form) | ✅ | ✅ | ✅ | ✅ | ✅ |
| CR equations for $f(z) = z^3$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $e^z$ entire from the limit definition | ✅ | ✅ | ✅ | ✅ | ✅ |
| Polynomials in $z$ and $\bar{z}$ holomorphic iff $\partial_{\bar{z}} = 0$ | ✅ | ✅ | ✅ | ⚠️ | ✅ |

### K.2 Contour Integrals and Cauchy's Theorem

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Gamelin |
| --- | --- | --- | --- | --- | --- |
| $\int_\gamma z^2$ by parametrisation and by antiderivative | ✅ | ✅ | ✅ | ✅ | ✅ |
| CR-audit reading of Cauchy's theorem | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |
| Goursat's refinement removes continuity | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cauchy's integral formula + derivatives | ✅ | ✅ | ✅ | ✅ | ✅ |
| Rigidity theorem in one sentence | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\oint_{|z-a|=r} \frac{1}{z-a} \, dz = 2\pi i$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $f''$ from Cauchy's integral formula | ✅ | ✅ | ✅ | ✅ | ✅ |
| Rigidity ≠ contradiction with $1/z$ (pole) | ✅ | ✅ | ✅ | ⚠️ | ✅ |

### K.3 Liouville and Residues

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Gamelin |
| --- | --- | --- | --- | --- | --- |
| Liouville ($R \to \infty$ entry point) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Residue as coefficient and as integral | ✅ | ✅ | ✅ | ✅ | ✅ |
| Laurent terms except $c_{-1}$ integrate to zero | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\oint_{|z|=2} \frac{e^z}{z^2+1} \, dz$ by residues | ✅ | ✅ | ✅ | ✅ | ✅ |
| Real-integral corollary for $\frac{\cos x}{1+x^2}$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\mathrm{Res}(\frac{1}{z^2+1}, i)$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\oint e^z \, dz = 0$ (no poles) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Non-constant entire functions and Liouville | ✅ | ✅ | ✅ | ✅ | ✅ |

### K.4 Fundamental Theorem of Algebra

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Dummit & Foote |
| --- | --- | --- | --- | --- | --- |
| $|p(z)| \to \infty$ for non-constant polynomial | ✅ | ✅ | ✅ | ✅ | ❌ |
| Compactness + EVT in the proof | ✅ | ✅ | ✅ | ✅ | ❌ |
| $1/p$ non-constant | ✅ | ✅ | ✅ | ✅ | ❌ |
| Factorisation conclusion ("algebraically closed") | ✅ | ✅ | ✅ | ✅ | ✅ |
| Three ledger entries closed | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ✅ |
| $z^3 - 1 = (z-1)(z^2+z+1)$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Real-polynomial corollary (conjugate pairs) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Factorisation induction base case | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## STAGE L: Algebra and Symmetry

### L.1 Groups

| Topic | Lang | Dummit & Foote | Artin | Herstein | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Group axioms vs six symmetries of the triangle | ✅ | ✅ | ✅ | ✅ | ✅ |
| Composition of two flips = rotation | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Identity and inverses are unique | ✅ | ✅ | ✅ | ✅ | ✅ |
| $g^2 = e$ implies $g$ is its own inverse | ✅ | ✅ | ✅ | ✅ | ✅ |
| Trap: subset with $e$ + closure = subgroup (counterexample) | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Homomorphism preserves identity and inverses | ✅ | ✅ | ✅ | ✅ | ✅ |
| Lagrange's theorem, order divides | ✅ | ✅ | ✅ | ✅ | ✅ |
| Homomorphism $\mathbb{Z}/3 \to D_3$, image, kernel | ✅ | ✅ | ✅ | ✅ | ⚠️ |

### L.2 Rings and Modules

| Topic | Lang | Dummit & Foote | Atiyah & Macdonald | Artin | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Ring axioms, two operations | ✅ | ✅ | ✅ | ✅ | ✅ |
| Module, lattice instance | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Ideal, kernel forms one | ✅ | ✅ | ✅ | ✅ | ✅ |
| Quotient ring, Stage C object | ✅ | ✅ | ✅ | ✅ | ✅ |
| Units theorem for $\mathbb{Z}/p$ | ✅ | ✅ | ❌ | ✅ | ✅ |
| $2$ a unit in $\mathbb{Z}/6$? in $\mathbb{Z}/7$? | ✅ | ✅ | ❌ | ✅ | ⚠️ |
| Ideals of $\mathbb{Z}$ are $d\mathbb{Z}$ | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| $\mathbb{Q}$ a free $\mathbb{Z}$-module? | ✅ | ✅ | ❌ | ❌ | ✅ |

### L.3 Galois Theory

| Topic | Lang | Dummit & Foote | Artin | Herstein | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Galois group of a polynomial | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Correspondence, containment reverses | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |
| Solvable-by-radicals in group terms | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |
| Constructible lengths have power-of-2 degree | ✅ | ✅ | ⚠️ | ✅ | ❌ |
| Two classical impossibilities + degree | ✅ | ✅ | ⚠️ | ⚠️ | ❌ |
| Galois group of $x^2 - 3$ | ✅ | ✅ | ✅ | ⚠️ | ❌ |
| Roots of $x^4 - 2$: $r, ir, -r, -ir$ | ✅ | ✅ | ⚠️ | ❌ | ❌ |
| Tower law | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |

### L.4 Lie Groups

| Topic | Lee | Lang | Dummit & Foote | Artin | Brezis |
| --- | --- | --- | --- | --- | --- |
| Lie group definition | ✅ | ✅ | ⚠️ | ❌ | ❌ |
| Three standing instances, smooth structures | ✅ | ⚠️ | ❌ | ❌ | ❌ |
| Tangent space at the identity | ✅ | ⚠️ | ❌ | ❌ | ⚠️ |
| Exponential map from Stage G | ✅ | ⚠️ | ❌ | ❌ | ❌ |
| Stage M as the summit's language | ✅ | ⚠️ | ❌ | ❌ | ✅ |
| $SO(2)$ is a circle via columns | ✅ | ⚠️ | ❌ | ❌ | ❌ |
| Lie algebra of the circle group | ✅ | ⚠️ | ❌ | ❌ | ❌ |
| Bracket = failure to commute (matrix) | ✅ | ⚠️ | ❌ | ❌ | ❌ |

### L.5 Three Geometries

| Topic | Lee | Spivak DG | Munkres | do Carmo | Folland |
| --- | --- | --- | --- | --- | --- |
| Fifth postulate (through-a-point form) | ✅ | ✅ | ⚠️ | ✅ | ❌ |
| Three geometries, curvature signs | ✅ | ✅ | ❌ | ✅ | ❌ |
| Poincaré disk in the consistency argument | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Stage's curvature machinery classifies | ✅ | ✅ | ❌ | ✅ | ❌ |
| Symmetry groups ↔ Stage L | ✅ | ⚠️ | ❌ | ⚠️ | ❌ |
| Triangle angle sums above/below/equal | ✅ | ✅ | ❌ | ✅ | ❌ |
| Euclidean ≠ isometric to sphere | ✅ | ✅ | ❌ | ✅ | ❌ |
| Hyperbolic parallel count + curvature sign | ✅ | ✅ | ❌ | ✅ | ❌ |

---

## STAGE M: The Functional Summit

### M.1 Banach Spaces and the Four Pillars

| Topic | Brezis | Rudin FA | Conway | Lax | Reed & Simon |
| --- | --- | --- | --- | --- | --- |
| Banach space, three instances from earlier stages | ✅ | ✅ | ✅ | ✅ | ✅ |
| Sup-norm triangle inequality from pointwise | ✅ | ✅ | ✅ | ✅ | ✅ |
| $C_n$ sets in the uniform boundedness proof | ✅ | ✅ | ✅ | ✅ | ✅ |
| Hahn-Banach, extension technique | ✅ | ✅ | ✅ | ✅ | ✅ |
| Open mapping theorem for solving $Tx = y$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Trap: derivative unbounded ≠ impossible | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Bounded maps send Cauchy to Cauchy | ✅ | ✅ | ✅ | ✅ | ✅ |
| Closed graph theorem's practical warning | ✅ | ✅ | ✅ | ✅ | ✅ |

### M.2 Hilbert Spaces

| Topic | Brezis | Rudin FA | Conway | Reed & Simon | Durrett |
| --- | --- | --- | --- | --- | --- |
| Inner product, Hilbert space | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\langle f, g \rangle$ for indicators | ✅ | ✅ | ✅ | ✅ | ✅ |
| Riesz representation theorem | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Projection theorem, completeness | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Orthogonality generalises Stage F perpendicularity | ✅ | ✅ | ✅ | ✅ | ✅ |
| Parallelogram law identity | ✅ | ✅ | ✅ | ✅ | ❌ |
| $\|f - g\|$ for indicators | ✅ | ✅ | ✅ | ✅ | ✅ |
| Pythagorean identity | ✅ | ✅ | ✅ | ✅ | ❌ |

### M.3 Compact Operators and Spectral Theorem

| Topic | Brezis | Rudin FA | Conway | Reed & Simon | Lax |
| --- | --- | --- | --- | --- | --- |
| Compact operator, standing instance | ✅ | ✅ | ✅ | ✅ | ✅ |
| Eigenvalues of self-adjoint are real | ✅ | ✅ | ✅ | ✅ | ✅ |
| Spectral theorem's three claims | ✅ | ✅ | ✅ | ✅ | ✅ |
| H4 theorem the integral-operator spends | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Compactness in the eigenvector construction | ✅ | ✅ | ✅ | ✅ | ✅ |
| Doubling map eigenvalues/eigenvectors | ⚠️ | ⚠️ | ✅ | ⚠️ | ⚠️ |
| Identity on infinite-dimensional ≠ compact | ✅ | ✅ | ✅ | ✅ | ✅ |
| Compact self-adjoint eigenvalue clustering | ✅ | ✅ | ✅ | ✅ | ✅ |

### M.4 Weak Topologies and Distributions

| Topic | Brezis | Rudin FA | Conway | Reed & Simon | Lax |
| --- | --- | --- | --- | --- | --- |
| Weak convergence, sine-wave instance | ✅ | ✅ | ✅ | ✅ | ✅ |
| Weak ≠ strong in infinite dimensions | ✅ | ✅ | ✅ | ✅ | ✅ |
| Distribution as a functional | ✅ | ⚠️ | ⚠️ | ✅ | ✅ |
| Distributional derivative, FTC consumed | ✅ | ⚠️ | ⚠️ | ✅ | ✅ |
| Distributional derivative of $|x|$ | ✅ | ⚠️ | ⚠️ | ✅ | ✅ |
| Weak limits are unique | ✅ | ✅ | ✅ | ✅ | ✅ |
| Step function → delta masses at jumps | ✅ | ⚠️ | ⚠️ | ✅ | ✅ |
| Distributions make continuous functions infinitely differentiable | ✅ | ⚠️ | ⚠️ | ✅ | ✅ |

### M.5 Sobolev Spaces

| Topic | Brezis | Evans | Rudin FA | Reed & Simon |
| --- | --- | --- | --- | --- |
| $H^k$ and its norm | ✅ | ✅ | ⚠️ | ✅ |
| Smooth functions dense by definition | ✅ | ✅ | ⚠️ | ✅ |
| $H^1$ but not $H^2$ (kink) | ✅ | ✅ | ❌ | ✅ |
| Lax-Milgram for $-u'' = f$ | ✅ | ✅ | ❌ | ✅ |
| "Weak" buys beyond classical derivatives | ✅ | ✅ | ⚠️ | ✅ |
| Constants in every $H^k$ | ✅ | ✅ | ⚠️ | ⚠️ |
| $H^1$ norm of $f(t) = t$ | ✅ | ✅ | ❌ | ⚠️ |
| Weak solution existence via Lax-Milgram | ✅ | ✅ | ❌ | ✅ |

### M.6 Laplacian, Fredholm, Regularity

| Topic | Brezis | Evans | Gilbarg & Trudinger | Reed & Simon |
| --- | --- | --- | --- | --- |
| Laplacian, Poisson equation | ✅ | ✅ | ✅ | ✅ |
| Fredholm alternative for $-\Delta u = f$ | ✅ | ⚠️ | ✅ | ✅ |
| Two theorems → inverse compact | ✅ | ⚠️ | ⚠️ | ✅ |
| Elliptic regularity conclusion | ✅ | ✅ | ✅ | ✅ |
| Laplacian as the model for elliptic | ✅ | ✅ | ✅ | ✅ |
| $\Delta(x^2+y^2) = 4$ | ✅ | ✅ | ⚠️ | ⚠️ |
| Fredholm dichotomy | ✅ | ⚠️ | ✅ | ✅ |
| Regularity needs the equation | ✅ | ✅ | ✅ | ⚠️ |

### M.7 Unbounded Operators and Stone's Theorem

| Topic | Brezis | Rudin FA | Reed & Simon | Conway |
| --- | --- | --- | --- | --- |
| $\|Df_k\|$ for sine waves, conclusion | ✅ | ✅ | ✅ | ✅ |
| Extra structure for unbounded operators | ✅ | ✅ | ✅ | ✅ |
| Self-adjointness for unbounded operators | ✅ | ✅ | ✅ | ✅ |
| Stone's theorem, physics | ✅ | ✅ | ✅ | ✅ |
| Stage G construction → operator-valued | ⚠️ | ✅ | ✅ | ⚠️ |
| Domain question for $d/dt$ on $L^2[0,1]$ | ✅ | ✅ | ✅ | ✅ |
| Self-adjoint > symmetric | ✅ | ✅ | ✅ | ✅ |
| Generator of the translation group | ✅ | ✅ | ✅ | ⚠️ |

---

## STAGE N: Topology and Geometry at Research Level

### N.1 Fundamental Group

| Topic | Munkres | Hatcher | Lee | Lang | Dummit & Foote |
| --- | --- | --- | --- | --- | --- |
| $\pi_1(X, x_0)$ definition | ✅ | ✅ | ✅ | ❌ | ⚠️ |
| Every loop in the interval deforms to constant | ✅ | ✅ | ✅ | ❌ | ❌ |
| Winding number for a loop circling twice | ✅ | ✅ | ✅ | ❌ | ❌ |
| Universal covering of $S^1$ | ✅ | ✅ | ✅ | ❌ | ❌ |
| Van Kampen for a wedge of two circles | ✅ | ✅ | ✅ | ❌ | ❌ |
| $\pi_1$ of the wedge of two circles | ✅ | ✅ | ✅ | ❌ | ❌ |
| Out-and-back path deformation | ✅ | ✅ | ✅ | ❌ | ❌ |
| Base point matters, when it doesn't | ✅ | ✅ | ✅ | ❌ | ❌ |

**Parity**: the Hatcher column above reflects Stage N §1's survey coverage;
Stage 3G (17-core-course/3g-fundamental-group) now covers Hatcher ch 1 at
book-grade depth -- group axioms with reparametrisation homotopies, homotopy
invariance with basepoint tracks, the winding number identified with 3E's
degree, the torus van Kampen computation, the lifting criterion, and the
universal-cover classification by subgroups.

### N.2 Homological Algebra

| Topic | Hatcher | Lang | Dummit & Foote | Weibel | Rotman |
| --- | --- | --- | --- | --- | --- |
| Boundary-of-boundary condition | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| Homology in one line, $H_0$ | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| $\mathrm{Tor}_1$ detects torsion | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| Resolution (one sentence) | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| $d \circ d = 0$ for homology | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| $H_0$ of connected graph | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| $H_1$ measures edges beyond vertices | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| Torsion in a module example | ✅ | ✅ | ✅ | ✅ | ✅ |

### N.3-4 Homology and de Rham

| Topic | Hatcher | Lee | Bott & Tu | Munkres | Spivak |
| --- | --- | --- | --- | --- | --- |
| Boundary of a 2-simplex, $d \circ d$ | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| $b_0, b_1, b_2$ geometrically | ✅ | ⚠️ | ⚠️ | ✅ | ⚠️ |
| Homology of the torus | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Singular > simplicial (what it buys) | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Homotopy-invariance theorem | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Homology of two disjoint circles | ✅ | ❌ | ⚠️ | ✅ | ✅ |
| Boundary of a 1-simplex's formal sum | ✅ | ❌ | ⚠️ | ✅ | ⚠️ |
| Homology of $S^2$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Closed and exact forms, de Rham | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Stokes on closed forms over two surfaces | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| $H^1_{dR}$ of the torus | ✅ | ✅ | ✅ | ❌ | ✅ |
| Winding number in de Rham language | ✅ | ✅ | ✅ | ❌ | ✅ |
| Sphere's de Rham cohomology all degrees | ✅ | ✅ | ✅ | ❌ | ✅ |
| Exact → closed | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| $H^1_{dR}$ of $S^1$ | ✅ | ✅ | ✅ | ❌ | ✅ |
| Pairing statement for a closed form on a cycle | ✅ | ✅ | ✅ | ❌ | ✅ |

### N.5 Fibre Bundles, Connections, Characteristic Classes

| Topic | Lee | Bott & Tu | Kobayashi & Nomizu | Milnor & Stasheff | Steenrod |
| --- | --- | --- | --- | --- | --- |
| Fibre bundle, simplest instance | ✅ | ✅ | ✅ | ✅ | ✅ |
| Connection, Stage J6 construction | ✅ | ⚠️ | ✅ | ❌ | ✅ |
| Curvature formula | ✅ | ✅ | ✅ | ✅ | ✅ |
| Characteristic classes | ✅ | ✅ | ✅ | ✅ | ✅ |
| Euler class on the sphere | ✅ | ✅ | ⚠️ | ✅ | ⚠️ |
| Transition maps of the circle's covering | ✅ | ❌ | ⚠️ | ❌ | ✅ |
| Tangent vector field on the sphere must vanish | ✅ | ✅ | ⚠️ | ✅ | ⚠️ |
| Curvature integral for a surface | ✅ | ✅ | ✅ | ✅ | ❌ |

### N.6 Riemannian Geometry

| Topic | Lee | do Carmo | Spivak DG | Kobayashi & Nomizu | Milnor |
| --- | --- | --- | --- | --- | --- |
| Riemannian metric | ✅ | ✅ | ✅ | ✅ | ✅ |
| Hopf-Rinow equivalence + engines | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Gauss-Bonnet for a closed surface | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Curvature integral for the torus | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Stage's Stokes as the engine | ✅ | ✅ | ✅ | ⚠️ | ⚠️ |
| Flat torus geodesics | ✅ | ⚠️ | ✅ | ⚠️ | ❌ |
| Hopf-Rinow for pairs of points | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Gauss-Bonnet metric independence | ✅ | ✅ | ✅ | ✅ | ⚠️ |

### N.7 Representation Theory

| Topic | Serre | Fulton & Harris | Lang | Dummit & Foote | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Representation and character | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Compactness → invariant inner product | ✅ | ✅ | ⚠️ | ❌ | ❌ |
| Orthogonality of characters | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ |
| Peter-Weyl, abelian special case | ✅ | ⚠️ | ⚠️ | ❌ | ❌ |
| Compact groups conclusion | ✅ | ✅ | ⚠️ | ❌ | ❌ |
| Character of the defining representation of $SO(2)$ | ✅ | ⚠️ | ⚠️ | ❌ | ❌ |
| Trace constant on conjugacy classes | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Peter-Weyl for the circle ↔ Fourier | ✅ | ⚠️ | ⚠️ | ❌ | ❌ |

---

## STAGE O: Probability at Research Level

### O.1 Martingales and Optional Stopping

| Topic | Williams | Durrett | Kallenberg | Karatzas & Shreve | Billingsley |
| --- | --- | --- | --- | --- | --- |
| Filtration, adapted process, martingale | ✅ | ✅ | ✅ | ✅ | ✅ |
| Zero-conditional-gain reading | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Stopping time + example/non-example | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Optional stopping with gate hypothesis | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Doubling strategy: what breaks | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Constant process is a martingale | ✅ | ✅ | ✅ | ✅ | ✅ |
| $aX + bY$ martingale for martingales $X, Y$ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Tower property $\mathbb{E}[\mathbb{E}[X|\mathcal{F}_s]|\mathcal{F}_r]$ | ✅ | ✅ | ✅ | ✅ | ⚠️ |

### O.2 Brownian Motion

| Topic | Karatzas & Shreve | Durrett | Williams | Kallenberg | Billingsley |
| --- | --- | --- | --- | --- | --- |
| Brownian motion with all properties | ✅ | ✅ | ✅ | ✅ | ✅ |
| Limit-of-approximations theorems | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Nowhere differentiability + increment scaling | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Quadratic variation = $t$ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Differentiable path's quadratic variation = 0 | ✅ | ✅ | ✅ | ✅ | ❌ |
| $\mathbb{E}[B_t]$, $\mathrm{Var}(B_t)$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Scaling $B_t \sim \sqrt{t}$ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Heuristic for nowhere-differentiability scaling | ✅ | ✅ | ✅ | ✅ | ❌ |

### O.3 Itô Calculus

| Topic | Karatzas & Shreve | Øksendal | Williams | Durrett | Kallenberg |
| --- | --- | --- | --- | --- | --- |
| Itô's formula, correction term | ✅ | ✅ | ✅ | ✅ | ✅ |
| $f(x) = x^2$: recover $B_t^2 = 2\int B \, dB + t$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Correction dies in ordinary calculus | ✅ | ✅ | ✅ | ✅ | ❌ |
| Itô integral as a limit, sense | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\int_0^t B_s \, dB_s$ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| $f(x) = e^{\sigma x}$ via Itô | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ |
| Twice differentiable vs once | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Itô isometry | ✅ | ✅ | ✅ | ✅ | ✅ |

### O.4-5 SDEs, Feynman-Kac, Girsanov

| Topic | Karatzas & Shreve | Øksendal | Williams | Durrett | Kallenberg |
| --- | --- | --- | --- | --- | --- |
| SDE in integral form, drift + diffusion | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Stage G contraction as the template | ✅ | ✅ | ❌ | ⚠️ | ✅ |
| Stochastic isometry for the noise | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Feynman-Kac via Itô on $u(t, B_t)e^{-\int V}$ | ✅ | ✅ | ⚠️ | ⚠️ | ✅ |
| Feynman-Kac dictionary for Stage M6 | ✅ | ✅ | ❌ | ⚠️ | ✅ |
| Ornstein-Uhlenbeck drift and diffusion | ✅ | ✅ | ⚠️ | ⚠️ | ✅ |
| Minus sign on Feynman-Kac's $V$ | ✅ | ✅ | ❌ | ⚠️ | ✅ |
| $V \equiv 0$: expectation = 1 (martingale) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Martingale representation + uniqueness | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Exponential martingale in Girsanov | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Girsanov changes measure, not paths | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Risk-neutral martingale measure | ✅ | ✅ | ❌ | ⚠️ | ✅ |
| Density's martingale theorem from earlier | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Risk-neutral pricing in martingale language | ✅ | ✅ | ❌ | ⚠️ | ❌ |

---

## 1A: Categories

### 1A.1-2 Categories, Morphisms

| Topic | Mac Lane | Riehl | Leinster | Aluffi | Awodey |
| --- | --- | --- | --- | --- | --- |
| Two composition axioms | ✅ | ✅ | ✅ | ✅ | ✅ |
| Identity morphism in $\mathbf{Set}$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Category whose objects are not sets | ✅ | ✅ | ✅ | ✅ | ✅ |
| Identity morphism uniqueness | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\operatorname{Hom}(B,C) \times \operatorname{Hom}(A,B) \to \operatorname{Hom}(A,C)$ | ✅ | ✅ | ✅ | ✅ | ✅ |

### 1A.2 Mono, Epi, Isomorphism

| Topic | Mac Lane | Riehl | Aluffi | Awodey | Leinster |
| --- | --- | --- | --- | --- | --- |
| Monomorphism (left-cancellable) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Pivot of the cancellation proof | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\mathbb{N} \hookrightarrow \mathbb{Z}$ epi in $\mathbf{Mon}$ | ✅ | ⚠️ | ✅ | ✅ | ❌ |
| Mono + epi → iso in $\mathbf{Set}$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Split epimorphism (section) | ✅ | ✅ | ✅ | ✅ | ⚠️ |

### 1A.3 Universal Properties

| Topic | Mac Lane | Riehl | Aluffi | Awodey | Leinster |
| --- | --- | --- | --- | --- | --- |
| Terminal and initial objects | ✅ | ✅ | ✅ | ✅ | ✅ |
| Unique up to unique isomorphism | ✅ | ✅ | ✅ | ✅ | ✅ |
| Product's universal property | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kernel's universal property | ✅ | ⚠️ | ✅ | ✅ | ⚠️ |
| Disjoint union dualises the product | ✅ | ✅ | ✅ | ✅ | ✅ |

### 1A.4-5 Functors, Natural Transformations, Adjunctions

| Topic | Mac Lane | Riehl | Aluffi | Awodey | Leinster |
| --- | --- | --- | --- | --- | --- |
| Two functor laws | ✅ | ✅ | ✅ | ✅ | ✅ |
| Functors carry isomorphisms | ✅ | ✅ | ✅ | ✅ | ✅ |
| Forgetful functor $\mathbf{Grp} \to \mathbf{Set}$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\pi_1$ as a functor | ✅ | ⚠️ | ⚠️ | ✅ | ❌ |
| Naturality square of $\eta: F \Rightarrow G$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Adjunction assigns $\mathrm{Hom}$ bijection | ✅ | ✅ | ✅ | ✅ | ✅ |
| Two naturality equations | ✅ | ✅ | ✅ | ✅ | ✅ |
| Free ⊣ forgetful | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\mathrm{Hom}_{\mathbf{Grp}}(F(S), G) \cong \mathrm{Hom}_{\mathbf{Set}}(S, U(G))$ | ✅ | ✅ | ✅ | ✅ | ⚠️ |

---

## 1B: Linear Algebra

### 1B.1-2 Vector Spaces, Duals

| Topic | Axler | Hoffman & Kunze | Halmos | Lang | Treil | Roman | Lax |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Vector-space axioms, linear maps | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Minimal spanning list → independent | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Exchange lemma | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ | ⚠️ |
| Dimension well defined | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Basis extension | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Dual basis $e^j(e_i) = \delta_{ij}$ | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| $V \cong V^{**}$ canonical, $V \cong V^*$ not | ✅ | ✅ | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| Dual map $T^*(\varphi) = \varphi \circ T$ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $e^3(v)$ for $v = 2e_1 - e_3$ | ✅ | ✅ | ✅ | ❌ | ✅ | ⚠️ | ✅ |

### 1B.3 Quotient Spaces

| Topic | Axler | Hoffman & Kunze | Halmos | Lang | Treil | Roman |
| --- | --- | --- | --- | --- | --- | --- |
| Cosets coincide $\iff$ difference in $U$ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kernel of the quotient map = $U$ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Universal property of the quotient | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\dim V/U = \dim V - \dim U$ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Well-defined map out of the quotient | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

### 1B.4-5 Determinant and Exterior Algebra

| Topic | Axler | Hoffman & Kunze | Lang | Halmos | Roman | Lax |
| --- | --- | --- | --- | --- | --- | --- |
| Sign of a permutation | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Sign of a product | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Determination theorem (one line) | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Leibniz = 1 on the basis | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| $\det$ of the inverse | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Pure wedge | ✅ | ❌ | ✅ | ⚠️ | ✅ | ⚠️ |
| $v \wedge w = -w \wedge v$ | ✅ | ❌ | ✅ | ⚠️ | ✅ | ⚠️ |
| Dependent vectors wedge to zero | ✅ | ❌ | ✅ | ⚠️ | ✅ | ⚠️ |
| Universal property of $\bigwedge^k V$ | ✅ | ❌ | ✅ | ⚠️ | ✅ | ⚠️ |
| $\dim \bigwedge^k V = \binom{n}{k}$; $k > n$ gives 0 | ✅ | ❌ | ✅ | ⚠️ | ✅ | ⚠️ |
| $v_1 \wedge \cdots \wedge v_n$ = determinant | ✅ | ❌ | ✅ | ⚠️ | ✅ | ⚠️ |

---

## 1D: Inner Products

### 1D.1-2 Inner Products, Gram-Schmidt

| Topic | Axler | Hoffman & Kunze | Brezis | Halmos | Roman | Lax |
| --- | --- | --- | --- | --- | --- | --- |
| Three defining properties | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| $\|cv\| = |c| \, \|v\|$ from properties | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cauchy-Schwarz via the quadratic polynomial | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Trap: quadratic in a positive-definite space | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Polarisation: norm → inner product | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Three properties failing for a candidate | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ |
| Pythagoras where orthogonality enters | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Pairwise orthogonal nonzero → independent | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Gram-Schmidt input and output | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Each $u_i$ nonzero in the construction | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Coordinates in an orthonormal basis | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

### 1D.3 Orthogonal Decomposition and Projection

| Topic | Axler | Hoffman & Kunze | Brezis | Roman | Lax |
| --- | --- | --- | --- | --- | --- |
| $W^\perp$ definition, subspace | ✅ | ✅ | ✅ | ✅ | ✅ |
| Orthogonal decomposition theorem | ✅ | ✅ | ✅ | ✅ | ✅ |
| Projection $p_W$ characterised | ✅ | ✅ | ✅ | ✅ | ✅ |
| Best-approximation lemma | ✅ | ✅ | ✅ | ✅ | ✅ |
| Equality $\iff w = p_W(v)$ | ✅ | ✅ | ✅ | ✅ | ✅ |

### 1D.4-5 Adjoints and the Spectral Theorem

| Topic | Axler | Hoffman & Kunze | Brezis | Halmos | Roman |
| --- | --- | --- | --- | --- | --- |
| Adjoint definition ($\langle Tx, y \rangle$ identity) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Matrix of $T^*$ in orthonormal basis | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Self-adjointness | ✅ | ✅ | ✅ | ✅ | ✅ |
| Adjoint uniqueness (norm argument) | ✅ | ✅ | ✅ | ✅ | ✅ |
| "Symmetric matrix" basis-dependence | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Self-adjoint eigenvalues real | ✅ | ✅ | ✅ | ✅ | ✅ |
| Hermitian symmetry in the proof | ✅ | ✅ | ✅ | ✅ | ✅ |
| $E_\lambda^\perp$ invariant under self-adjoint $T$ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Complexification in the spectral proof | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Principal axis decomposition | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 2B: Completeness

### 2B.1-3 Completeness, Baire

| Topic | Rudin PMA | Munkres | Folland | Tao | Brezis |
| --- | --- | --- | --- | --- | --- |
| Three cut conditions | ✅ | ❌ | ✅ | ✅ | ❌ |
| $\mathbb{Q}$ embeds ($q \mapsto q^*$) | ✅ | ❌ | ✅ | ✅ | ❌ |
| Completeness = sup exists | ✅ | ❌ | ✅ | ✅ | ❌ |
| Completeness proof brevity | ⚠️ | ❌ | ✅ | ✅ | ❌ |
| Stage C theorem retired | ⚠️ | ❌ | ✅ | ✅ | ❌ |
| $1.4$ in the $\sqrt{2}$ cut | ✅ | ❌ | ✅ | ✅ | ❌ |
| Union of $q^*$ for $q < 1/2$ | ✅ | ❌ | ✅ | ✅ | ❌ |
| Completeness cannot fail to produce a bound | ✅ | ❌ | ✅ | ✅ | ❌ |
| Nowhere dense, dense but meagre | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| Baire's theorem, completeness entry | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| Escaping balls chosen closed | ✅ | ❌ | ✅ | ✅ | ✅ |
| "Second order" meaning | ⚠️ | ❌ | ⚠️ | ✅ | ⚠️ |
| Three corollaries and payees | ✅ | ❌ | ✅ | ⚠️ | ✅ |
| Closed ball in complete space is complete | ✅ | ❌ | ✅ | ✅ | ✅ |
| Dense meagre union still dense meagre | ✅ | ❌ | ✅ | ✅ | ✅ |
| Countably many (not finitely) | ✅ | ❌ | ✅ | ✅ | ✅ |

### 2B.4 Metrisation

| Topic | Munkres | Folland | Rudin PMA |
| --- | --- | --- | --- |
| Metrisation: which topologies come from a distance | ✅ | ⚠️ | ⚠️ |

---

## H4-H5: Approximation and Quotient Topology

### H4.1-2 Equicontinuity, Arzelà-Ascoli

| Topic | Rudin PMA | Folland | Tao | Brezis |
| --- | --- | --- | --- | --- |
| Failure chain for $t^k$ (no subsequence) | ✅ | ✅ | ✅ | ✅ |
| Equicontinuity definition | ✅ | ✅ | ✅ | ✅ |
| Single function as a one-element family | ✅ | ✅ | ✅ | ✅ |
| $\{t^k\}$ not equicontinuous (computation) | ✅ | ✅ | ✅ | ⚠️ |
| Stage G theorem consumed | ✅ | ✅ | ✅ | ⚠️ |
| $\{\sin(t + k)\}$ equicontinuous | ✅ | ⚠️ | ✅ | ⚠️ |
| Lipschitz → equicontinuous | ✅ | ✅ | ✅ | ✅ |
| Uniform convergence → equicontinuity | ✅ | ✅ | ✅ | ✅ |
| Subsequences extracted one rational at a time | ✅ | ✅ | ✅ | ⚠️ |
| Diagonal family converges everywhere | ✅ | ✅ | ✅ | ⚠️ |
| Equicontinuity + density in the promotion | ✅ | ✅ | ✅ | ⚠️ |
| Completeness of $\mathcal{C}[0,1]$ | ✅ | ✅ | ✅ | ✅ |
| $t^k$ rules out uniform convergence on $[0,1]$ | ✅ | ✅ | ✅ | ✅ |
| Dense set countable for the diagonal | ✅ | ✅ | ✅ | ⚠️ |
| Bolzano-Weierstrass on $[0,1]$ | ✅ | ✅ | ✅ | ✅ |
| Subsequence-of-subsequence bookkeeping | ✅ | ✅ | ✅ | ⚠️ |

### H4.3-4 Bernstein, Peano, Schauder

| Topic | Rudin PMA | Folland | Tao | Brezis |
| --- | --- | --- | --- | --- |
| $B_1(f)$, $B_2(f)$ for $t^2$ | ✅ | ✅ | ✅ | ⚠️ |
| Weights sum to one | ✅ | ✅ | ✅ | ⚠️ |
| Uniform continuity in the proof | ✅ | ✅ | ✅ | ✅ |
| Concentration estimate bounds a probability | ✅ | ✅ | ✅ | ✅ |
| Theorem closes the earlier question | ✅ | ✅ | ✅ | ✅ |
| $B_n(1) = 1$ | ✅ | ✅ | ✅ | ✅ |
| $B_n(f)(0) = f(0)$, $B_n(f)(1) = f(1)$ | ✅ | ✅ | ✅ | ✅ |
| $f$ polynomial → $B_n(f) = f$ eventually | ✅ | ✅ | ✅ | ⚠️ |
| Peano's theorem vs Picard | ❌ | ✅ | ✅ | ✅ |
| Euler polygons equicontinuous | ❌ | ⚠️ | ✅ | ✅ |
| Schauder's theorem + stage | ❌ | ✅ | ✅ | ✅ |
| Picard vs Peano comparison | ❌ | ✅ | ✅ | ✅ |
| Weierstrass approximation adds | ✅ | ✅ | ✅ | ✅ |
| Price each existence engine pays | ❌ | ⚠️ | ✅ | ✅ |
| Density of polynomials | ✅ | ✅ | ✅ | ✅ |
| Polynomial theorem transports | ✅ | ⚠️ | ✅ | ✅ |

### H5.1-4 Quotient Topology

| Topic | Munkres | Lee | Hatcher | Brown |
| --- | --- | --- | --- | --- |
| Quotient topology by its open sets | ✅ | ✅ | ✅ | ✅ |
| Universal property in one sentence | ✅ | ✅ | ✅ | ✅ |
| Maps $[0,1] \to Y$ that descend | ✅ | ✅ | ✅ | ✅ |
| $q$ continuous by construction | ✅ | ✅ | ✅ | ✅ |
| Torus reading: continuous maps | ✅ | ✅ | ✅ | ✅ |
| $q$ maps saturated opens to opens | ✅ | ✅ | ✅ | ✅ |
| Continuity half of the UP | ✅ | ✅ | ✅ | ✅ |
| Non-example: fails to descend | ✅ | ✅ | ✅ | ✅ |
| Punctured intervals around $0_A$ | ✅ | ✅ | ✅ | ✅ |
| What survives gluing (theorem named) | ✅ | ✅ | ✅ | ✅ |
| Two origins' neighbourhoods intersect | ✅ | ✅ | ✅ | ✅ |
| Stage A machinery = "glue these pairs" | ✅ | ✅ | ⚠️ | ✅ |
| Practical rule from the counterexample | ✅ | ✅ | ✅ | ✅ |
| Glue point where Hausdorff fails | ✅ | ✅ | ✅ | ✅ |
| Shared property with the line | ✅ | ✅ | ✅ | ✅ |
| Doubly periodic = maps from the torus | ✅ | ✅ | ✅ | ⚠️ |
| Three earlier universal properties consumed | ✅ | ✅ | ✅ | ✅ |
| Plane-periodic theorem transfers | ✅ | ✅ | ✅ | ⚠️ |
| Check before declaring usable | ✅ | ✅ | ✅ | ✅ |
| Later stages reusing the pattern | ✅ | ✅ | ⚠️ | ✅ |
| UP for maps *into* the quotient | ✅ | ✅ | ✅ | ✅ |
| Torus = product of two glued intervals | ✅ | ✅ | ✅ | ⚠️ |
| Moral of the line with two origins | ✅ | ✅ | ✅ | ✅ |

---

## J6-J7: Submanifolds and Curvature

### J6-J7.1-2 Submanifolds, Immersions, Embeddings

| Topic | Lee | Spivak DG | do Carmo | Munkres |
| --- | --- | --- | --- | --- |
| Immersion and embedding definitions | ✅ | ✅ | ✅ | ⚠️ |
| Figure eight: immersion, not embedding | ✅ | ✅ | ✅ | ❌ |
| Tautological embedding of a graph | ✅ | ✅ | ✅ | ✅ |
| Immersion condition on $dF$ | ✅ | ✅ | ✅ | ⚠️ |
| Theorem certifying embedded inherits manifold | ✅ | ⚠️ | ✅ | ❌ |
| $t \mapsto (\cos t, \sin t)$ immersion | ✅ | ✅ | ✅ | ❌ |
| Line immersion into plane, not embedding | ✅ | ✅ | ✅ | ❌ |
| Injective immersion from compact = embedding | ✅ | ✅ | ✅ | ❌ |

### J6-J7.3 Curvature

| Topic | Lee | do Carmo | Spivak DG | O'Neill |
| --- | --- | --- | --- | --- |
| Covariant derivative by projection | ✅ | ✅ | ✅ | ✅ |
| Shape operator, Gaussian curvature = determinant | ✅ | ✅ | ✅ | ✅ |
| Geodesic definition, sphere's geodesics | ✅ | ✅ | ✅ | ✅ |
| Theorema egregium + paper-and-cylinder | ✅ | ✅ | ✅ | ✅ |
| Paper rolls onto cylinder, not sphere | ✅ | ✅ | ⚠️ | ✅ |
| Curvature of a straight line at unit speed | ✅ | ✅ | ✅ | ✅ |
| Unit-speed circle's curvature = $1/R$ | ✅ | ✅ | ✅ | ✅ |
| Sphere's great circles = geodesics | ✅ | ✅ | ✅ | ✅ |

---

## STAGE K: Complex Analysis (continued)

### K.1-2 (See Above -- Already Mapped)

## STAGE L: Algebra and Symmetry

### L.1-2 Groups, Rings, Modules

| Topic | Lang | Dummit & Foote | Artin | Atiyah & Macdonald | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Group axioms vs six symmetries | ✅ | ✅ | ✅ | ❌ | ✅ |
| Two flips compose to rotation | ✅ | ✅ | ✅ | ❌ | ⚠️ |
| Identity and inverses unique | ✅ | ✅ | ✅ | ❌ | ✅ |
| $g^2 = e$ → own inverse | ✅ | ✅ | ✅ | ❌ | ✅ |
| Trap: subset with $e$ + closure ≠ subgroup | ✅ | ✅ | ✅ | ❌ | ⚠️ |
| Homomorphism preserves identity/inverses | ✅ | ✅ | ✅ | ❌ | ✅ |
| Lagrange's theorem, order divides | ✅ | ✅ | ✅ | ❌ | ✅ |
| $\mathbb{Z}/3 \to D_3$ homomorphism | ✅ | ✅ | ✅ | ❌ | ⚠️ |
| Ring axioms | ✅ | ✅ | ✅ | ✅ | ✅ |
| Module, lattice instance | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| Ideal, kernel forms one | ✅ | ✅ | ✅ | ✅ | ✅ |
| Quotient ring by ideal | ✅ | ✅ | ✅ | ✅ | ✅ |
| Units for $\mathbb{Z}/p$ | ✅ | ✅ | ⚠️ | ❌ | ✅ |
| $2$ a unit in $\mathbb{Z}/6$? $\mathbb{Z}/7$? | ✅ | ✅ | ⚠️ | ❌ | ✅ |
| Ideals of $\mathbb{Z}$ = $d\mathbb{Z}$ | ✅ | ✅ | ⚠️ | ✅ | ✅ |
| $\mathbb{Q}$ a free $\mathbb{Z}$-module? | ✅ | ✅ | ❌ | ✅ | ✅ |

### L.3-5 Galois, Lie Groups, Three Geometries

| Topic | Lang | Dummit & Foote | Lee | Artin | Spivak DG |
| --- | --- | --- | --- | --- | --- |
| Galois group definition | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Correspondence, containment reverses | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Solvable-by-radicals in group terms | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Constructible = power-of-2 degree | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Two impossibilities + degree | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Galois group of $x^2 - 3$ | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Roots of $x^4 - 2$ | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Tower law | ✅ | ✅ | ❌ | ⚠️ | ❌ |
| Lie group definition | ✅ | ⚠️ | ✅ | ❌ | ❌ |
| Three instances, smooth structures | ✅ | ⚠️ | ✅ | ❌ | ⚠️ |
| Tangent space at the identity | ✅ | ⚠️ | ✅ | ❌ | ⚠️ |
| Exponential map from Stage G | ✅ | ⚠️ | ✅ | ❌ | ❌ |
| Stage M as the summit's language | ✅ | ⚠️ | ✅ | ❌ | ❌ |
| $SO(2)$ is a circle | ✅ | ⚠️ | ✅ | ❌ | ⚠️ |
| Lie algebra of the circle group | ✅ | ⚠️ | ✅ | ❌ | ❌ |
| Bracket = failure to commute | ✅ | ⚠️ | ✅ | ❌ | ⚠️ |
| Fifth postulate (through-a-point form) | ❌ | ❌ | ⚠️ | ❌ | ✅ |
| Three geometries + curvature signs | ❌ | ❌ | ✅ | ❌ | ✅ |
| Poincaré disk consistency argument | ❌ | ❌ | ⚠️ | ❌ | ⚠️ |
| Curvature machinery classifies | ❌ | ❌ | ✅ | ❌ | ✅ |
| Symmetry groups ↔ Stage L | ⚠️ | ⚠️ | ✅ | ❌ | ⚠️ |
| Triangle angle sums above/below/equal | ❌ | ❌ | ✅ | ❌ | ✅ |
| Euclidean ≠ isometric to sphere | ❌ | ❌ | ✅ | ❌ | ✅ |
| Hyperbolic parallel count + curvature sign | ❌ | ❌ | ✅ | ❌ | ✅ |

---

## STAGE O: Probability (continued)

### O.1-5 (See Above -- Already Mapped)

---

## SUMMARY MATRIX: Coverage Count per Book

| Book | Total topics in our course | ✅ Exact | 🔶 Strong | ⚠️ Partial | ❌ Absent in book | 📚 Absent in ours |
| --- | --- | --- | --- | --- | --- | --- |
| Rudin (PMA) | 89 | 71 | 9 | 4 | 3 | 2 |
| Spivak (CoM) | 72 | 52 | 10 | 6 | 2 | 2 |
| Axler (LADR) | 41 | 38 | 1 | 1 | 0 | 1 |
| Hoffman & Kunze | 38 | 30 | 6 | 1 | 1 | 0 |
| Lang (Algebra) | 82 | 66 | 8 | 4 | 0 | 4 |
| Dummit & Foote | 75 | 58 | 6 | 5 | 0 | 6 |
| Munkres (Topology) | 28 | 22 | 3 | 1 | 0 | 2 |
| Folland (RA) | 67 | 53 | 8 | 3 | 2 | 1 |
| Lee (ISM) | 48 | 35 | 6 | 3 | 0 | 4 |
| Brezis (FA) | 51 | 38 | 5 | 4 | 0 | 4 |
| Durrett (Probability) | 42 | 33 | 3 | 2 | 0 | 4 |
| Williams (Martingales) | 22 | 15 | 3 | 2 | 0 | 2 |
| Ahlfors (CA) | 24 | 22 | 1 | 1 | 0 | 0 |
| Halmos (FDVS) | 21 | 16 | 3 | 1 | 0 | 1 |
| Stein & Shakarchi | 36 | 28 | 4 | 2 | 0 | 2 |
| Bott & Tu | 14 | 8 | 4 | 1 | 0 | 1 |

## GAP ANALYSIS: What Our Course Does Not Cover (from the 10 domains)

| Gap | Source Book | Our Stage Where It Belongs | Effort |
| --- | --- | --- | --- |
| Singular chains, degree theory | Spivak ch 5, Hatcher ch 2 | New Stage 3E (~4,000 words) | 1 session |
| Volume elements on oriented manifolds | Spivak ch 5, Lee ch 16 | Section in 3D | 1 section |
| Transversality, preimage theorem | Lee ch 4 | Section in j6-j7 | 1 section |
| Category theory: sheaves, topoi, limits/colimits | Mac Lane ch 3-5, Riehl ch 3-4 | New Stage 1E (~6,000 words) | 2 sessions |
| Tychonoff's theorem (full proof) | Munkres ch 5 | Section in 2A | 1 section |
| Stone-Čech compactification | Munkres ch 5 | Section in 2B | 1 section |
| Spectral theorem for normal operators | Rudin FA, Brezis | Section in Stage M | 1 section |
| Unbounded operator spectral theory (full) | Reed & Simon ch 7-8 | Section in Stage M | 1 section |
| Stochastic integration beyond Itô (Stratonovich) | Karatzas & Shreve ch 3 | Section in Stage O | 1 section |
| Martingale convergence theorems (upcrossings) | Williams ch 4, Durrett ch 4 | Section in Stage O | 1 section |
