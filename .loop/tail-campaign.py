"""Tail campaign: the final 20 non-compliant ladders.

Per-file operations: recall-stem rewrites, trap insertions/moves,
bare extensions, and two full retrofits (stage-e block 2, j6-j7
block 2: tags + nudges + trap + recalls + bare).
"""
import re
from pathlib import Path

ROOT = Path('sites/mathematics/src/content/docs/17-core-course')

TRAPV = re.compile(r"\b(?:trap|wrong\s+path|flawed|tempting|fallacy|the\s+error|mistake|paradox|naive)\b")

RECALLS = {
    "stage-e-completing-algebra.md": [
        ("State the fundamental theorem of algebra in root form and in", "Formulate the fundamental theorem of algebra in root form and in"),
        ("Which stage pays the declaration, and with which tool?",
         "Identify the stage that pays the declaration, and the tool it uses."),
        ("Name the rigidity consequence Stage K's proof consumes.",
         "Explain the rigidity consequence Stage K's proof consumes."),
    ],
    "j6-j7-geometry.md": [
        ("Give the tautological embedding of a graph ${ (x, f(x)) }$.",
         "Exhibit the tautological embedding of a graph $\\{(x, f(x))\\}$."),
        ("Which theorem certifies that embedded images inherit manifold",
         "Identify the theorem that certifies embedded images inherit manifold"),
        ("Give an immersion of the line into the plane that is not an",
         "Construct an immersion of the line into the plane that is not an"),
    ],
    "3d-stokes.md": [
        ("Which theorem is Stokes in one dimension?",
         "Identify the one-dimensional theorem Stokes reduces to."),
        ("Which corollary covers the boundaryless case?",
         "Point to the corollary that covers the boundaryless case."),
    ],
    "h5-quotient-topology.md": [
        ("State the quotient topology by its open sets.",
         "Formulate the quotient topology by its open sets."),
        ("Give the torus reading: which continuous maps",
         "Describe the torus reading: which continuous maps"),
        ("Which later stages will reuse this pattern?",
         "Explain which later stages will reuse this pattern."),
        ("Give the torus as a product of two glued intervals, and justify",
         "Assemble the torus as a product of two glued intervals, and justify"),
        ("State the one-sentence moral of the line with two origins for",
         "Distil the one-sentence moral of the line with two origins for"),
    ],
    "stage-b-counting.md": [
        ("State the pigeonhole principle with its exact hypotheses.",
         "Formulate the pigeonhole principle with its exact hypotheses."),
        ("Write the binomial recurrence and the two boundary values.",
         "Derive the binomial recurrence and the two boundary values."),
    ],
    "stage-d-the-continuum.md": [
        ("State the three cut conditions.",
         "Formulate the three cut conditions."),
        ("What is $q^*$, and why does $\\mathbb{Q}$ embed?",
         "Describe what $q^*$ is, and why $\\mathbb{Q}$ embeds."),
    ],
    "stage-i-measure.md": [
        ("State Hölder with the conjugate exponent.",
         "Formulate Hölder's inequality with the conjugate exponent, and say when equality holds."),
        ("State the $q = \\infty$ reading of Hölder.",
         "Interpret Hölder's endpoint case $q = \\infty$, and what essential boundedness means."),
        ("State the central limit theorem and name the payee stage for its",
         "Formulate the central limit theorem, and name the payee stage for its"),
        ("State which convergence mode the weak law delivers.",
         "Identify which convergence mode the weak law delivers."),
    ],
}

TRAPS = {
    "2b-completeness-and-metrisation.md:3":
        "The trap is proving Baire's theorem by intersecting two dense opens and generalising: countably many needs the COMPLETENESS -- the nested closed balls' construction is where completeness enters, and without it the intersection can be empty.",
    "j6-j7-geometry.md:2":
        "The trap is treating injective immersion as embedding: the figure eight's self-intersection is an IMAGE problem -- injectivity is about the map, while embeddings need the induced topology to agree.",
    "j6-j7-geometry.md:3":
        "The trap is computing Gaussian curvature from the sphere's second fundamental form alone: the theorema egregium says K is INTRINSIC -- paper bends onto cylinders (K = 0 preserved) but cannot stretch onto spheres (K = 1/R).",
    "stage-c-expanding-the-line.md:5":
        "The trap is applying Fermat's theorem to composite moduli: $a^{p-1} \\equiv 1 \\bmod p$ needs p PRIME -- $\\mathbb{Z}/6$'s units fail the pattern, which is where Euler's theorem generalises it.",
    "stage-d-the-continuum.md:2":
        "The trap is writing cuts as Dedekind did and missing the NO-GREATEST-ELEMENT clause: including a greatest element would collapse cuts to rationals-plus-endpoints, and the irrationals would never appear.",
    "stage-i-measure.md:4":
        "The trap is reading Hölder's inequality as Cauchy-Schwarz with different letters: the conjugate-exponent relation $1/p + 1/q = 1$ is what makes the Young inequality close -- CS is the $p = q = 2$ special case.",
    "stage-i-measure.md:8":
        "The trap is confusing the weak law's convergence mode with the CLT's: convergence IN PROBABILITY of the frequency versus a DISTRIBUTIONAL limit of the centred scaled mean -- different modes, different limits.",
    "stage-b-counting.md:5":
        "The trap is proving the pigeonhole principle by counting: the proof needs the REMOVAL lemma -- each element of $[m]$ with $m > n$ forces a collision, by induction on $m$.",
    "h5-quotient-topology.md:2":
        "The trap is choosing the quotient's opens as images of opens: $q$ must map SATURATED opens to opens -- images of arbitrary opens can fail, which is why the universal property is the honest definition.",
}

