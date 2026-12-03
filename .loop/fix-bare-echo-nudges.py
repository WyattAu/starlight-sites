"""Batch 16: bare-answer extensions, echo-answer rephrases, nudge layers.

- BARE: answers shorter than 60 chars gain a mechanism clause (rule 7).
- ECHO: answers sharing a 10-gram run with the page body are reworded
  (rule 5), keeping trap vocabulary where present (rule 4).
- NUDGE: the six files still missing the hint layer (rule 9) get a
  born-4c-style "Nudges (slots X and Y)" layer for their two hardest
  slots, inserted before the first Answers spoiler in the first block.

All replacements are exact-string matches; failures are reported.

Run from repo root: python3 .loop/fix-bare-echo-nudges.py
"""
import sys
from pathlib import Path

M = "sites/mathematics/src/content/docs/17-core-course/"
P = "sites/physics/src/content/docs/"

# (path, old, new) -- exact string replacement, first occurrence only.
FIXES = [
    # ---- bare: 1a-categories ----
    (M + "1a-categories.md",
     'The identity function $\\operatorname{id}_A$.',
     'The identity arrow $\\operatorname{id}_A$: composing it with any\nmorphism returns that morphism unchanged.'),
    (M + "1a-categories.md",
     'Exactly one (Theorem 1.1).',
     'Exactly one (Theorem 1.1): two candidate identities must compose\nto each other, so they coincide.'),
    # ---- bare: 3a-manifolds ----
    (M + "3a-manifolds.md",
     "$h(a)\\, g'(a) + g(a)\\, h'(a)$ (Proposition 1.2).",
     "$h(a)\\, g'(a) + g(a)\\, h'(a)$ (Proposition 1.2): the product rule\nlives in the algebra's derivation, independent of coordinates."),
    # ---- bare: 3c-forms ----
    (M + "3c-forms.md",
     'When j occurs in I (a repeated row).',
     'When $j$ already occurs in $I$ (a repeated row): antisymmetry\nmakes the two factors equal, and equal rows give determinant zero.'),
    (M + "3c-forms.md",
     'Pairwise coefficient products times the basis wedges.',
     'Pairwise coefficient products landing on the merged index, times\nthe corresponding basis wedges: each output coefficient sums the\nproducts of matching inputs.'),
    # ---- bare: stage-a-reasoning ----
    (M + "stage-a-reasoning.md",
     'None: $P \\to Q$ is false exactly in row\n(T, F).',
     'None beyond that single row: $P \\to Q$ fails in exactly one\nassignment, (T, F), where a true antecedent meets a false consequent.'),
    (M + "stage-a-reasoning.md",
     'Eight: every\nassignment of T/F to the three propositions.',
     'Eight: one row per assignment of T/F across the three\npropositions, and $2^3 = 8$ exhausts the possibilities.'),
    # ---- bare + echo: stage-b-counting (well-ordering) ----
    (M + "stage-b-counting.md",
     'Every nonempty set of counting numbers has\na least element.',
     'Well-ordering: any nonempty collection of counting numbers\ncontains a smallest member, which is why infinite-descent arguments\nmust terminate.'),
    (M + "stage-b-counting.md",
     'Base $P(0)$; hypothesis $P(n)$; step $P(n) \\to P(S(n))$.',
     'Base $P(0)$ seeds the chain; the hypothesis $P(n)$ is assumed for\nthe induction; the step $P(n) \\to P(S(n))$ extends it to every\nsuccessor.'),
    # ---- bare: stage-c-expanding-the-line ----
    (M + "stage-c-expanding-the-line.md",
     '$[(8, 9)]$, which behaves as $-1$: it is $-[(1, 0)]$.',
     '$[(8, 9)]$, which behaves as $-1$: adding it to $[(1, 0)]$ gives\nthe zero class by the recognition rule.'),
    (M + "stage-c-expanding-the-line.md",
     '$2 + 10 = 12 = 7 + 5$: equal classes, both meaning $3$.',
     '$2 + 10 = 12 = 7 + 5$: the recognition rule $a + d = c + b$\nholds, so both pairs name the same integer.'),
    # ---- bare: stage-d-the-continuum ----
    (M + "stage-d-the-continuum.md",
     'Nonempty, proper, downward closed, no greatest element.',
     'Nonempty, proper, downward closed, and without a greatest element:\nthe four clauses together rule out $\\emptyset$, all of $\\mathbb{Q}$,\nand any set that would fake a bound from above.'),
    # ---- bare: stage-e-completing-algebra ----
    (M + "stage-e-completing-algebra.md",
     '$(0, 1) \\times (0, 1) = (0 - 1, 0 + 0) =\n(-1, 0)$.',
     '$(0, 1) \\times (0, 1) = (0 - 1, 0 + 0) =\n(-1, 0)$: the forced rule reproduces $i^2 = -1$.'),
    (M + "stage-e-completing-algebra.md",
     'Componentwise addition commutes componentwise.',
     'Componentwise addition commutes because each coordinate is added\nindependently inside $\\mathbb{R}$, where commutativity already lives.'),
    # ---- bare: stage-i-measure ----
    (M + "stage-i-measure.md",
     '$\\mu(A) := |A|$ (counting measure): total mass $3$.',
     '$\\mu(A) := |A|$ (counting measure): each of the three atoms\ncarries mass $1$, and finite additivity sums them to $3$.'),
    # ---- bare: stage-k-complex-analysis ----
    (M + "stage-k-complex-analysis.md",
     '$u_x = v_y$ and $u_y = -v_x$.',
     '$u_x = v_y$ and $u_y = -v_x$: the Cauchy-Riemann equations, read\noff the Jacobian of a holomorphic map.'),
    # ---- bare: 2_generalised-coordinates ----
    (P + "1-classical-mechanics/2_generalised-coordinates-and-constraints.md",
     'Two: latitude and longitude on the sphere.',
     'Two: latitude and longitude suffice, because the constraint\nsurface (the sphere) is two-dimensional.'),
    # ---- bare: d2-keplers-laws ----
    (P + "course/d2-keplers-laws.md",
     '$v_p/v_a = r_a/r_p = 3$: three times\nfaster at perihelion.',
     '$v_p/v_a = r_a/r_p = 3$: equal areas in equal times force the\nspeed to vary inversely with the radius, so perihelion motion runs\nthree times faster than aphelion.'),
    # ---- echo: 2b-completeness ----
    (M + "2b-completeness-and-metrisation.md",
     'Given $\\varepsilon = 1$: there is $N$ with $d(x_m, x_n) < 1$\nfor all $m, n > N$. The tail is bounded (within $1$ of $x_{N+1}$),\nand the finitely many earlier terms have a maximum distance from\n$x_{N+1}$: the whole sequence sits in a ball of radius that maximum\nplus $1$. Two steps: tails are Cauchy-bounded, finite sets are\nbounded.',
     'Set radius $1$: past some index $N$, all pairwise distances drop\nbelow $1$, so the tail fits inside a ball of radius $1$ about\n$x_{N+1}$; the finitely many earlier terms contribute a finite\nmaximum distance, and the larger radius covers the entire sequence.\nThe argument runs in two moves: bound the Cauchy tail first, then\nabsorb the finite head.'),
    # ---- echo: 3d-stokes (head only; trap tail stays) ----
    (M + "3d-stokes.md",
     'An orientation of $V$ is a choice of one of the two connected\ncomponents of its set of ordered bases, under positive-determinant\nequivalence.',
     'Orienting $V$ amounts to picking which connected component of the\nordered-basis set (modulo positive-determinant equivalence) counts\nas the positive one.'),
    # ---- echo: stage-d-the-continuum (4 items) ----
    (M + "stage-d-the-continuum.md",
     'The cut $\\{r : r < q\\}$; every rational law holds in its cut, so the embedding is faithful.',
     'The cut $q^* = \\{r : r < q\\}$; because each rational law translates into an identity between the corresponding cuts, the copy is faithful.'),
    (M + "stage-d-the-continuum.md",
     'Every nonempty bounded-above set of cuts has a least upper bound; the supremum is the union of the set.',
     'Any nonempty family of cuts with an upper bound has a supremum, given by the union of its members.'),
    (M + "stage-d-the-continuum.md",
     'Dedekind\'s definition made "least upper bound" mean "the union of the cuts", and unions of downward-closed proper sets are themselves cuts.',
     'Dedekind\'s move turned the supremum into a set operation: uniting downward-closed proper sets that lack a greatest member yields another such set, so completeness becomes closure under unions.'),
    (M + "stage-d-the-continuum.md",
     'The union is $\\{r \\in \\mathbb{Q} : r < 1/2\\}$ (every member of a $q^*$ with $q < 1/2$ is itself below $1/2$, and every $r < 1/2$ lies in some $q^*$ by density): the cut $(1/2)^*$, the real we call one half.',
     'The union collapses to $\\{r \\in \\mathbb{Q} : r < 1/2\\}$: membership below $1/2$ is downward closed inside any $q^*$ having $q < 1/2$, while density guarantees each rational under $1/2$ appears in one of them. The result is the cut $(1/2)^*$, the real named one half.'),
    (M + "stage-d-the-continuum.md",
     'The union contains every member of the set by construction: $\\sigma \\supseteq \\alpha$ for each $\\alpha \\in T$ is exactly what union means, so being an upper bound is not an extra fact to verify but the definition read aloud.',
     '$\\sigma \\supseteq \\alpha$ for each $\\alpha \\in T$ holds by how unions work, not by a check: containing all members is the meaning of the union, so the upper-bound property arrives free with the construction.'),
    # ---- echo: stage-e-completing-algebra ----
    (M + "stage-e-completing-algebra.md",
     'On $\\mathbb{Z}/2$ they define the same function but have\ndifferent degrees: identity is syntactic (coefficients), not\nbehavioural.',
     'Over $\\mathbb{Z}/2$ the two agree as functions yet carry unequal\ndegrees: degree belongs to the coefficient syntax, never to the\nvalue table.'),
    # ---- echo: stage-g-euclidean-analysis ----
    (M + "stage-g-euclidean-analysis.md",
     'For every $\\varepsilon > 0$ there exists $N$ such that for\nall $k \\geq N$: $|a_k - L| < \\varepsilon$.',
     'Past an index $N$ chosen after $\\varepsilon$, every remaining term\nsits within $\\varepsilon$ of $L$: formally $|a_k - L| < \\varepsilon$\nfor all $k \\geq N$.'),
    # ---- echo: 4_hamiltonian-mechanics (head only) ----
    (P + "1-classical-mechanics/4_hamiltonian-mechanics.md",
     "Conjugate momentum p = partial L / partial q-dot; Hamilton's equations: q-dot = partial H / partial p, p-dot = -partial H / partial q.",
     "Momentum conjugate to a coordinate is $\\partial L/\\partial\\dot{q}$, and Hamilton's pair reads $\\dot{q} = \\partial H/\\partial p$, $\\dot{p} = -\\partial H/\\partial q$."),
    # ---- echo: 4_fermi-gas ----
    (P + "2-thermal-physics/4_fermi-gas-at-finite-temperature.md",
     'Active fraction $kT/E_F = 0.026/7.0 \\approx 0.4\\%$: only\nelectrons within $kT$ of the Fermi surface have empty states within\nreach of a thermal kick, the rest are locked below by filled states.\n"Active" means: able to absorb a thermal quantum, which is the only\nway to contribute to heat capacity.',
     'The thermally mobile slice is $kT/E_F = 0.026/7.0 \\approx 0.4\\%$:\nan electron can only move if an empty state awaits it, and solely\nthose within $kT$ of the surface have one reachable, since everything\nbeneath is already occupied. "Active" here means able to absorb a\nthermal quantum, the sole channel feeding heat capacity.'),
    # ---- echo: l3-nuclei (reword the trap tail that mirrored the body) ----
    (P + "course/l3-nuclei-binding-decay-and-half-lives.md",
     '$\\lambda = \\ln 2/5730 \\approx 1.21\\times10^{-4}\\,\n\\text{yr}^{-1}$, about one decay per $8{,}270$ years for any given\nnucleus: the per-nucleus rate is the slow thing, the population\nstatistic is the sharp one. The tempting shortcut is predicting an individual nucleus\'s decay time; the error is that decay is probabilistic per nucleus, and the half-life is a population statistic, not a stopwatch.',
     '$\\lambda = \\ln 2/5730 \\approx 1.21\\times10^{-4}\\,\n\\text{yr}^{-1}$, about one decay per $8{,}270$ years for any given\nnucleus: the per-nucleus rate is the slow thing, the population\nstatistic is the sharp one. The tempting error is waiting for one\nparticular nucleus to decay on schedule; decay is stochastic case by\ncase, and only the ensemble obeys the exponential clock.'),
    # ---- echo: 2_electrostatics ----
    (P + "3-electromagnetism/2_electrostatics.mdx",
     '$\\nabla^2 U = 0$ in the volume, $U = 0$ on the boundary; Green\'s first identity gives $\\int_{\\mathcal{V}} |\\nabla U|^2\\, dV = \\oint_{\\mathcal{S}} U (\\partial U/\\partial n)\\, dA = 0$. The integrand is nonnegative, so $\\nabla U \\equiv 0$: $U$ is constant, and the zero boundary value fixes the constant at zero.',
     '$\\nabla^2 U = 0$ holds throughout the volume and $U$ vanishes on\nthe boundary; applying Green\'s first identity produces\n$\\int_{\\mathcal{V}} |\\nabla U|^2\\, dV = \\oint_{\\mathcal{S}} U\n(\\partial U/\\partial n)\\, dA = 0$. The integrand cannot go negative,\nforcing $\\nabla U \\equiv 0$: $U$ is constant, and the zero boundary\nvalue pins that constant at zero.'),
]

