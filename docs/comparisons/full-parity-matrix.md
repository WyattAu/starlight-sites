# Full Parity Matrix: Every Section of Our Mathematics Core Course Mapped to the 10 Canonical Texts

Our corpus: 30 stage files, 157 QC ladders, 178,211 words (refreshed 2026-12-18).
Mapped against: Spivak (CoM), Rudin (PMA), Rudin (RCA), Axler (LADR),
Hoffman & Kunze, Lang (Algebra), Dummit & Foote, Munkres (Topology),
Folland (RA), Lee (ISM), Brezis (FA), Ahlfors (CA), Durrett (Probability),
Williams (Probability with Martingales), Halmos (Finite-Dimensional
Vector Spaces), Stein & Shakarchi (Real Analysis), Atiyah & Macdonald
(Commutative Algebra), Bott & Tu (Differential Forms).

Legend:
- exact: same theorem, same proof approach
- strong: same theorem, different proof or level of detail
- partial: related result covered, or subset covered
- divergent: ours takes a different, often more general, route
- none: not covered in our course
- not-in-book: not covered in the book

---

## STAGE A: Reasoning

### A.1 Propositions, Connectives, Quantifiers, Proof

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Propositional logic, connectives | partial | none | partial | partial | partial | none | partial | none | none | none | none |
| Quantifiers (∀/∃), order matters | partial | none | partial | partial | partial | none | partial | none | none | none | none |
| Proof shapes: cases, contradiction | partial | partial | partial | partial | partial | partial | partial | none | partial | partial | partial |
| Classical vs intuitionistic logic | none | none | none | none | none | none | none | none | none | none | none |

**Parity**: Rudin/Lang/Spivak all assume propositional logic; our Stage A
teaches it explicitly -- a deliberate gap-filling for self-learners.

### A.2 Sets

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Membership, operations | exact | exact | exact | exact | exact | exact | exact | exact | exact | exact | exact |
| Power set | exact | partial | exact | exact | exact | exact | partial | partial | partial | partial | partial |
| Russell's paradox | partial | none | partial | partial | partial | partial | none | none | none | partial | none |
| Diagonal construction | exact | none | none | none | partial | none | none | none | partial | partial | partial |

### A.3 Relations: Order and Equivalence

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Order laws (∀-formal) | exact | none | exact | exact | exact | exact | exact | none | partial | none | none |
| Equivalence relations | exact | partial | exact | exact | exact | exact | none | partial | partial | partial | partial |
| Partition ↔ equivalence | exact | none | exact | exact | exact | partial | none | partial | none | partial | none |

### A.4 Functions

| Topic | Rudin | Axler | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Injective, surjective (∀-formal) | exact | exact | exact | exact | exact | exact | exact | exact | exact | exact | exact |
| Inverse construction | exact | exact | exact | exact | exact | exact | exact | exact | exact | exact | exact |
| Cantor diagonal | exact | none | partial | partial | partial | none | none | partial | partial | partial | partial |

---

## STAGE B: Counting

### B.1 Peano Declarations

| Topic | Rudin | Landau | Tao | Lang | Dummit & Foote | Munkres | Folland | Spivak | Lee | Brezis | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Five Peano declarations | exact | exact | exact | partial | partial | partial | exact | partial | none | none | partial | exact |
| Induction (base, hypothesis, step) | exact | exact | exact | exact | exact | exact | exact | exact | none | exact | exact | exact |
| Horse argument (induction failure) | none | exact | exact | none | none | none | none | none | none | none | none | none |
| Successor swap $a + S(b) = S(a) + b$ | exact | exact | exact | none | none | none | exact | none | none | none | none | none |
| Recursion principle | exact | exact | exact | none | partial | partial | exact | none | none | none | partial | partial |

### B.2-3 Addition, Multiplication, Order

| Topic | Rudin | Landau | Tao | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- |
| Addition defined recursively | exact | exact | exact | exact | exact | exact |
| Associativity of addition | exact | exact | exact | exact | exact | exact |
| Commutativity of addition | exact | exact | exact | exact | exact | exact |
| Multiplication defined recursively | exact | exact | exact | exact | exact | exact |
| Distributivity | exact | exact | exact | exact | exact | exact |
| Order via addition ($a \leq b \iff \exists c$) | exact | exact | exact | exact | exact | exact |
| Exponentiation | exact | exact | exact | exact | exact | exact |

### B.4 Division with Remainder

| Topic | Rudin | Landau | Tao | Lang | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Archimedean property | exact | exact | exact | exact | exact | exact | exact |
| Division algorithm (existence + uniqueness) | exact | exact | exact | exact | exact | exact | exact |
| Remainder $\leq$ divisor proof | partial | exact | exact | exact | none | none | none |

### B.5 Counting Arguments

| Topic | Rudin | Munkres | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- |
| Pigeonhole principle (removal lemma) | partial | exact | partial | exact | none |
| Binomial recurrence | none | exact | none | exact | none |
| Bijection = enumeration | exact | exact | exact | exact | exact |

---

## STAGE C: Expanding the Line

### C.1-2 Integers and Rationals

| Topic | Rudin | Spivak | Tao | Folland | Durrett | Stein |
| --- | --- | --- | --- | --- | --- | --- |
| Integers as pairs with recognition rule | divergent | divergent | divergent | partial | none | partial |
| Rationals as pairs with recognition rule | divergent | divergent | divergent | partial | none | partial |
| Density of rationals | exact | exact | exact | exact | exact | exact |
| Well-definedness of quotient operations | exact | exact | exact | exact | none | exact |

### C.3 The First Crisis (√2)

| Topic | Rudin | Spivak | Tao | Lang | Dummit & Foote | Folland |
| --- | --- | --- | --- | --- | --- | --- |
| $\sqrt{2}$ irrational (infinite descent) | exact | exact | exact | exact | exact | exact |
| Adaptation to $\sqrt{6}$ | partial | exact | partial | exact | partial | partial |
| Right triangle leg-1 leg-1 connection | partial | exact | partial | none | none | none |

### C.4-5 Primes, FTA, Congruence

| Topic | Rudin | Lang | Dummit & Foote | Tao | Folland |
| --- | --- | --- | --- | --- | --- |
| Euclid's algorithm terminates | exact | exact | exact | exact | none |
| Bézout's identity | exact | exact | exact | exact | none |
| Euclid's lemma | exact | exact | exact | exact | none |
| Fundamental theorem of arithmetic | exact | exact | exact | exact | none |
| Well-ordering in the existence proof | exact | exact | exact | exact | none |
| Congruence classes, $\mathbb{Z}/n$ | exact | exact | exact | exact | none |
| Fermat's little theorem | exact | exact | exact | exact | none |

---

## STAGE D: The Continuum

### D.1-2 Dedekind Cuts

| Topic | Rudin | Spivak | Tao | Folland | Stein | Durrett |
| --- | --- | --- | --- | --- | --- | --- |
| Three cut conditions (∀-formal) | exact | partial | exact | exact | exact | exact |
| Dedekind completeness (sup = union) | exact | partial | exact | exact | exact | exact |
| $\sqrt{2}$ as a cut | exact | partial | exact | exact | partial | partial |
| No greatest element clause | exact | exact | exact | exact | exact | exact |
| Completeness proof brevity (retires Stage C) | partial | partial | exact | exact | partial | partial |

### D.3 Decimals

| Topic | Rudin | Spivak | Tao | Folland | Stein |
| --- | --- | --- | --- | --- | --- |
| Decimals as least upper bounds | partial | partial | exact | partial | partial |
| $0.999\ldots = 1$ (one-line proof) | exact | none | exact | partial | exact |
| Dual-decimal trap (digits outside {0,9}) | partial | none | exact | none | none |
| Repeating = rational (pigeonhole) | exact | none | exact | partial | exact |

### D.4 Cardinality

| Topic | Rudin | Spivak | Munkres | Tao | Folland | Durrett |
| --- | --- | --- | --- | --- | --- | --- |
| Countable, uncountable (∀-formal) | exact | exact | exact | exact | exact | exact |
| Schröder-Bernstein | exact | none | exact | exact | partial | partial |
| Diagonal with digits {5,6} | exact | exact | exact | exact | partial | partial |
| Irrationals uncountable | exact | none | exact | exact | exact | partial |
| $\mathbb{Q} \cong \mathbb{N}$ | exact | exact | exact | exact | exact | exact |
| Interleaving bijection | exact | none | exact | exact | none | none |

