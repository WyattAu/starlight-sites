"""Topic 3 batch 5: retrofit 12_special-relativity-and-EM-12 (companion page).

Run from repo root: python3 .loop/retrofit-t3-b5.py
"""
import re
from pathlib import Path

D = Path("sites/physics/src/content/docs/3-electromagnetism")


def repair(t):
    t = re.sub(r"(_\{\\text\{[a-zA-Z]+\}) =", r"\1} =", t)
    t = re.sub(r"(_\{\\text\{[a-zA-Z]+\}) ", r"\1} ", t)
    t = re.sub(r"(_\{\\mathrm\{[a-zA-Z]+\}) ", r"\1} ", t)

    def bal(s):
        b = 0
        j = 0
        while j < len(s):
            c = s[j]
            if c == "\\":
                j += 2
                continue
            if c == "{":
                b += 1
            elif c == "}":
                b -= 1
            j += 1
        return b

    lines = t.split("\n")
    for i, l in enumerate(lines):
        guard = 0
        while bal(l) < 0 and guard < 5:
            k = l.rfind("}")
            if k < 0:
                break
            l = l[:k] + l[k + 1:]
            guard += 1
        if l != lines[i]:
            lines[i] = l
        if bal(l) != 0 and ("\\frac" in l or "\\mathbf" in l or "\\text{" in l):
            print(f"  [balance {bal(l):+d}] {l[:90]}")
    return "\n".join(lines)


def insert_hist(t, anchor, marker, text):
    if marker in t:
        print("hist present:", marker[:30])
        return t
    assert anchor in t, "HIST " + anchor[:50]
    return t.replace(anchor, text + "\n\n" + anchor, 1)


def insert_ponder(t, anchor, head, body, spoil):
    if head in t:
        print("ponder present:", head[:30])
        return t
    assert anchor in t, "PONDER " + anchor[:50]
    block = (
        f"**{head}** {body}\n\n"
        '<details class="wn-spoiler">\n<summary>The resolution</summary>\n'
        f'<div class="wn-spoiler-body">\n\n{spoil}\n\n</div>\n</details>\n\n'
    )
    return t.replace(anchor, block + anchor, 1)


def insert_qc(t, qs, ans):
    if ":::note[Quick check]" in t:
        print("QC present")
        return t
    assert len(qs) == 8 and len(ans) == 8
    body = "\n".join(f"{i}. {q}" for i, q in enumerate(qs, 1))
    a = " ".join(f"**{i}.** {x}" for i, x in enumerate(ans, 1))
    block = (
        ":::note[Quick check]\n\n" + body + "\n\n"
        '<details class="wn-spoiler">\n<summary>Answers</summary>\n'
        '<div class="wn-spoiler-body">\n\n' + a + "\n\n</div>\n</details>\n\n:::\n\n"
    )
    marker = "## Cross-References"
    if marker in t:
        return t.replace(marker, block + marker, 1)
    return t.rstrip() + "\n\n" + block


p = D / "12_special-relativity-and-electromagnetism-12.md"
t = p.read_text(encoding="utf-8")
t = repair(t)

t = insert_hist(t, "### 12.1 Covariant Formulation",
    "Minkowski's 1908 geometry gave Maxwell's theory its final classical form",
    "**History.** Minkowski's 1908 geometry gave Maxwell's theory its final classical form: the four equations became one vector equation and one geometric identity, and Minkowski opened his colloquium with the line that space and time by themselves were doomed to fade away. The field's momentum had a stranger afterlife: Feynman's disk, a charged disk above a solenoid, sits perfectly still while the current flows, then spins when the current shuts off, because the momentum was never in the machinery, it was in the fields. And the field angular momentum of a charge-monopole pair, Dirac found in 1931, is quantised in units of hbar over two, which would make every charge in the universe an integer multiple if a single monopole exists anywhere.")
t = insert_ponder(t, "### 12.1 Covariant Formulation",
    "Ponder (attempt the counting).",
    "The tensor $F^{\\mu\\nu}$ is a 4 by 4 matrix, so 16 slots. Attempt the accounting: what does antisymmetry $F^{\\mu\\nu} = -F^{\\nu\\mu}$ delete from the count, what does the zero diagonal delete, and how do the survivors split between $\\mathbf{E}$ and $\\mathbf{B}$? Then attempt the reverse: why could no symmetric object of the same rank carry the fields?",
    "Antisymmetry deletes the 6 pairs above the diagonal (each is the negative of its partner); the zero diagonal deletes 4 more (antisymmetry forces it anyway); survivors: $16 - 6 - 4 = 6$, splitting as 3 electric and 3 magnetic. The reverse: a symmetric tensor cannot mix the fields the way boosts demand, since the boost's minus sign, $\\Lambda$'s off-diagonal $-\\gamma\\beta$, is exactly the antisymmetry at work. Six numbers, one object: the count is the unification made arithmetic.")
t = insert_ponder(t, "### 12.3 Electromagnetic Field Momentum and Angular Momentum",
    "Ponder (attempt the hiding place).",
    "A charged disk sits above a solenoid carrying a steady current. Everything is at rest, yet $\\mathbf{E} \\times \\mathbf{B} \\ne 0$ in the space between: field momentum $\\mathbf{g} = \\varepsilon_0 \\mathbf{E} \\times \\mathbf{B}$ exists in the static configuration. Attempt the bookkeeping: what happens to that momentum when the solenoid's current decays, and what does the disk do?",
    "The decaying current induces an azimuthal $\\mathbf{E}$ (Faraday), which exerts $q\\mathbf{E}$ on the disk's charge: the disk spins up. Its angular momentum is exactly the field angular momentum $\\int \\mathbf{r} \\times \\mathbf{g}\\, d^3r$ that evaporated with the fields: the books balance locally, no torque acted at a distance. The momentum was hiding in the static fields all along, which is the deepest answer to 'where is the momentum': in the fields, and only the field equations keep the ledger.")