# (path, slots, nudge_slot_x, nudge_slot_y) -- inserted before the first
# Answers spoiler inside the first Quick check block.
NUDGES = [
    (M + "1a-categories.md", "slots 4 and 5",
     "Slot 4: suppose one object carries two identity arrows; compose each\nwith a third arrow and let the identity laws force them equal.",
     "Slot 5: the type signature is bookkeeping, not decoration; it says a\ncomposable pair must meet at a shared object, with codomain of the\nsecond matching domain of the first."),
    (M + "1b-linear-algebra.md", "slots 3 and 4",
     "Slot 3: the exchange lemma swaps one spanning vector for another\nwithout shrinking the span; the argument lives on a single dependency.",
     "Slot 4: run the exchange lemma both ways between two minimal spanning\nlists; neither can be longer than the other, so their lengths agree."),
    (M + "3a-manifolds.md", "slots 3 and 5",
     "Slot 3: partials probe coordinate directions only; differentiability\ncontrols the limit along every path, so hunt for a two-path\ncounterexample.",
     "Slot 5: the algebraic derivative makes smoothness a closure property;\nsums and products of polynomials never leave the class, no limits\nneeded."),
    (M + "3c-forms.md", "slots 4 and 5",
     "Slot 4: evaluate a general k-form on increasing tuples and show each\ncoefficient is forced; uniqueness of the extraction does the work.",
     "Slot 5: multiply out on basis wedges and collect by the merged\nincreasing index; the sorting sign tracks the reordering."),
    (P + "3-electromagnetism/2_electrostatics.mdx", "slots 6 and 8",
     "Slot 6: assume two solutions, subtract, and hand the difference to\nGreen's first identity; the boundary term vanishes by the data.",
     "Slot 8: expand in multipoles; neutrality kills the monopole term and\nthe dipole leads the far field."),
    (M + "stage-e-completing-algebra.md", "slots 7 and 8",
     "Slot 7: multiply term by term and collect by total degree; the\ncoefficient pattern is convolution, and commutativity of\nmultiplication is the mirror identity.",
     "Slot 8: compare $0$ with $x \\cdot 0$ as polynomials; the degree\naxioms must exclude the zero polynomial or additivity of degree\nbreaks."),
]