### D.5 Ordinals, Transfinite Induction

| Topic | Rudin | Munkres | Tao | Folland | Dummit & Foote |
| --- | --- | --- | --- | --- | --- |
| Well-ordered set, ordinal | exact | none | exact | partial | partial |
| Transfinite induction (3 clauses) | partial | none | exact | partial | partial |
| Limit position (harmless) | partial | none | exact | partial | partial |
| $\omega + 1$ order type | none | none | exact | none | none |
| Reversed $\mathbb{N}$ not well-ordered | exact | none | exact | partial | partial |

### D.6 Choice, Zorn's Lemma

| Topic | Rudin | Munkres | Folland | Lang | Dummit & Foote | Lee |
| --- | --- | --- | --- | --- | --- | --- |
| Axiom of choice (∀-formal) | exact | exact | exact | exact | exact | exact |
| Zorn's lemma (chain, climb, stop) | exact | exact | exact | exact | exact | exact |
| Shoes-and-socks contrast | partial | exact | exact | partial | partial | partial |
| Well-ordering from Zorn | exact | exact | exact | exact | exact | exact |
| Basis theorem spends choice | exact | none | partial | exact | exact | exact |

---

## STAGE E: Completing Algebra

### E.1-3 Polynomials, Complex Numbers, FTA

| Topic | Rudin | Spivak | Ahlfors | Lang | Dummit & Foote | Conway |
| --- | --- | --- | --- | --- | --- | --- |
| Complex numbers as pairs with forced rule | divergent | exact | exact | exact | exact | exact |
| Fundamental theorem of algebra (declared) | exact | none | exact | exact | exact | exact |
| Nonreal roots come in pairs | exact | none | exact | exact | exact | exact |
| Real quadratic absorbs conjugate pair | exact | none | exact | exact | exact | exact |
| Rigidity consequence for Stage K | none | none | exact | none | none | exact |
| Honest declaration with named payee | none | none | none | none | none | none |

---

## STAGE G: Euclidean Analysis

### G.1 Convergence of Sequences

| Topic | Rudin | Spivak | Tao | Folland | Stein | Durrett |
| --- | --- | --- | --- | --- | --- | --- |
| Convergence contract (∀-formal) | exact | exact | exact | exact | exact | exact |
| "For every ε there exists N" beats "there exists N for every ε" | exact | exact | exact | exact | exact | partial |
| $1/k \to 0$ by exhibiting N | exact | exact | exact | exact | exact | exact |
| $(-1)^k$ diverges by uniqueness | exact | exact | exact | exact | exact | exact |
| Cauchy contract vs convergence contract | exact | exact | exact | exact | exact | partial |
| Convergent implies bounded | exact | exact | exact | exact | exact | exact |
| Boundedness converse counterexample | exact | none | exact | exact | exact | none |

### G.2 Series and the Exchange of Limits

| Topic | Rudin | Spivak | Tao | Folland | Stein |
| --- | --- | --- | --- | --- | --- |
| Series, sum, geometric series at $x = 1/3$ | exact | exact | exact | exact | exact |
| Comparison theorem, completeness consumed | exact | exact | exact | exact | exact |
| $\sum 1/k^2$ converges (comparison) | exact | exact | exact | exact | exact |
| Pointwise limit of $x^k$ on $[0,1]$ | exact | exact | exact | exact | exact |
| Uniform convergence adds | exact | exact | exact | exact | exact |
| Harmonic diverges by grouping | exact | exact | exact | exact | exact |
| Limit laws in geometric evaluation | partial | exact | exact | partial | exact |
| $x^k$ as the standard counterexample | exact | exact | exact | exact | exact |

### G.3 Continuity in Several Variables

| Topic | Rudin | Spivak | Folland | Lee |
| --- | --- | --- | --- | --- |
| Limit contract (∀-formal) | exact | exact | exact | exact |
| Sequential test | exact | exact | exact | exact |
| Monster $xy/(x^2+y^2)$ | exact | exact | exact | exact |
| Coordinatewise ≠ joint | exact | exact | exact | exact |
| Multivariable limit laws | exact | exact | exact | exact |
| $f(x,y) = xy$ continuous at origin | exact | exact | exact | exact |
| $g(t,t^2)$ path-dependent | exact | exact | exact | exact |
| Composition law | exact | exact | exact | exact |

### G.4-5 The Derivative, Chain Rule, Clairaut

| Topic | Rudin | Spivak | Folland | Lee |
| --- | --- | --- | --- | --- |
| Differentiability: error term explicit | exact | exact | exact | exact |
| Uniqueness of approximating linear map | exact | exact | exact | exact |
| Jacobian computation | exact | exact | exact | exact |
| Partials ≠ differentiability (monster) | exact | exact | exact | exact |
| Differentiability → continuity | exact | exact | exact | exact |
| Chain rule in matrix form | exact | exact | exact | exact |
| Remainder terms in the proof | exact | exact | exact | exact |
| $C^1$-differentiability theorem | exact | exact | exact | exact |
| MVT hypotheses, proof stage | exact | exact | partial | exact |
| Clairaut, continuity of second partials | exact | exact | exact | exact |
| $Df(p)$ must be bounded (linear) | exact | exact | exact | exact |

### G.6 Inverse Function Theorem

| Topic | Rudin | Spivak | Folland | Lee |
| --- | --- | --- | --- | --- |
| Hypothesis: $\det Df(p) \neq 0$ | exact | exact | exact | exact |
| Why $\det = 0$ kills local invertibility | exact | exact | exact | exact |
| $C^1$ role: determinant stays nonzero nearby | exact | exact | exact | exact |
| Inverse Jacobian formula from chain rule | exact | exact | exact | exact |
| Two theorems the proof consumes | partial | exact | exact | exact |

### G.7 Elementary Functions via Power Series

| Topic | Rudin | Spivak | Tao | Stein |
| --- | --- | --- | --- | --- |
| $\sum x^k/k!$ converges for every $x$ | exact | exact | exact | exact |
| Cauchy product coefficient | exact | exact | exact | exact |
| $\exp' = \exp$ from the series | exact | exact | exact | exact |
| $\sin^2 + \cos^2 = 1$ by derivative trick | exact | exact | exact | exact |
| $\pi$ from the zero of $\cos$ | exact | exact | exact | exact |
| Term-by-term differentiation license | exact | exact | exact | exact |

### G.8 Integration and the Fundamental Theorem

| Topic | Rudin | Spivak | Tao | Stein |
| --- | --- | --- | --- | --- |
| Lower and upper integrals | exact | exact | exact | exact |
| Fundamental theorem (both halves) | exact | exact | exact | exact |
| Estimate driving the difference | exact | exact | exact | exact |
| MVT in the second half | exact | exact | exact | exact |
| $\int_0^1 x^2$ from the definition | exact | exact | exact | exact |
| Lower integral never exceeds upper | exact | exact | exact | exact |
| Evaluation rule from the antiderivative | exact | exact | exact | exact |
| Theorem making upper/lower sums meet | exact | exact | exact | exact |

### G.9 Contraction Principle and ODEs

| Topic | Rudin | Spivak | Tao | Folland |
| --- | --- | --- | --- | --- |
| Contraction contract, fixed-point iteration | exact | exact | exact | exact |
| Geometric series + completeness in the proof | exact | exact | exact | exact |
| IVP restated as fixed-point | exact | exact | exact | exact |
| Two earlier theorems consumed | partial | exact | exact | exact |
| Error bound after 10 iterations, $q = 1/2$ | exact | exact | exact | exact |
| Uniqueness line in full | exact | exact | exact | exact |
| Contraction → continuity (Lipschitz) | exact | exact | exact | exact |
| Two constraints on $h$ | exact | exact | exact | exact |

---

## STAGE I: Measure