t = insert_qc(t,
[
    "(E) From the printed matrix, extract $F^{12}$, $F^{13}$, and $F^{23}$, and state which magnetic component each carries.",
    "(M) Show that $f^\\mu = q F^{\\mu\\nu} u_\\nu$ reduces to $d\\mathbf{p}/dt = q(\\mathbf{E} + \\mathbf{v} \\times \\mathbf{B})$: identify the $\\gamma$ factors and take the non-relativistic limit of the spatial part.",
    "(M) Prove $F^{\\mu\\nu} = -F^{\\nu\\mu}$ directly from the definition $F^{\\mu\\nu} = \\partial^\\mu A^\\nu - \\partial^\\nu A^\\mu$, and count the independent components.",
    "(M) Sort Maxwell's four equations into the two tensor statements, decide which is inhomogeneous (source-carrying) and which is homogeneous, and match the homogeneous one to the dual tensor.",
    "(M) Trap: 'under a Lorentz boost, $\\mathbf{E}$ and $\\mathbf{B}$ each transform separately, like ordinary vectors.' Decide what is wrong, and state what object transforms as a whole.",
    "(M) Apply the dual transformation ($\\mathbf{E} \\to c\\mathbf{B}$, $\\mathbf{B} \\to -\\mathbf{E}/c$) to a plane wave with $\\mathbf{E} = E_0\\hat{\\mathbf{x}}$, $\\mathbf{B} = (E_0/c)\\hat{\\mathbf{y}}$, and decide what kind of transformation this is, given that both invariants survive untouched.",
    "(M) A charge $q$ sits a distance $r$ from a small magnetic dipole $\\mathbf{m}$. Compute the field momentum $\\mathbf{p}_\\text{field} = \\mathbf{m} \\times \\mathbf{E}/c^2$, and decide how anything static can carry momentum.",
    "(H) Synthesise: the charge-monopole field angular momentum $L = qg/(4\\pi)$ quantised in units of $\\hbar/2$ gives Dirac's $eg = n\\hbar/2$. Decide what a single confirmed monopole would do to charge quantisation, and why the classical theory cannot deliver that conclusion alone.",
],
[
    "$F^{12} = -B_z$, $F^{13} = +B_y$, $F^{23} = -B_x$ in the printed convention: the magnetic components live in the spatial block, and each off-diagonal slot is one signed field component.",
    "The spatial part is $f^i = q(F^{i0}u_0 + F^{ij}u_j) = q\\gamma(E_i + (\\mathbf{v} \\times \\mathbf{B})_i)$; dividing the force rate by $\\gamma$ to get $d\\mathbf{p}/dt$ leaves $q(\\mathbf{E} + \\mathbf{v} \\times \\mathbf{B})$: the three-force survives as the $\\gamma \\to 1$ shadow of a four-force.",
    "Swapping $\\mu$ and $\\nu$ exchanges the two terms: $F^{\\nu\\mu} = \\partial^\\nu A^\\mu - \\partial^\\mu A^\\nu = -F^{\\mu\\nu}$. Count: $16 - 4$ diagonal (forced zero) $- 6$ mirrored pairs $= 6$ independent, three electric and three magnetic.",
    "Inhomogeneous: $\\partial_\\mu F^{\\mu\\nu} = \\mu_0 J^\\nu$, carrying Gauss and Ampere-Maxwell: sources appear. Homogeneous: $\\partial_\\mu \\tilde{F}^{\\mu\\nu} = 0$, carrying Faraday's law and the no-monopole condition: pure geometry, no sources, the dual tensor's job.",
    "Wrong: they are the rows and columns of one tensor, and a boost mixes them the way a rotation mixes x and y. $F^{\\mu\\nu}$ transforms as a whole, $F' = \\Lambda F \\Lambda^T$; a pure electric field in one frame is generically a mixture in every other, as the invariants classify.",
    "The transformed fields are $\\mathbf{E}' = c\\mathbf{B} = E_0\\hat{\\mathbf{y}}$ and $\\mathbf{B}' = -\\mathbf{E}/c = -(E_0/c)\\hat{\\mathbf{x}}$: the wave's polarisation rotates by a quarter turn and reverses. Both invariants stay zero, so this is a symmetry of null fields, the duality rotation: physically distinct only if monopoles existed to break it.",
    "$\\mathbf{p}_\\text{field} = \\mathbf{m} \\times \\mathbf{E}/c^2 = \\mu_0 q(\\mathbf{m} \\times \\hat{\\mathbf{r}})/(4\\pi r^2)$, nonzero despite total stasis: the crossed static fields carry momentum density $\\varepsilon_0 \\mathbf{E} \\times \\mathbf{B}$. Static momentum is fine because momentum conservation counts the fields, not only the machinery.",
    "One confirmed monopole would force every charge in the universe to $eg = n\\hbar/2$: charge quantisation explained rather than observed. The classical theory supplies the angular momentum $L = qg/4\\pi$ but not the quantisation: the $\\hbar/2$ enters from quantum mechanics, so the conclusion is a quantum flag planted in a classical chapter, and no monopole has ever been found.",
])
p.write_text(t, encoding="utf-8")
print("12_special-relativity done")