ANCHOR = '<details class="wn-spoiler">\n<summary>Answers</summary>'


def apply_fixes():
    ok = fail = 0
    for path, old, new in FIXES:
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        n = t.count(old)
        if n < 1:
            print(f"MISS {p.name}: {old[:50]!r}...")
            fail += 1
            continue
        p.write_text(t.replace(old, new, 1), encoding="utf-8")
        ok += 1
    print(f"fixes applied: {ok}, missed: {fail}")
    return fail


def apply_nudges():
    ok = fail = 0
    for path, slots, nx, ny in NUDGES:
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        idx = t.find(":::note[Quick check]")
        if idx < 0:
            print(f"MISS {p.name}: no block")
            fail += 1
            continue
        close = t.find("\n:::", idx)
        block = t[idx:close]
        anchor_pos = block.find(ANCHOR)
        if anchor_pos < 0:
            print(f"MISS {p.name}: no answers anchor in first block")
            fail += 1
            continue
        layer = (
            '<details class="wn-spoiler">\n'
            f'<summary>Nudges ({slots})</summary>\n'
            '<div class="wn-spoiler-body">\n\n'
            + nx + "\n\n" + ny + "\n\n</div>\n</details>\n\n"
        )
        abs_pos = idx + anchor_pos
        t = t[:abs_pos] + layer + t[abs_pos:]
        p.write_text(t, encoding="utf-8")
        ok += 1
    print(f"nudge layers inserted: {ok}, missed: {fail}")
    return fail


if __name__ == "__main__":
    f1 = apply_fixes()
    f2 = apply_nudges()
    sys.exit(1 if (f1 or f2) else 0)