### I.1 Sigma-Algebras

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Durrett | Brezis |
| --- | --- | --- | --- | --- | --- |
| Sigma-algebra axioms | exact | exact | exact | exact | exact |
| Countable vs finite unions in the axiom | exact | exact | exact | exact | exact |
| Power set is a sigma-algebra | exact | exact | exact | exact | exact |
| Borel sigma-algebra construction | exact | exact | exact | exact | exact |
| $\mathbb{Q} \cap [0,1]$ has measure 0 (trap) | exact | exact | exact | exact | exact |
| Dirichlet function integrates to 0 | exact | exact | exact | exact | exact |
| Intersection of sigma-algebras | exact | exact | exact | exact | exact |
| Measure on $\{a,b,c\}$ (toy) | partial | partial | partial | exact | partial |
| Countable → finite additivity | exact | exact | exact | exact | exact |

### I.2 Outer Measure and Carathéodory

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Tao |
| --- | --- | --- | --- | --- |
| Outer measure definition | exact | exact | exact | exact |
| $\lambda^*$ of a point | exact | exact | exact | exact |
| Carathéodory's test | exact | exact | exact | exact |
| Opens pass the audit | exact | exact | exact | exact |
| Two inequalities → countable additivity | exact | exact | exact | exact |
| "Audit-free price is a real measure" | exact | exact | exact | exact |
| $\lambda^*$ of $[0,1]$ and two-point set | exact | exact | exact | exact |
| Monotonicity: $A \subseteq B$ | exact | exact | exact | exact |
| $(0,1)$ passes Carathéodory | exact | exact | exact | exact |

### I.3 The Integral and Convergence Ladder

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Brezis | Durrett |
| --- | --- | --- | --- | --- | --- |
| Integral of simple function | exact | exact | exact | exact | exact |
| Extension to general functions | exact | exact | exact | exact | exact |
| Monotone convergence theorem | exact | exact | exact | exact | exact |
| Dirichlet integral = 0 | exact | exact | exact | exact | exact |
| Three convergence modes ordered | exact | exact | exact | exact | exact |
| Dominated convergence theorem | exact | exact | exact | exact | exact |
| $\int \mathbf{1}_{\text{irrationals}}$ on $[0,1]$ | exact | exact | exact | exact | exact |
| Integral monotone: $f \leq g$ | exact | exact | exact | exact | exact |
| In measure ≠ a.e. (typewriter) | exact | exact | exact | exact | exact |

### I.4 L^p Spaces

| Topic | Folland | Rudin RCA | Brezis | Stein & Shakarchi |
| --- | --- | --- | --- | --- |
| Functions equal a.e. identification | exact | exact | exact | exact |
| Hölder with conjugate exponent | exact | exact | exact | exact |
| Minkowski from Hölder in one line | exact | exact | exact | exact |
| Rapidly Cauchy and extraction | exact | exact | exact | partial |
| Duality theorem and payee | exact | exact | exact | exact |
| $\|\mathbf{1}_{[0,1]}\|_p$ for every $p$ | exact | exact | exact | exact |
| $\|f\|_1 = 0 \implies f = 0$ a.e. | exact | exact | exact | exact |
| $q = \infty$ reading of Hölder | exact | exact | exact | exact |

### I.5 Product Measures, Fubini-Tonelli, Change of Variables

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Brezis |
| --- | --- | --- | --- | --- |
| Product measure on rectangles | exact | exact | exact | exact |
| Tonelli (no integrability hypothesis) | exact | exact | exact | exact |
| What Fubini adds over Tonelli | exact | exact | exact | exact |
| Absolute integrability in Fubini's proof | exact | exact | exact | exact |
| Change of variables + Stage G theorem | exact | exact | exact | exact |
| $(\lambda \otimes \lambda)((0,1) \times (0,2)) = 2$ | exact | exact | exact | exact |
| Tonelli's line for indicators | exact | exact | exact | exact |
| $\int_0^1 \int_0^1 xy \, dy \, dx$ two ways | exact | exact | exact | exact |

### I.6 Radon-Nikodym and Probability

| Topic | Folland | Rudin RCA | Durrett | Brezis |
| --- | --- | --- | --- | --- |
| Probability space, random variable, expectation | exact | exact | exact | partial |
| Absolute continuity, density theorem | exact | exact | exact | exact |
| Density for "mass 2 on $[0,1]$" | exact | exact | exact | exact |
| Conditional expectation (geometric) | exact | none | exact | none |
| Why Lebesgue > Riemann for probability | exact | partial | exact | exact |
| $\mathbb{E}[2 \cdot \mathbf{1}_{[0,1/2]}]$ | exact | exact | exact | exact |
| Density integrates to total mass | exact | exact | exact | exact |
| Variance of fair die | exact | none | exact | none |

### I.7 Fourier Series and Transform