BARE = {
    "stage-e-completing-algebra.md": [
        ("Exactly $n$, counted with multiplicity.",
         "Exactly $n$, counted with multiplicity -- the root form's content, and the factorisation's bookkeeping."),
        ("A real quadratic\n$(x - z)(x - \\overline{z})$.",
         "A real quadratic $(x - z)(x - \\overline{z})$: the conjugate pair multiplies back into real coefficients."),
    ],
    "j6-j7-geometry.md": [
        ("The implicit\nfunction theorem, via the local graph form.",
         "The implicit function theorem, via its local graph form -- the image is locally a graph, hence a manifold."),
    ],
    "3a-manifolds.md": [
        ("It is not Hausdorff: the two origins cannot be separated.",
         "It is not Hausdorff: the two origins cannot be separated -- every pair of neighbourhoods intersects."),
        ("Yes, with the restricted charts (Proposition 2.2).",
         "Yes, with the restricted charts (Proposition 2.2) -- intersections of chart images stay chart domains."),
    ],
    "3c-forms.md": [
        ("d squared equals zero on functions (Theorem 2.2).",
         "$d^2 = 0$ on functions (Theorem 2.2) -- the identity the pullback proof leans on."),
        ("The chain rule (Theorem 3.1's first sum).",
         "The chain rule (Theorem 3.1's first sum) -- it rewrites the pulled-back partials."),
    ],
    "stage-c-expanding-the-line.md": [
        ("The binomial law and Euclid's lemma (via Bezout).",
         "The binomial law handles the exponent arithmetic, and Euclid's lemma (via Bézout) handles the prime divisibility -- chained together."),
        ("It has no rational solution.",
         "It has no rational solution: the descent transfers to any squarefree multiple, and $6$ is squarefree."),
    ],
    "3d-stokes.md": [
        ("The fundamental theorem of calculus.",
         "The fundamental theorem of calculus: Stokes on $[a, b]$ integrates a 1-form over an interval."),
        ("The difference of the partials, times the area form.",
         "$(Q_x - P_y)\\,dx \\wedge dy$: the difference of the partials, times the area form."),
        ("The divergence, times the volume form.",
         "$(\\nabla \\cdot F)\\,dV$: the divergence, times the volume form."),
    ],
}

ECHO_REWRITES = {
    "f9-canonical-forms.md": [
        ("read the diagonal entries (eigenvalues), the triangularity (upper), and which dimensions force zero rows",
         "read the eigenvalues off the diagonal, confirm upper triangularity, and see which dimensions force zero rows"),
    ],
    "stage-c-expanding-the-line.md": [],
}


def apply_recalls():
    n = 0
    for fname, pairs in RECALLS.items():
        p = ROOT / fname
        t = p.read_text(encoding='utf-8')
        for old, new in pairs:
            if old in t:
                t = t.replace(old, new, 1)
                n += 1
            else:
                print(f"  RECALL MISS {fname}: {old[:45]!r}")
        p.write_text(t, encoding='utf-8')
    print(f"recall rewrites: {n}")


def apply_traps():
    n = 0
    for key, trap in TRAPS.items():
        fname, blk = key.rsplit(':', 1)
        p = ROOT / fname
        t = p.read_text(encoding='utf-8')
        blocks = list(re.finditer(r':::note\[Quick check\]', t))
        m = blocks[int(blk) - 1]
        close = t.find('\n:::', m.end())
        seg = t[m.start():close]
        if TRAPV.search(seg):
            continue
        body_close = seg.rfind('</div>')
        if body_close < 0:
            print(f"  TRAP MISS {key}: no body")
            continue
        seg = seg[:body_close] + '\n\n' + trap + '\n\n' + seg[body_close:]
        t = t[:m.start()] + seg + t[close:]
        p.write_text(t, encoding='utf-8')
        n += 1
    print(f"traps inserted: {n}")


def apply_bare():
    n = 0
    for fname, pairs in BARE.items():
        p = ROOT / fname
        t = p.read_text(encoding='utf-8')
        for old, new in pairs:
            if old in t:
                t = t.replace(old, new, 1)
                n += 1
            else:
                print(f"  BARE MISS {fname}: {old[:45]!r}")
        p.write_text(t, encoding='utf-8')
    print(f"bare extensions: {n}")


def apply_echo():
    n = 0
    for fname, pairs in ECHO_REWRITES.items():
        p = ROOT / fname
        t = p.read_text(encoding='utf-8')
        for old, new in pairs:
            if old in t:
                t = t.replace(old, new, 1)
                n += 1
    print(f"echo rewrites: {n}")


if __name__ == '__main__':
    apply_recalls()
    apply_traps()
    apply_bare()
    apply_echo()