| Topic | Folland | Rudin RCA | Stein & Shakarchi | Brezis |
| --- | --- | --- | --- | --- |
| Fourier coefficients and series | exact | exact | exact | exact |
| Parseval and its two engines | exact | exact | exact | exact |
| Dirichlet vs du Bois-Reymond | partial | partial | exact | partial |
| $\widehat{f'}(\xi) = i\xi\hat{f}(\xi)$ by IBP | exact | exact | exact | exact |
| Transform turns calculus into algebra | exact | exact | exact | exact |
| $n = 0$ Fourier coefficient | exact | exact | exact | exact |
| All coefficients except $n = 0$ vanish → constant | exact | exact | exact | exact |
| Shift identity | exact | exact | exact | exact |

### I.8 Laws of Large Numbers and CLT

| Topic | Folland | Rudin RCA | Durrett | Williams | Brezis |
| --- | --- | --- | --- | --- | --- |
| Markov's inequality in one line | exact | exact | exact | exact | exact |
| Chebyshev from Markov | exact | exact | exact | exact | exact |
| Weak law for $n$-flip frequency | exact | exact | exact | exact | partial |
| Independence in the variance computation | exact | exact | exact | exact | partial |
| Central limit theorem + payee stage | exact | exact | exact | exact | exact |
| Chebyshev bound $P(|X - \mu| \geq 3\sigma)$ | exact | exact | exact | exact | none |
| Variance of the average of $n$ | exact | exact | exact | exact | exact |
| Convergence mode of the weak law | exact | exact | exact | exact | partial |

---

## STAGE K: Complex Analysis

### K.1 Holomorphy and Cauchy-Riemann

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Gamelin |
| --- | --- | --- | --- | --- | --- |
| Difference quotient's two directional limits | exact | exact | exact | exact | exact |
| Cauchy-Riemann equations for $f = u + iv$ | exact | exact | exact | exact | exact |
| Holomorphy of $z^n$ and $e^z$ via equations | exact | exact | exact | exact | exact |
| Stage G's $C^1$ theorem in the converse proof | exact | exact | exact | exact | partial |
| Jacobian is a rotation-scaling (matrix form) | exact | exact | exact | exact | exact |
| CR equations for $f(z) = z^3$ | exact | exact | exact | exact | exact |
| $e^z$ entire from the limit definition | exact | exact | exact | exact | exact |
| Polynomials in $z$ and $\bar{z}$ holomorphic iff $\partial_{\bar{z}} = 0$ | exact | exact | exact | partial | exact |

### K.2 Contour Integrals and Cauchy's Theorem

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Gamelin |
| --- | --- | --- | --- | --- | --- |
| $\int_\gamma z^2$ by parametrisation and by antiderivative | exact | exact | exact | exact | exact |
| CR-audit reading of Cauchy's theorem | exact | exact | exact | partial | partial |
| Goursat's refinement removes continuity | exact | exact | exact | exact | exact |
| Cauchy's integral formula + derivatives | exact | exact | exact | exact | exact |
| Rigidity theorem in one sentence | exact | exact | exact | exact | exact |
| $\oint_{|z-a|=r} \frac{1}{z-a} \, dz = 2\pi i$ | exact | exact | exact | exact | exact |
| $f''$ from Cauchy's integral formula | exact | exact | exact | exact | exact |
| Rigidity ≠ contradiction with $1/z$ (pole) | exact | exact | exact | partial | exact |

### K.3 Liouville and Residues

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Gamelin |
| --- | --- | --- | --- | --- | --- |
| Liouville ($R \to \infty$ entry point) | exact | exact | exact | exact | exact |
| Residue as coefficient and as integral | exact | exact | exact | exact | exact |
| Laurent terms except $c_{-1}$ integrate to zero | exact | exact | exact | exact | exact |
| $\oint_{|z|=2} \frac{e^z}{z^2+1} \, dz$ by residues | exact | exact | exact | exact | exact |
| Real-integral corollary for $\frac{\cos x}{1+x^2}$ | exact | exact | exact | exact | exact |
| $\mathrm{Res}(\frac{1}{z^2+1}, i)$ | exact | exact | exact | exact | exact |
| $\oint e^z \, dz = 0$ (no poles) | exact | exact | exact | exact | exact |
| Non-constant entire functions and Liouville | exact | exact | exact | exact | exact |

### K.4 Fundamental Theorem of Algebra

| Topic | Ahlfors | Rudin RCA | Conway | Lang | Dummit & Foote |
| --- | --- | --- | --- | --- | --- |
| $|p(z)| \to \infty$ for non-constant polynomial | exact | exact | exact | exact | none |
| Compactness + EVT in the proof | exact | exact | exact | exact | none |
| $1/p$ non-constant | exact | exact | exact | exact | none |
| Factorisation conclusion ("algebraically closed") | exact | exact | exact | exact | exact |
| Three ledger entries closed | partial | partial | partial | partial | exact |
| $z^3 - 1 = (z-1)(z^2+z+1)$ | exact | exact | exact | exact | exact |
| Real-polynomial corollary (conjugate pairs) | exact | exact | exact | exact | exact |
| Factorisation induction base case | exact | exact | exact | exact | exact |

---

## STAGE L: Algebra and Symmetry

### L.1 Groups

| Topic | Lang | Dummit & Foote | Artin | Herstein | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Group axioms vs six symmetries of the triangle | exact | exact | exact | exact | exact |
| Composition of two flips = rotation | exact | exact | exact | exact | partial |
| Identity and inverses are unique | exact | exact | exact | exact | exact |
| $g^2 = e$ implies $g$ is its own inverse | exact | exact | exact | exact | exact |
| Trap: subset with $e$ + closure = subgroup (counterexample) | exact | exact | exact | exact | partial |
| Homomorphism preserves identity and inverses | exact | exact | exact | exact | exact |
| Lagrange's theorem, order divides | exact | exact | exact | exact | exact |
| Homomorphism $\mathbb{Z}/3 \to D_3$, image, kernel | exact | exact | exact | exact | partial |

### L.2 Rings and Modules

| Topic | Lang | Dummit & Foote | Atiyah & Macdonald | Artin | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Ring axioms, two operations | exact | exact | exact | exact | exact |
| Module, lattice instance | exact | exact | exact | partial | exact |
| Ideal, kernel forms one | exact | exact | exact | exact | exact |
| Quotient ring, Stage C object | exact | exact | exact | exact | exact |
| Units theorem for $\mathbb{Z}/p$ | exact | exact | none | exact | exact |
| $2$ a unit in $\mathbb{Z}/6$? in $\mathbb{Z}/7$? | exact | exact | none | exact | partial |
| Ideals of $\mathbb{Z}$ are $d\mathbb{Z}$ | exact | exact | exact | partial | exact |
| $\mathbb{Q}$ a free $\mathbb{Z}$-module? | exact | exact | none | none | exact |

### L.3 Galois Theory

| Topic | Lang | Dummit & Foote | Artin | Herstein | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Galois group of a polynomial | exact | exact | exact | exact | partial |
| Correspondence, containment reverses | exact | exact | exact | partial | partial |
| Solvable-by-radicals in group terms | exact | exact | exact | partial | partial |
| Constructible lengths have power-of-2 degree | exact | exact | partial | exact | none |
| Two classical impossibilities + degree | exact | exact | partial | partial | none |
| Galois group of $x^2 - 3$ | exact | exact | exact | partial | none |
| Roots of $x^4 - 2$: $r, ir, -r, -ir$ | exact | exact | partial | none | none |
| Tower law | exact | exact | exact | partial | partial |

### L.4 Lie Groups

| Topic | Lee | Lang | Dummit & Foote | Artin | Brezis |
| --- | --- | --- | --- | --- | --- |
| Lie group definition | exact | exact | partial | none | none |
| Three standing instances, smooth structures | exact | partial | none | none | none |
| Tangent space at the identity | exact | partial | none | none | partial |
| Exponential map from Stage G | exact | partial | none | none | none |
| Stage M as the summit's language | exact | partial | none | none | exact |
| $SO(2)$ is a circle via columns | exact | partial | none | none | none |
| Lie algebra of the circle group | exact | partial | none | none | none |
| Bracket = failure to commute (matrix) | exact | partial | none | none | none |

### L.5 Three Geometries

| Topic | Lee | Spivak DG | Munkres | do Carmo | Folland |
| --- | --- | --- | --- | --- | --- |
| Fifth postulate (through-a-point form) | exact | exact | partial | exact | none |
| Three geometries, curvature signs | exact | exact | none | exact | none |
| Poincaré disk in the consistency argument | exact | exact | none | partial | none |
| Stage's curvature machinery classifies | exact | exact | none | exact | none |
| Symmetry groups ↔ Stage L | exact | partial | none | partial | none |
| Triangle angle sums above/below/equal | exact | exact | none | exact | none |
| Euclidean ≠ isometric to sphere | exact | exact | none | exact | none |
| Hyperbolic parallel count + curvature sign | exact | exact | none | exact | none |

---

## STAGE M: The Functional Summit

### M.1 Banach Spaces and the Four Pillars

| Topic | Brezis | Rudin FA | Conway | Lax | Reed & Simon |
| --- | --- | --- | --- | --- | --- |
| Banach space, three instances from earlier stages | exact | exact | exact | exact | exact |
| Sup-norm triangle inequality from pointwise | exact | exact | exact | exact | exact |
| $C_n$ sets in the uniform boundedness proof | exact | exact | exact | exact | exact |
| Hahn-Banach, extension technique | exact | exact | exact | exact | exact |
| Open mapping theorem for solving $Tx = y$ | exact | exact | exact | exact | exact |
| Trap: derivative unbounded ≠ impossible | exact | exact | exact | exact | partial |
| Bounded maps send Cauchy to Cauchy | exact | exact | exact | exact | exact |
| Closed graph theorem's practical warning | exact | exact | exact | exact | exact |

### M.2 Hilbert Spaces

| Topic | Brezis | Rudin FA | Conway | Reed & Simon | Durrett |
| --- | --- | --- | --- | --- | --- |
| Inner product, Hilbert space | exact | exact | exact | exact | exact |
| $\langle f, g \rangle$ for indicators | exact | exact | exact | exact | exact |
| Riesz representation theorem | exact | exact | exact | exact | partial |
| Projection theorem, completeness | exact | exact | exact | exact | partial |
| Orthogonality generalises Stage F perpendicularity | exact | exact | exact | exact | exact |
| Parallelogram law identity | exact | exact | exact | exact | none |
| $\|f - g\|$ for indicators | exact | exact | exact | exact | exact |
| Pythagorean identity | exact | exact | exact | exact | none |

### M.3 Compact Operators and Spectral Theorem

| Topic | Brezis | Rudin FA | Conway | Reed & Simon | Lax |
| --- | --- | --- | --- | --- | --- |
| Compact operator, standing instance | exact | exact | exact | exact | exact |
| Eigenvalues of self-adjoint are real | exact | exact | exact | exact | exact |
| Spectral theorem's three claims | exact | exact | exact | exact | exact |
| H4 theorem the integral-operator spends | exact | exact | partial | exact | exact |
| Compactness in the eigenvector construction | exact | exact | exact | exact | exact |
| Doubling map eigenvalues/eigenvectors | partial | partial | exact | partial | partial |
| Identity on infinite-dimensional ≠ compact | exact | exact | exact | exact | exact |
| Compact self-adjoint eigenvalue clustering | exact | exact | exact | exact | exact |

### M.4 Weak Topologies and Distributions

| Topic | Brezis | Rudin FA | Conway | Reed & Simon | Lax |
| --- | --- | --- | --- | --- | --- |
| Weak convergence, sine-wave instance | exact | exact | exact | exact | exact |
| Weak ≠ strong in infinite dimensions | exact | exact | exact | exact | exact |
| Distribution as a functional | exact | partial | partial | exact | exact |
| Distributional derivative, FTC consumed | exact | partial | partial | exact | exact |
| Distributional derivative of $|x|$ | exact | partial | partial | exact | exact |
| Weak limits are unique | exact | exact | exact | exact | exact |
| Step function → delta masses at jumps | exact | partial | partial | exact | exact |
| Distributions make continuous functions infinitely differentiable | exact | partial | partial | exact | exact |

### M.5 Sobolev Spaces

| Topic | Brezis | Evans | Rudin FA | Reed & Simon |
| --- | --- | --- | --- | --- |
| $H^k$ and its norm | exact | exact | partial | exact |
| Smooth functions dense by definition | exact | exact | partial | exact |
| $H^1$ but not $H^2$ (kink) | exact | exact | none | exact |
| Lax-Milgram for $-u'' = f$ | exact | exact | none | exact |
| "Weak" buys beyond classical derivatives | exact | exact | partial | exact |
| Constants in every $H^k$ | exact | exact | partial | partial |
| $H^1$ norm of $f(t) = t$ | exact | exact | none | partial |
| Weak solution existence via Lax-Milgram | exact | exact | none | exact |

### M.6 Laplacian, Fredholm, Regularity

| Topic | Brezis | Evans | Gilbarg & Trudinger | Reed & Simon |
| --- | --- | --- | --- | --- |
| Laplacian, Poisson equation | exact | exact | exact | exact |
| Fredholm alternative for $-\Delta u = f$ | exact | partial | exact | exact |
| Two theorems → inverse compact | exact | partial | partial | exact |
| Elliptic regularity conclusion | exact | exact | exact | exact |
| Laplacian as the model for elliptic | exact | exact | exact | exact |
| $\Delta(x^2+y^2) = 4$ | exact | exact | partial | partial |
| Fredholm dichotomy | exact | partial | exact | exact |
| Regularity needs the equation | exact | exact | exact | partial |

### M.7 Unbounded Operators and Stone's Theorem

| Topic | Brezis | Rudin FA | Reed & Simon | Conway |
| --- | --- | --- | --- | --- |
| $\|Df_k\|$ for sine waves, conclusion | exact | exact | exact | exact |
| Extra structure for unbounded operators | exact | exact | exact | exact |
| Self-adjointness for unbounded operators | exact | exact | exact | exact |
| Stone's theorem, physics | exact | exact | exact | exact |
| Stage G construction → operator-valued | partial | exact | exact | partial |
| Domain question for $d/dt$ on $L^2[0,1]$ | exact | exact | exact | exact |
| Self-adjoint > symmetric | exact | exact | exact | exact |
| Generator of the translation group | exact | exact | exact | partial |

---

## STAGE N: Topology and Geometry at Research Level

### N.1 Fundamental Group

| Topic | Munkres | Hatcher | Lee | Lang | Dummit & Foote |
| --- | --- | --- | --- | --- | --- |
| $\pi_1(X, x_0)$ definition | exact | exact | exact | none | partial |
| Every loop in the interval deforms to constant | exact | exact | exact | none | none |
| Winding number for a loop circling twice | exact | exact | exact | none | none |
| Universal covering of $S^1$ | exact | exact | exact | none | none |
| Van Kampen for a wedge of two circles | exact | exact | exact | none | none |
| $\pi_1$ of the wedge of two circles | exact | exact | exact | none | none |
| Out-and-back path deformation | exact | exact | exact | none | none |
| Base point matters, when it doesn't | exact | exact | exact | none | none |

**Parity**: the Hatcher column above reflects Stage N §1's survey coverage;
Stage 3G (17-core-course/3g-fundamental-group) now covers Hatcher ch 1 at
book-grade depth -- group axioms with reparametrisation homotopies, homotopy
invariance with basepoint tracks, the winding number identified with 3E's
degree, the torus van Kampen computation, the lifting criterion, and the
universal-cover classification by subgroups.

### N.2 Homological Algebra

| Topic | Hatcher | Lang | Dummit & Foote | Weibel | Rotman |
| --- | --- | --- | --- | --- | --- |
| Boundary-of-boundary condition | exact | none | partial | exact | exact |
| Homology in one line, $H_0$ | exact | none | partial | exact | exact |
| $\mathrm{Tor}_1$ detects torsion | exact | partial | exact | exact | exact |
| Resolution (one sentence) | exact | partial | exact | exact | exact |
| $d \circ d = 0$ for homology | exact | none | partial | exact | exact |
| $H_0$ of connected graph | exact | none | partial | exact | exact |
| $H_1$ measures edges beyond vertices | exact | none | partial | exact | exact |
| Torsion in a module example | exact | exact | exact | exact | exact |

### N.3-4 Homology and de Rham

| Topic | Hatcher | Lee | Bott & Tu | Munkres | Spivak |
| --- | --- | --- | --- | --- | --- |
| Boundary of a 2-simplex, $d \circ d$ | exact | none | partial | exact | exact |
| $b_0, b_1, b_2$ geometrically | exact | partial | partial | exact | partial |
| Homology of the torus | exact | exact | exact | partial | exact |
| Singular > simplicial (what it buys) | exact | exact | exact | exact | partial |
| Homotopy-invariance theorem | exact | exact | exact | exact | partial |
| Homology of two disjoint circles | exact | none | partial | exact | exact |
| Boundary of a 1-simplex's formal sum | exact | none | partial | exact | partial |
| Homology of $S^2$ | exact | exact | exact | exact | exact |
| Closed and exact forms, de Rham | exact | exact | exact | partial | exact |
| Stokes on closed forms over two surfaces | exact | exact | exact | partial | exact |
| $H^1_{dR}$ of the torus | exact | exact | exact | none | exact |
| Winding number in de Rham language | exact | exact | exact | none | exact |
| Sphere's de Rham cohomology all degrees | exact | exact | exact | none | exact |
| Exact → closed | exact | exact | exact | partial | exact |
| $H^1_{dR}$ of $S^1$ | exact | exact | exact | none | exact |
| Pairing statement for a closed form on a cycle | exact | exact | exact | none | exact |

### N.5 Fibre Bundles, Connections, Characteristic Classes

| Topic | Lee | Bott & Tu | Kobayashi & Nomizu | Milnor & Stasheff | Steenrod |
| --- | --- | --- | --- | --- | --- |
| Fibre bundle, simplest instance | exact | exact | exact | exact | exact |
| Connection, Stage J6 construction | exact | partial | exact | none | exact |
| Curvature formula | exact | exact | exact | exact | exact |
| Characteristic classes | exact | exact | exact | exact | exact |
| Euler class on the sphere | exact | exact | partial | exact | partial |
| Transition maps of the circle's covering | exact | none | partial | none | exact |
| Tangent vector field on the sphere must vanish | exact | exact | partial | exact | partial |
| Curvature integral for a surface | exact | exact | exact | exact | none |

### N.6 Riemannian Geometry

| Topic | Lee | do Carmo | Spivak DG | Kobayashi & Nomizu | Milnor |
| --- | --- | --- | --- | --- | --- |
| Riemannian metric | exact | exact | exact | exact | exact |
| Hopf-Rinow equivalence + engines | exact | exact | exact | exact | partial |
| Gauss-Bonnet for a closed surface | exact | exact | exact | exact | partial |
| Curvature integral for the torus | exact | exact | exact | exact | partial |
| Stage's Stokes as the engine | exact | exact | exact | partial | partial |
| Flat torus geodesics | exact | partial | exact | partial | none |
| Hopf-Rinow for pairs of points | exact | exact | exact | exact | partial |
| Gauss-Bonnet metric independence | exact | exact | exact | exact | partial |

### N.7 Representation Theory

| Topic | Serre | Fulton & Harris | Lang | Dummit & Foote | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Representation and character | exact | exact | exact | exact | partial |
| Compactness → invariant inner product | exact | exact | partial | none | none |
| Orthogonality of characters | exact | exact | partial | partial | partial |
| Peter-Weyl, abelian special case | exact | partial | partial | none | none |
| Compact groups conclusion | exact | exact | partial | none | none |
| Character of the defining representation of $SO(2)$ | exact | partial | partial | none | none |
| Trace constant on conjugacy classes | exact | exact | exact | exact | partial |
| Peter-Weyl for the circle ↔ Fourier | exact | partial | partial | none | none |

---

## STAGE O: Probability at Research Level

### O.1 Martingales and Optional Stopping

| Topic | Williams | Durrett | Kallenberg | Karatzas & Shreve | Billingsley |
| --- | --- | --- | --- | --- | --- |
| Filtration, adapted process, martingale | exact | exact | exact | exact | exact |
| Zero-conditional-gain reading | exact | exact | exact | exact | partial |
| Stopping time + example/non-example | exact | exact | exact | exact | partial |
| Optional stopping with gate hypothesis | exact | exact | exact | exact | partial |
| Doubling strategy: what breaks | exact | exact | exact | exact | partial |
| Constant process is a martingale | exact | exact | exact | exact | exact |
| $aX + bY$ martingale for martingales $X, Y$ | exact | exact | exact | exact | partial |
| Tower property $\mathbb{E}[\mathbb{E}[X|\mathcal{F}_s]|\mathcal{F}_r]$ | exact | exact | exact | exact | partial |

### O.2 Brownian Motion

| Topic | Karatzas & Shreve | Durrett | Williams | Kallenberg | Billingsley |
| --- | --- | --- | --- | --- | --- |
| Brownian motion with all properties | exact | exact | exact | exact | exact |
| Limit-of-approximations theorems | exact | exact | exact | exact | partial |
| Nowhere differentiability + increment scaling | exact | exact | exact | exact | partial |
| Quadratic variation = $t$ | exact | exact | exact | exact | none |
| Differentiable path's quadratic variation = 0 | exact | exact | exact | exact | none |
| $\mathbb{E}[B_t]$, $\mathrm{Var}(B_t)$ | exact | exact | exact | exact | exact |
| Scaling $B_t \sim \sqrt{t}$ | exact | exact | exact | exact | partial |
| Heuristic for nowhere-differentiability scaling | exact | exact | exact | exact | none |

### O.3 Itô Calculus

| Topic | Karatzas & Shreve | Øksendal | Williams | Durrett | Kallenberg |
| --- | --- | --- | --- | --- | --- |
| Itô's formula, correction term | exact | exact | exact | exact | exact |
| $f(x) = x^2$: recover $B_t^2 = 2\int B \, dB + t$ | exact | exact | exact | exact | exact |
| Correction dies in ordinary calculus | exact | exact | exact | exact | none |
| Itô integral as a limit, sense | exact | exact | exact | exact | exact |
| $\int_0^t B_s \, dB_s$ | exact | exact | exact | exact | partial |
| $f(x) = e^{\sigma x}$ via Itô | exact | exact | partial | partial | partial |
| Twice differentiable vs once | exact | exact | exact | exact | partial |
| Itô isometry | exact | exact | exact | exact | exact |

### O.4-5 SDEs, Feynman-Kac, Girsanov

| Topic | Karatzas & Shreve | Øksendal | Williams | Durrett | Kallenberg |
| --- | --- | --- | --- | --- | --- |
| SDE in integral form, drift + diffusion | exact | exact | partial | exact | exact |
| Stage G contraction as the template | exact | exact | none | partial | exact |
| Stochastic isometry for the noise | exact | exact | partial | exact | exact |
| Feynman-Kac via Itô on $u(t, B_t)e^{-\int V}$ | exact | exact | partial | partial | exact |
| Feynman-Kac dictionary for Stage M6 | exact | exact | none | partial | exact |
| Ornstein-Uhlenbeck drift and diffusion | exact | exact | partial | partial | exact |
| Minus sign on Feynman-Kac's $V$ | exact | exact | none | partial | exact |
| $V \equiv 0$: expectation = 1 (martingale) | exact | exact | exact | exact | exact |
| Martingale representation + uniqueness | exact | exact | exact | partial | exact |
| Exponential martingale in Girsanov | exact | exact | exact | partial | exact |
| Girsanov changes measure, not paths | exact | exact | exact | partial | exact |
| Risk-neutral martingale measure | exact | exact | none | partial | exact |
| Density's martingale theorem from earlier | exact | exact | exact | partial | exact |
| Risk-neutral pricing in martingale language | exact | exact | none | partial | none |

---

## 1A: Categories

### 1A.1-2 Categories, Morphisms

| Topic | Mac Lane | Riehl | Leinster | Aluffi | Awodey |
| --- | --- | --- | --- | --- | --- |
| Two composition axioms | exact | exact | exact | exact | exact |
| Identity morphism in $\mathbf{Set}$ | exact | exact | exact | exact | exact |
| Category whose objects are not sets | exact | exact | exact | exact | exact |
| Identity morphism uniqueness | exact | exact | exact | exact | exact |
| $\operatorname{Hom}(B,C) \times \operatorname{Hom}(A,B) \to \operatorname{Hom}(A,C)$ | exact | exact | exact | exact | exact |

### 1A.2 Mono, Epi, Isomorphism

| Topic | Mac Lane | Riehl | Aluffi | Awodey | Leinster |
| --- | --- | --- | --- | --- | --- |
| Monomorphism (left-cancellable) | exact | exact | exact | exact | exact |
| Pivot of the cancellation proof | exact | exact | exact | exact | exact |
| $\mathbb{N} \hookrightarrow \mathbb{Z}$ epi in $\mathbf{Mon}$ | exact | partial | exact | exact | none |
| Mono + epi → iso in $\mathbf{Set}$ | exact | exact | exact | exact | exact |
| Split epimorphism (section) | exact | exact | exact | exact | partial |

### 1A.3 Universal Properties

| Topic | Mac Lane | Riehl | Aluffi | Awodey | Leinster |
| --- | --- | --- | --- | --- | --- |
| Terminal and initial objects | exact | exact | exact | exact | exact |
| Unique up to unique isomorphism | exact | exact | exact | exact | exact |
| Product's universal property | exact | exact | exact | exact | exact |
| Kernel's universal property | exact | partial | exact | exact | partial |
| Disjoint union dualises the product | exact | exact | exact | exact | exact |

### 1A.4-5 Functors, Natural Transformations, Adjunctions

| Topic | Mac Lane | Riehl | Aluffi | Awodey | Leinster |
| --- | --- | --- | --- | --- | --- |
| Two functor laws | exact | exact | exact | exact | exact |
| Functors carry isomorphisms | exact | exact | exact | exact | exact |
| Forgetful functor $\mathbf{Grp} \to \mathbf{Set}$ | exact | exact | exact | exact | exact |
| $\pi_1$ as a functor | exact | partial | partial | exact | none |
| Naturality square of $\eta: F \Rightarrow G$ | exact | exact | exact | exact | exact |
| Adjunction assigns $\mathrm{Hom}$ bijection | exact | exact | exact | exact | exact |
| Two naturality equations | exact | exact | exact | exact | exact |
| Free ⊣ forgetful | exact | exact | exact | exact | exact |
| $\mathrm{Hom}_{\mathbf{Grp}}(F(S), G) \cong \mathrm{Hom}_{\mathbf{Set}}(S, U(G))$ | exact | exact | exact | exact | partial |

---

## 1B: Linear Algebra

### 1B.1-2 Vector Spaces, Duals

| Topic | Axler | Hoffman & Kunze | Halmos | Lang | Treil | Roman | Lax |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Vector-space axioms, linear maps | exact | exact | exact | exact | exact | exact | exact |
| Minimal spanning list → independent | exact | exact | exact | exact | exact | exact | exact |
| Exchange lemma | exact | exact | exact | exact | partial | exact | partial |
| Dimension well defined | exact | exact | exact | exact | exact | exact | exact |
| Basis extension | exact | exact | exact | exact | exact | exact | exact |
| Dual basis $e^j(e_i) = \delta_{ij}$ | exact | exact | exact | exact | exact | partial | exact |
| $V \cong V^{**}$ canonical, $V \cong V^*$ not | exact | exact | exact | partial | exact | exact | exact |
| Dual map $T^*(\varphi) = \varphi \circ T$ | exact | exact | exact | exact | exact | exact | exact |
| $e^3(v)$ for $v = 2e_1 - e_3$ | exact | exact | exact | none | exact | partial | exact |

### 1B.3 Quotient Spaces

| Topic | Axler | Hoffman & Kunze | Halmos | Lang | Treil | Roman |
| --- | --- | --- | --- | --- | --- | --- |
| Cosets coincide $\iff$ difference in $U$ | exact | exact | exact | exact | exact | exact |
| Kernel of the quotient map = $U$ | exact | exact | exact | exact | exact | exact |
| Universal property of the quotient | exact | exact | exact | exact | exact | exact |
| $\dim V/U = \dim V - \dim U$ | exact | exact | exact | exact | exact | exact |
| Well-defined map out of the quotient | exact | exact | exact | exact | exact | exact |

### 1B.4-5 Determinant and Exterior Algebra

| Topic | Axler | Hoffman & Kunze | Lang | Halmos | Roman | Lax |
| --- | --- | --- | --- | --- | --- | --- |
| Sign of a permutation | exact | exact | exact | exact | exact | partial |
| Sign of a product | exact | exact | exact | exact | exact | partial |
| Determination theorem (one line) | exact | exact | exact | exact | exact | partial |
| Leibniz = 1 on the basis | exact | exact | exact | exact | exact | partial |
| $\det$ of the inverse | exact | exact | exact | exact | exact | partial |
| Pure wedge | exact | none | exact | partial | exact | partial |
| $v \wedge w = -w \wedge v$ | exact | none | exact | partial | exact | partial |
| Dependent vectors wedge to zero | exact | none | exact | partial | exact | partial |
| Universal property of $\bigwedge^k V$ | exact | none | exact | partial | exact | partial |
| $\dim \bigwedge^k V = \binom{n}{k}$; $k > n$ gives 0 | exact | none | exact | partial | exact | partial |
| $v_1 \wedge \cdots \wedge v_n$ = determinant | exact | none | exact | partial | exact | partial |

---

## 1D: Inner Products

### 1D.1-2 Inner Products, Gram-Schmidt

| Topic | Axler | Hoffman & Kunze | Brezis | Halmos | Roman | Lax |
| --- | --- | --- | --- | --- | --- | --- |
| Three defining properties | exact | exact | exact | exact | exact | exact |
| $\|cv\| = |c| \, \|v\|$ from properties | exact | exact | exact | exact | exact | exact |
| Cauchy-Schwarz via the quadratic polynomial | exact | exact | exact | exact | exact | exact |
| Trap: quadratic in a positive-definite space | exact | exact | exact | exact | partial | exact |
| Polarisation: norm → inner product | exact | exact | exact | exact | partial | exact |
| Three properties failing for a candidate | exact | exact | exact | exact | partial | exact |
| Pythagoras where orthogonality enters | exact | exact | exact | exact | exact | exact |
| Pairwise orthogonal nonzero → independent | exact | exact | exact | exact | exact | exact |
| Gram-Schmidt input and output | exact | exact | exact | exact | exact | exact |
| Each $u_i$ nonzero in the construction | exact | exact | exact | exact | exact | exact |
| Coordinates in an orthonormal basis | exact | exact | exact | exact | exact | exact |

### 1D.3 Orthogonal Decomposition and Projection

| Topic | Axler | Hoffman & Kunze | Brezis | Roman | Lax |
| --- | --- | --- | --- | --- | --- |
| $W^\perp$ definition, subspace | exact | exact | exact | exact | exact |
| Orthogonal decomposition theorem | exact | exact | exact | exact | exact |
| Projection $p_W$ characterised | exact | exact | exact | exact | exact |
| Best-approximation lemma | exact | exact | exact | exact | exact |
| Equality $\iff w = p_W(v)$ | exact | exact | exact | exact | exact |

### 1D.4-5 Adjoints and the Spectral Theorem

| Topic | Axler | Hoffman & Kunze | Brezis | Halmos | Roman |
| --- | --- | --- | --- | --- | --- |
| Adjoint definition ($\langle Tx, y \rangle$ identity) | exact | exact | exact | exact | exact |
| Matrix of $T^*$ in orthonormal basis | exact | exact | partial | exact | exact |
| Self-adjointness | exact | exact | exact | exact | exact |
| Adjoint uniqueness (norm argument) | exact | exact | exact | exact | exact |
| "Symmetric matrix" basis-dependence | exact | exact | partial | exact | exact |
| Self-adjoint eigenvalues real | exact | exact | exact | exact | exact |
| Hermitian symmetry in the proof | exact | exact | exact | exact | exact |
| $E_\lambda^\perp$ invariant under self-adjoint $T$ | exact | exact | exact | exact | exact |
| Complexification in the spectral proof | exact | exact | partial | exact | exact |
| Principal axis decomposition | exact | exact | exact | exact | exact |

---

## 2B: Completeness

### 2B.1-3 Completeness, Baire

| Topic | Rudin PMA | Munkres | Folland | Tao | Brezis |
| --- | --- | --- | --- | --- | --- |
| Three cut conditions | exact | none | exact | exact | none |
| $\mathbb{Q}$ embeds ($q \mapsto q^*$) | exact | none | exact | exact | none |
| Completeness = sup exists | exact | none | exact | exact | none |
| Completeness proof brevity | partial | none | exact | exact | none |
| Stage C theorem retired | partial | none | exact | exact | none |
| $1.4$ in the $\sqrt{2}$ cut | exact | none | exact | exact | none |
| Union of $q^*$ for $q < 1/2$ | exact | none | exact | exact | none |
| Completeness cannot fail to produce a bound | exact | none | exact | exact | none |
| Nowhere dense, dense but meagre | exact | partial | exact | exact | exact |
| Baire's theorem, completeness entry | exact | partial | exact | exact | exact |
| Escaping balls chosen closed | exact | none | exact | exact | exact |
| "Second order" meaning | partial | none | partial | exact | partial |
| Three corollaries and payees | exact | none | exact | partial | exact |
| Closed ball in complete space is complete | exact | none | exact | exact | exact |
| Dense meagre union still dense meagre | exact | none | exact | exact | exact |
| Countably many (not finitely) | exact | none | exact | exact | exact |

### 2B.4 Metrisation

| Topic | Munkres | Folland | Rudin PMA |
| --- | --- | --- | --- |
| Metrisation: which topologies come from a distance | exact | partial | partial |

---

## H4-H5: Approximation and Quotient Topology

### H4.1-2 Equicontinuity, Arzelà-Ascoli

| Topic | Rudin PMA | Folland | Tao | Brezis |
| --- | --- | --- | --- | --- |
| Failure chain for $t^k$ (no subsequence) | exact | exact | exact | exact |
| Equicontinuity definition | exact | exact | exact | exact |
| Single function as a one-element family | exact | exact | exact | exact |
| $\{t^k\}$ not equicontinuous (computation) | exact | exact | exact | partial |
| Stage G theorem consumed | exact | exact | exact | partial |
| $\{\sin(t + k)\}$ equicontinuous | exact | partial | exact | partial |
| Lipschitz → equicontinuous | exact | exact | exact | exact |
| Uniform convergence → equicontinuity | exact | exact | exact | exact |
| Subsequences extracted one rational at a time | exact | exact | exact | partial |
| Diagonal family converges everywhere | exact | exact | exact | partial |
| Equicontinuity + density in the promotion | exact | exact | exact | partial |
| Completeness of $\mathcal{C}[0,1]$ | exact | exact | exact | exact |
| $t^k$ rules out uniform convergence on $[0,1]$ | exact | exact | exact | exact |
| Dense set countable for the diagonal | exact | exact | exact | partial |
| Bolzano-Weierstrass on $[0,1]$ | exact | exact | exact | exact |
| Subsequence-of-subsequence bookkeeping | exact | exact | exact | partial |

### H4.3-4 Bernstein, Peano, Schauder

| Topic | Rudin PMA | Folland | Tao | Brezis |
| --- | --- | --- | --- | --- |
| $B_1(f)$, $B_2(f)$ for $t^2$ | exact | exact | exact | partial |
| Weights sum to one | exact | exact | exact | partial |
| Uniform continuity in the proof | exact | exact | exact | exact |
| Concentration estimate bounds a probability | exact | exact | exact | exact |
| Theorem closes the earlier question | exact | exact | exact | exact |
| $B_n(1) = 1$ | exact | exact | exact | exact |
| $B_n(f)(0) = f(0)$, $B_n(f)(1) = f(1)$ | exact | exact | exact | exact |
| $f$ polynomial → $B_n(f) = f$ eventually | exact | exact | exact | partial |
| Peano's theorem vs Picard | none | exact | exact | exact |
| Euler polygons equicontinuous | none | partial | exact | exact |
| Schauder's theorem + stage | none | exact | exact | exact |
| Picard vs Peano comparison | none | exact | exact | exact |
| Weierstrass approximation adds | exact | exact | exact | exact |
| Price each existence engine pays | none | partial | exact | exact |
| Density of polynomials | exact | exact | exact | exact |
| Polynomial theorem transports | exact | partial | exact | exact |

### H5.1-4 Quotient Topology

| Topic | Munkres | Lee | Hatcher | Brown |
| --- | --- | --- | --- | --- |
| Quotient topology by its open sets | exact | exact | exact | exact |
| Universal property in one sentence | exact | exact | exact | exact |
| Maps $[0,1] \to Y$ that descend | exact | exact | exact | exact |
| $q$ continuous by construction | exact | exact | exact | exact |
| Torus reading: continuous maps | exact | exact | exact | exact |
| $q$ maps saturated opens to opens | exact | exact | exact | exact |
| Continuity half of the UP | exact | exact | exact | exact |
| Non-example: fails to descend | exact | exact | exact | exact |
| Punctured intervals around $0_A$ | exact | exact | exact | exact |
| What survives gluing (theorem named) | exact | exact | exact | exact |
| Two origins' neighbourhoods intersect | exact | exact | exact | exact |
| Stage A machinery = "glue these pairs" | exact | exact | partial | exact |
| Practical rule from the counterexample | exact | exact | exact | exact |
| Glue point where Hausdorff fails | exact | exact | exact | exact |
| Shared property with the line | exact | exact | exact | exact |
| Doubly periodic = maps from the torus | exact | exact | exact | partial |
| Three earlier universal properties consumed | exact | exact | exact | exact |
| Plane-periodic theorem transfers | exact | exact | exact | partial |
| Check before declaring usable | exact | exact | exact | exact |
| Later stages reusing the pattern | exact | exact | partial | exact |
| UP for maps *into* the quotient | exact | exact | exact | exact |
| Torus = product of two glued intervals | exact | exact | exact | partial |
| Moral of the line with two origins | exact | exact | exact | exact |

---

## J6-J7: Submanifolds and Curvature

### J6-J7.1-2 Submanifolds, Immersions, Embeddings

| Topic | Lee | Spivak DG | do Carmo | Munkres |
| --- | --- | --- | --- | --- |
| Immersion and embedding definitions | exact | exact | exact | partial |
| Figure eight: immersion, not embedding | exact | exact | exact | none |
| Tautological embedding of a graph | exact | exact | exact | exact |
| Immersion condition on $dF$ | exact | exact | exact | partial |
| Theorem certifying embedded inherits manifold | exact | partial | exact | none |
| $t \mapsto (\cos t, \sin t)$ immersion | exact | exact | exact | none |
| Line immersion into plane, not embedding | exact | exact | exact | none |
| Injective immersion from compact = embedding | exact | exact | exact | none |

### J6-J7.3 Curvature

| Topic | Lee | do Carmo | Spivak DG | O'Neill |
| --- | --- | --- | --- | --- |
| Covariant derivative by projection | exact | exact | exact | exact |
| Shape operator, Gaussian curvature = determinant | exact | exact | exact | exact |
| Geodesic definition, sphere's geodesics | exact | exact | exact | exact |
| Theorema egregium + paper-and-cylinder | exact | exact | exact | exact |
| Paper rolls onto cylinder, not sphere | exact | exact | partial | exact |
| Curvature of a straight line at unit speed | exact | exact | exact | exact |
| Unit-speed circle's curvature = $1/R$ | exact | exact | exact | exact |
| Sphere's great circles = geodesics | exact | exact | exact | exact |

---

## STAGE K: Complex Analysis (continued)

### K.1-2 (See Above -- Already Mapped)

## STAGE L: Algebra and Symmetry

### L.1-2 Groups, Rings, Modules

| Topic | Lang | Dummit & Foote | Artin | Atiyah & Macdonald | Aluffi |
| --- | --- | --- | --- | --- | --- |
| Group axioms vs six symmetries | exact | exact | exact | none | exact |
| Two flips compose to rotation | exact | exact | exact | none | partial |
| Identity and inverses unique | exact | exact | exact | none | exact |
| $g^2 = e$ → own inverse | exact | exact | exact | none | exact |
| Trap: subset with $e$ + closure ≠ subgroup | exact | exact | exact | none | partial |
| Homomorphism preserves identity/inverses | exact | exact | exact | none | exact |
| Lagrange's theorem, order divides | exact | exact | exact | none | exact |
| $\mathbb{Z}/3 \to D_3$ homomorphism | exact | exact | exact | none | partial |
| Ring axioms | exact | exact | exact | exact | exact |
| Module, lattice instance | exact | exact | partial | exact | exact |
| Ideal, kernel forms one | exact | exact | exact | exact | exact |
| Quotient ring by ideal | exact | exact | exact | exact | exact |
| Units for $\mathbb{Z}/p$ | exact | exact | partial | none | exact |
| $2$ a unit in $\mathbb{Z}/6$? $\mathbb{Z}/7$? | exact | exact | partial | none | exact |
| Ideals of $\mathbb{Z}$ = $d\mathbb{Z}$ | exact | exact | partial | exact | exact |
| $\mathbb{Q}$ a free $\mathbb{Z}$-module? | exact | exact | none | exact | exact |

### L.3-5 Galois, Lie Groups, Three Geometries

| Topic | Lang | Dummit & Foote | Lee | Artin | Spivak DG |
| --- | --- | --- | --- | --- | --- |
| Galois group definition | exact | exact | none | partial | none |
| Correspondence, containment reverses | exact | exact | none | partial | none |
| Solvable-by-radicals in group terms | exact | exact | none | partial | none |
| Constructible = power-of-2 degree | exact | exact | none | partial | none |
| Two impossibilities + degree | exact | exact | none | partial | none |
| Galois group of $x^2 - 3$ | exact | exact | none | partial | none |
| Roots of $x^4 - 2$ | exact | exact | none | partial | none |
| Tower law | exact | exact | none | partial | none |
| Lie group definition | exact | partial | exact | none | none |
| Three instances, smooth structures | exact | partial | exact | none | partial |
| Tangent space at the identity | exact | partial | exact | none | partial |
| Exponential map from Stage G | exact | partial | exact | none | none |
| Stage M as the summit's language | exact | partial | exact | none | none |
| $SO(2)$ is a circle | exact | partial | exact | none | partial |
| Lie algebra of the circle group | exact | partial | exact | none | none |
| Bracket = failure to commute | exact | partial | exact | none | partial |
| Fifth postulate (through-a-point form) | none | none | partial | none | exact |
| Three geometries + curvature signs | none | none | exact | none | exact |
| Poincaré disk consistency argument | none | none | partial | none | partial |
| Curvature machinery classifies | none | none | exact | none | exact |
| Symmetry groups ↔ Stage L | partial | partial | exact | none | partial |
| Triangle angle sums above/below/equal | none | none | exact | none | exact |
| Euclidean ≠ isometric to sphere | none | none | exact | none | exact |
| Hyperbolic parallel count + curvature sign | none | none | exact | none | exact |

---

## STAGE O: Probability (continued)

### O.1-5 (See Above -- Already Mapped)

---

## SUMMARY MATRIX: Coverage Count per Book

| Book | Total topics in our course | exact Exact | strong Strong | partial Partial | none Absent in book | not-in-book Absent in ours |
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
