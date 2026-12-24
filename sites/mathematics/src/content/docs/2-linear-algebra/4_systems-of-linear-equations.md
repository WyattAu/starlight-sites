---

date: 2026-07-23T21:57:32+01:00
title: "Systems of Linear Equations"
tags:
  - Mathematics
  - University
description: "Systems of linear equations: Gaussian elimination, existence and uniqueness, LU decomposition, partial pivoting, least squares, and the geometry of what elimination actually does. Every outcome is one of three -- no solution, one solution, or infinitely many -- and row reduction tells you which. With recall prompts, counterexamples by name and interleaving problems. Tier U."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "2 Linear Algebra", "url": "https://mathematics.wyattau.com/2-linear-algebra"}, {"name": "4_systems Of Linear Equations", "url": "https://mathematics.wyattau.com/2-linear-algebra/systems-of-linear-equations"}]
}
</script>

## Recall prompts

Attempt these from memory *before* reading.

- What are the three possible outcomes for a linear system?
- What does it [mean](/glossary/) for a [matrix](/glossary/) to be in row echelon form? Reduced form?
- What does pivoting protect against, and why is it needed at all?
- State the [rank](/glossary/)-nullity theorem and say what it predicts for an $m \times n$
  system.
- When is the least-squares solution the right answer?

Check your answers against the text. Prompt 2 is the practical core: every
claim about existence and uniqueness in this page is read off a row echelon
form, so knowing what you are allowed to conclude from one is the skill.

## Motivation: elimination is a change of basis, not an algorithm

Gaussian elimination is usually taught as a procedure with steps. It is better
understood as applying a [sequence](/glossary/) of *invertible* row operations, each of which
is multiplication by a simple matrix.

$$
E_k \cdots E_2 E_1 A = U
$$

Each $E_i$ is invertible, so the product $E_k \cdots E_1$ is invertible, and an
invertible map does not change the solution set. **That is why elimination is
allowed to work at all**: every row operation produces a system with exactly
the same solutions.

Reading the product the other way gives the LU decomposition:

$$
A = (E_k \cdots E_1)^{-1} U = LU,
$$

where $L$ is lower triangular with the multipliers on its entries. So LU is
not a separate technique from elimination -- it is the elimination *recorded*,
which is why factoring once and solving many times is cheaper than eliminating
from scratch for every right-hand side.

**Why pivoting is needed.** Dividing by a pivot that is small -- or zero -- is
what breaks elimination. Swapping rows to bring the largest available entry to
the pivot position costs nothing and avoids dividing by something tiny. In
exact arithmetic it is unnecessary; in floating point it is the difference
between an answer and noise, because a tiny pivot amplifies rounding error
into every entry below it.

### 4.1 Gaussian Elimination

A system of $m$ linear equations in $n$ unknowns can be written as $A\mathbf{x} = \mathbf{b}$ Where
$A \in \mathcal{M}_{m \times n}(\mathbb{R})$, $\mathbf{x} \in \mathbb{R}^n$ And
$\mathbf{b} \in \mathbb{R}^m$.

**Gaussian elimination** transforms the augmented matrix $[A \mid \mathbf{b}]$ into **row echelon
Form** (REF) using elementary row operations:

1. Swap two rows ($R_i \leftrightarrow R_j$).
2. Multiply a row by a non-zero scalar ($R_i \to \alpha R_i$).
3. Add a multiple of one row to another ($R_i \to R_i + \alpha R_j$).

A matrix is in REF if:

- All zero rows are at the bottom.
- The leading entry (pivot) of each non-zero row is strictly to the right of the pivot above.
- All entries below a pivot are zero.

**Reduced row echelon form** (RREF) additionally requires:

- Each pivot is 1.
- Each pivot is the only non-zero entry in its column.

**Theorem 4.1.** Every matrix has a unique RREF. Two matrices are row-equivalent if and only if they
Have the same RREF.

### 4.2 Existence and Uniqueness

**Theorem 4.2 (Rouché--Capelli).** The system $A\mathbf{x} = \mathbf{b}$ is consistent (has at least
one Solution) if and only if

$$
\mathrm{rank}(A) = \mathrm{rank}([A \mid \mathbf{b}])
$$

If consistent, the solution set has $\dim(\mathrm{null}(A))$ free parameters, where
$\dim(\mathrm{null}(A)) = n - \mathrm{rank}(A)$.

_Proof._ Let the RREF of $[A \mid \mathbf{b}]$ have $r = \mathrm{rank}(A)$ pivots in the coefficient
Columns. The system is inconsistent if and only if the last non-zero row is $[0 \cdots 0 \mid 1]$
which occurs precisely when the augmented column contains a pivot, i.e., when
$\mathrm{rank}([A \mid \mathbf{b}]) \gt r$.

If consistent, the $r$ pivot variables are determined by the $n - r$ free variables, yielding
$n - \mathrm{rank}(A)$ degrees of freedom. $\blacksquare$

### 4.3 LU Decomposition

An **LU decomposition** of $A \in \mathcal{M}_{n \times n}(\mathbb{R})$ writes $A = LU$ where $L$ is
Lower triangular with 1s on the diagonal, and $U$ is upper triangular.

**Theorem 4.3.** If Gaussian elimination can be performed on $A$ without row exchanges, then $A$
Admits an LU decomposition.

**Algorithm.** Store the multipliers $m_{ij}$ (used to eliminate entry $a_{ij}$) in the lower
Triangular portion. The resulting upper triangular matrix is $U$ And the multipliers form $L$.

**Worked Example.** Find the LU decomposition of

$$
A = \begin{pmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{pmatrix}
$$

<details>
<summary>Solution</summary>

Step 1: Eliminate below $a_{11}$. $m_{21} = 4/2 = 2$, $m_{31} = 8/2 = 4$.

$$
\begin{pmatrix} 2 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 3 & 5 \end{pmatrix}
$$

Step 2: Eliminate below $a_{22}$. $m_{32} = 3/1 = 3$.

$$
U = \begin{pmatrix} 2 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{pmatrix}
$$

$$
L = \begin{pmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 4 & 3 & 1 \end{pmatrix}
$$

Verify: $LU = \begin{pmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{pmatrix} = A$. $\blacksquare$

</details>

To solve $A\mathbf{x} = \mathbf{b}$ First solve $L\mathbf{y} = \mathbf{b}$ (forward substitution),
Then $U\mathbf{x} = \mathbf{y}$ (back substitution).

### 4.4 Gaussian Elimination with Partial Pivoting

When a pivot is zero (or very small), we swap rows to bring the largest available entry in the
Current column into the pivot position. This is **partial pivoting**, and it improves numerical
Stability.

**Problem.** Solve the system using Gaussian elimination with partial pivoting:

$$
\begin{aligned} x_1 + 2x_2 + x_3 &= 5 \\ 3x_1 + x_2 - x_3 &= 2 \\ 2x_1 + 3x_2 + 4x_3 &= 11 \end{aligned}
$$

<details>
<summary>Solution</summary>

Augmented matrix:

$$
[A \mid \mathbf{b}] = \begin{pmatrix} 1 & 2 & 1 & 5 \\ 3 & 1 & -1 & 2 \\ 2 & 3 & 4 & 11 \end{pmatrix}
$$

**Step 1.** Column 1: largest entry is 3 in row 2. Swap $R_1 \leftrightarrow R_2$:

$$
\begin{pmatrix} 3 & 1 & -1 & 2 \\ 1 & 2 & 1 & 5 \\ 2 & 3 & 4 & 11 \end{pmatrix}
$$

$R_2 \to R_2 - \frac{1}{3}R_1$, $R_3 \to R_3 - \frac{2}{3}R_1$:

$$
\begin{pmatrix} 3 & 1 & -1 & 2 \\ 0 & 5/3 & 4/3 & 13/3 \\ 0 & 7/3 & 14/3 & 29/3 \end{pmatrix}
$$

**Step 2.** Column 2: largest entry below pivot is $7/3$ in row 3. Swap $R_2 \leftrightarrow R_3$:

$$
\begin{pmatrix} 3 & 1 & -1 & 2 \\ 0 & 7/3 & 14/3 & 29/3 \\ 0 & 5/3 & 4/3 & 13/3 \end{pmatrix}
$$

$R_3 \to R_3 - \frac{5}{7}R_2$:

$$
\begin{pmatrix} 3 & 1 & -1 & 2 \\ 0 & 7/3 & 14/3 & 29/3 \\ 0 & 0 & -2/7 & -6/7 \end{pmatrix}
$$

**Back substitution.** From row 3: $-\frac{2}{7}x_3 = -\frac{6}{7}$ So $x_3 = 3$.

From row 2: $\frac{7}{3}x_2 + \frac{14}{3}(3) = \frac{29}{3}$ So
$\frac{7}{3}x_2 = \frac{29}{3} - 14 = -\frac{13}{3}$ Giving $x_2 = -\frac{13}{7}$.

From row 1: $3x_1 + (-\frac{13}{7}) - 3 = 2$ So $3x_1 = 2 + 3 + \frac{13}{7} = \frac{48}{7}$ Giving
$x_1 = \frac{16}{7}$.

**Solution:** $x_1 = \frac{16}{7}$, $x_2 = -\frac{13}{7}$, $x_3 = 3$. $\blacksquare$

</details>

### 4.5 Least Squares Solutions

When $A\mathbf{x} = \mathbf{b}$ is overdetermined (more equations than unknowns) and inconsistent,
We seek $\mathbf{x}$ that minimises $\lVert A\mathbf{x} - \mathbf{b} \rVert^2$.

**Theorem 4.4 (Normal Equations).** The least squares solution $\hat{\mathbf{x}}$ satisfies

$$
A^T A \hat{\mathbf{x}} = A^T \mathbf{b}
$$

If $A$ has full column rank, then $A^T A$ is invertible and
$\hat{\mathbf{x}} = (A^T A)^{-1} A^T \mathbf{b}$.

_Proof._ The error [vector](/glossary/) $\mathbf{e} = A\mathbf{x} - \mathbf{b}$ is minimised when
$\mathbf{e} \perp \mathrm{col}(A)$ I.e., when $A^T \mathbf{e} = \mathbf{0}$. This gives
$A^T(A\mathbf{x} - \mathbf{b}) = \mathbf{0}$ Or $A^T A \mathbf{x} = A^T \mathbf{b}$. If $A$ has full
column rank, then $\ker(A) = \{\mathbf{0}\}$ So $\ker(A^T A) = \ker(A) = \{\mathbf{0}\}$ Meaning
$A^T A$ is invertible. $\blacksquare$

**Problem.** Find the least squares line $y = ax + b$ fitting the data points $(1, 1)$, $(2, 1)$,
$(3, 3)$.

<details>
<summary>Solution</summary>

The system is
$\begin{pmatrix} 1 & 1 \\ 2 & 1 \\ 3 & 1 \end{pmatrix}\begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ 3 \end{pmatrix}$
I.e., $A\mathbf{x} = \mathbf{b}$ with $A = \begin{pmatrix} 1 & 1 \\ 2 & 1 \\ 3 & 1 \end{pmatrix}$
$\mathbf{x} = (a, b)^T$, $\mathbf{b} = (1, 1, 3)^T$.

Compute
$A^T A = \begin{pmatrix} 1 & 2 & 3 \\ 1 & 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 2 & 1 \\ 3 & 1 \end{pmatrix} = \begin{pmatrix} 14 & 6 \\ 6 & 3 \end{pmatrix}$.

$A^T \mathbf{b} = \begin{pmatrix} 1 & 2 & 3 \\ 1 & 1 & 1 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \\ 3 \end{pmatrix} = \begin{pmatrix} 12 \\ 5 \end{pmatrix}$.

Solve
$\begin{pmatrix} 14 & 6 \\ 6 & 3 \end{pmatrix}\begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 12 \\ 5 \end{pmatrix}$:

$\det(A^T A) = 42 - 36 = 6$.

$(A^T A)^{-1} = \frac{1}{6}\begin{pmatrix} 3 & -6 \\ -6 & 14 \end{pmatrix}$.

$\hat{\mathbf{x}} = \frac{1}{6}\begin{pmatrix} 3 & -6 \\ -6 & 14 \end{pmatrix}\begin{pmatrix} 12 \\ 5 \end{pmatrix} = \frac{1}{6}\begin{pmatrix} 36 - 30 \\ -72 + 70 \end{pmatrix} = \frac{1}{6}\begin{pmatrix} 6 \\ -2 \end{pmatrix} = \begin{pmatrix} 1 \\ -1/3 \end{pmatrix}$.

The least squares line is $y = x - 1/3$. $\blacksquare$

</details>

### 4.6 Worked Example: System with Infinitely Many Solutions

**Problem.** Solve the system:

$$
\begin{aligned} x_1 + 2x_2 - x_3 + 3x_4 &= 1 \\ 2x_1 + 4x_2 - x_3 + 5x_4 &= 2 \\ x_1 + 2x_2 + x_3 + x_4 &= 0 \end{aligned}
$$

<details>
<summary>Solution</summary>

$$
\begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & -1 & 5 & 2 \\ 1 & 2 & 1 & 1 & 0 \end{pmatrix} \xrightarrow{R_2 - 2R_1, R_3 - R_1} \begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 2 & -2 & -1 \end{pmatrix}
$$

$$
\xrightarrow{R_3 - 2R_2} \begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 0 & -1 \end{pmatrix}
$$

The last row reads $0 = -1$ So the system is **inconsistent** (no solution).

**Revised problem:** Change the last equation to $x_1 + 2x_2 + x_3 + x_4 = 2$:

$$
\begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & -1 & 5 & 2 \\ 1 & 2 & 1 & 1 & 2 \end{pmatrix} \xrightarrow{R_2 - 2R_1, R_3 - R_1} \begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 2 & -2 & 1 \end{pmatrix}
$$

$$
\xrightarrow{R_3 - 2R_2} \begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}
$$

Still inconsistent! The RREF reveals $0 = 1$ in the last row.

**Revised again:** Change the last equation to $x_1 + 2x_2 + x_3 + x_4 = 1$:

$$
\begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 2 & 4 & -1 & 5 & 2 \\ 1 & 2 & 1 & 1 & 1 \end{pmatrix} \xrightarrow{R_2 - 2R_1, R_3 - R_1} \begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 2 & -2 & 0 \end{pmatrix}
$$

$$
\xrightarrow{R_3 - 2R_2} \begin{pmatrix} 1 & 2 & -1 & 3 & 1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{pmatrix}
$$

Now the system is consistent. Pivots in columns 1 and 3; free variables are $x_2$ and $x_4$. From
row 2: $x_3 = x_4$. From row 1: $x_1 = 1 - 2x_2 + x_3 - 3x_4 = 1 - 2x_2 - 2x_4$.

Solution set: $\{(1 - 2s - 2t, s, t, t) : s, t \in \mathbb{R}\}$.

In parametric form:
$\begin{pmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} + s\begin{pmatrix} -2 \\ 1 \\ 0 \\ 0 \end{pmatrix} + t\begin{pmatrix} -2 \\ 0 \\ 1 \\ 1 \end{pmatrix}$.

The solution space is a 2-dimensional affine subspace (a plane) in $\mathbb{R}^4$. $\blacksquare$

</details>

### 4.7 Common Pitfalls

- **Partial pivoting is not optional for numerical work.** Without it, Gaussian elimination can
  produce catastrophically wrong results due to rounding errors.
- **The normal equations can be ill-conditioned.** For better numerical stability, use QR
  decomposition to solve least squares problems instead of forming $A^T A$.
- **Not every system has a solution.** Always check consistency via the Rouche--Capelli theorem
  before attempting to solve.
- **When a system has infinitely many solutions, the solution set is an affine subspace, not a
  [vector space](/glossary/).** The general solution is $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_h$ where
  $\mathbf{x}_p$ is a particular solution and $\mathbf{x}_h$ is any element of the [null space](/glossary/).
  The null space is a vector space, but the affine shift by $\mathbf{x}_p$ means the solution set
  does not contain $\mathbf{0}$ (unless $\mathbf{x}_p = \mathbf{0}$).
- **Do not confuse the number of equations with the number of unknowns.** A system with more
  equations than unknowns (overdetermined) may have no solution, exactly one solution, or
  infinitely many solutions. A system with fewer equations than unknowns (underdetermined) may have
  no solution or infinitely many solutions, but never exactly one solution.

### 4.8 Intuition: What Does Gaussian Elimination Do Geometrically?

Each elementary row operation corresponds to a geometric operation on the [system of equations](/glossary/). In
$\mathbb{R}^3$, each equation $a_1 x + a_2 y + a_3 z = b$ defines a plane. The solution to the
system is the intersection of all these planes.

- **Swapping rows** reorders the equations, which does not change the solution set.
- **Multiplying a row by a scalar** rescales an equation without changing its solution set.
- **Adding a multiple of one row to another** replaces one plane with a new plane that passes through
  the line of intersection of the two original planes.

Gaussian elimination systematically rotates and translates the planes so that their intersection
becomes apparent. After reduction to row echelon form, the last equation involves only one [variable](/glossary/),
the second-to-last involves at most two variables, and so on. Back substitution then recovers all
variables one at a time, starting from the simplest equation.

When the system is inconsistent, the row reduction produces a contradiction (such as $0 = 1$),
meaning the planes have no common point of intersection. When there are free variables, the planes
intersect in a line, plane, or higher-dimensional flat, reflecting the infinitely many solutions.

### 4.9 Worked Example: 4x4 System

**Problem.** Solve the system:

$$
\begin{aligned} x_1 + x_2 + x_3 + x_4 &= 10 \\ 2x_1 + 3x_2 + x_3 + 2x_4 &= 19 \\ x_1 + 2x_2 + 3x_3 + x_4 &= 16 \\ 3x_1 + x_2 + 2x_3 + 3x_4 &= 23 \end{aligned}
$$

<details>
<summary>Solution</summary>

Augmented matrix:

$$
\begin{pmatrix} 1 & 1 & 1 & 1 & 10 \\ 2 & 3 & 1 & 2 & 19 \\ 1 & 2 & 3 & 1 & 16 \\ 3 & 1 & 2 & 3 & 23 \end{pmatrix}
$$

$R_2 - 2R_1$, $R_3 - R_1$, $R_4 - 3R_1$:

$$
\begin{pmatrix} 1 & 1 & 1 & 1 & 10 \\ 0 & 1 & -1 & 0 & -1 \\ 0 & 1 & 2 & 0 & 6 \\ 0 & -2 & -1 & 0 & -7 \end{pmatrix}
$$

$R_3 - R_2$, $R_4 + 2R_2$:

$$
\begin{pmatrix} 1 & 1 & 1 & 1 & 10 \\ 0 & 1 & -1 & 0 & -1 \\ 0 & 0 & 3 & 0 & 7 \\ 0 & 0 & -3 & 0 & -9 \end{pmatrix}
$$

$R_4 + R_3$:

$$
\begin{pmatrix} 1 & 1 & 1 & 1 & 10 \\ 0 & 1 & -1 & 0 & -1 \\ 0 & 0 & 3 & 0 & 7 \\ 0 & 0 & 0 & 0 & -2 \end{pmatrix}
$$

The last row gives $0 = -2$, so the system is **inconsistent** (no solution).

**Check:** The rank of the coefficient matrix is 3 (three pivots), but the rank of the augmented
matrix is 4 (four pivots). By the Rouche--Capelli theorem, the system is inconsistent.
$\blacksquare$

</details>

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "2 Linear Algebra", "url": "https://mathematics.wyattau.com/2-linear-algebra"}, {"name": "4_systems Of Linear Equations", "url": "https://mathematics.wyattau.com/2-linear-algebra/systems-of-linear-equations"}]
}
</script>

### Intuition

Gaussian elimination is the systematic process of untangling a web of simultaneous constraints. Each equation in a linear system defines a hyperplane in some high-dimensional space, and a solution is a point where all hyperplanes intersect. Row reduction is the algebraic equivalent of rotating and sliding these hyperplanes until they reveal their intersection evidently. When you swap rows, you are re-ordering which constraint you address first. When you multiply a row by a scalar, you are rescaling a constraint without changing the solution set. When you add a multiple of one row to another, you are using one equation to eliminate a variable from another -- the same logic as solving two equations with two unknowns by substitution.

The deeper insight is that row reduction preserves the solution space while simplifying its description. The row echelon form makes the structure of the solution set transparent: pivot columns identify the dependent variables, free columns identify the independent degrees of freedom, and the rank tells you the dimension of the solution space. This is why the same technique extends to [function](/glossary/) spaces and operator theory, where infinite-dimensional systems of equations arise logically.

## Counterexamples worth knowing by name

<div class="table-wrap">

| Claim | True? | Counterexample |
| ----- | ----- | -------------- |
| A system with the same number of equations as unknowns has a unique solution | no | $x + y = 2$ and $2x + 2y = 4$ has infinitely many; $x+y=2$ and $x+y=3$ has none |
| A square system always has a solution | no | $x + y = 1$, $x + y = 2$ is square and inconsistent |
| More equations than unknowns means no solution | no | duplicate or dependent equations collapse; three copies of one equation in one unknown has a solution |
| Row operations change the solution set | no | they are invertible, which is the *reason* elimination is valid |
| Least squares solves the system | no | it solves a different system, $A^TAx = A^Tb$, whose solution is the best approximation when $Ax = b$ has none |
| A zero row in echelon form means no solution | no | a zero row means infinitely many solutions if the augmented entry is also zero, and no solution if it is not -- read the *augmented* column |
| Partial pivoting changes the exact answer | no | it changes the rounding behaviour only; in exact arithmetic the solutions are identical |
| The LU factorisation exists for every matrix | no | it requires non-zero pivots in order; pivoting gives a permuted factorisation $PA = LU$ |

</div>

The first row is the one to internalise, because the shape of the *coefficient
matrix* does not determine the outcome. Two systems can look identical in
shape and differ in every way that matters -- which is why the answer is read
from the echelon form of the *augmented* matrix.

The least-squares row is the bridge to the next idea: when $Ax = b$ has no
solution, asking for the best $x$ is still a sensible question, and the normal
equations answer it.

## Where the research frontier is

- **Sparse elimination.** For matrices from real problems, most entries are
  zero, and the *ordering* of elimination determines how much fill-in appears.
  Choosing a good ordering is NP-hard in general, so heuristics -- minimum
  degree, nested dissection -- are where the practical gains live.
- **Iterative methods.** For very large systems, factorisation is too
  expensive and Krylov subspace methods (conjugate gradient, GMRES) are used
  instead; their [convergence](/glossary/) theory is where the research is.
- **Randomised linear algebra.** Sketching a large system down to a smaller
  one and solving that, with [probability](/glossary/) bounds on the error.
- **Rounding-error analysis.** The classic backward-error results are decades
  old, and extending them to structured and low-rank matrices is active.
- **Complexity.** Whether Gaussian elimination is optimal, and the [exponent](/glossary/) of
  matrix multiplication, connect this page to the open problem on the
  [matrices page](/2-linear-algebra/matrices/).

## Interleaving problems

Mix these with [Linear Independence, Span, Basis and
Dimension](/2-linear-algebra/linear-independence-span-[basis](/glossary/)-and-dimension/),
[Matrices](/2-linear-algebra/matrices/), [Eigenvalues and
Eigenvectors](/2-linear-algebra/eigenvalues-and-eigenvectors/), [Singular
Value Decomposition](/2-linear-algebra/singular-value-decomposition/) and
[Inner Product Spaces](/2-linear-algebra/inner-product-spaces/).

1. (Dimension.) A consistent system with rank $r$ in $n$ unknowns has $n - r$
   free parameters. Derive that from rank-nullity rather than from elimination,
   and say what the null space is.
2. (Matrices.) Show that a system is uniquely solvable exactly when the
   coefficient matrix is invertible, and that this is equivalent to a non-zero
   [determinant](/glossary/) and to full rank. Three statements, one fact.
3. (LU.) Carry out elimination on a $3\times3$ matrix and read the multipliers
   off into $L$. Verify $A = LU$ by multiplication, and explain why $U$ has the
   pivots on its diagonal.
4. (Eigenvalues.) Show that the eigenvalues of a triangular matrix are its
   diagonal entries, and explain why that makes reduction to triangular form
   the standard route to eigenvalues.
5. (Inner products.) Derive the normal equations $A^TAx = A^Tb$ from the
   geometry: the residual $b - Ax$ must be orthogonal to the [column space](/glossary/). Then
   explain why orthogonality, rather than "as close as possible", is the real
   condition.
6. (Numerical analysis.) Construct a $2\times2$ system where elimination
   without pivoting produces a wildly wrong answer, and show that partial
   pivoting fixes it. One small pivot is enough.

## Cross-References

- **[Matrices](/2-linear-algebra/matrices/)**: The coefficient matrix of a linear system determines its solvability via rank and determinant.
- **[Linear Transformations](/2-linear-algebra/linear-transformations/)**: A system $A\mathbf{x} = \mathbf{b}$ can be viewed as finding the preimage of $\mathbf{b}$ under the [linear transformation](/glossary/) defined by $A$.
- **[Singular Value Decomposition](/2-linear-algebra/singular-value-decomposition/)**: The pseudoinverse derived from the SVD provides the minimum-norm least squares solution to inconsistent systems.

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "2 Linear Algebra", "url": "https://mathematics.wyattau.com/2-linear-algebra"}, {"name": "4_systems Of Linear Equations", "url": "https://mathematics.wyattau.com/2-linear-algebra/systems-of-linear-equations"}]
}
</script>

- [Quantum Mechanics](https://physics.wyattau.com/5-quantum-mechanics/)
- [Graph Theory](https://computer-science.wyattau.com/docs/graph-theory)

## Related in this track

- [Eigenvalues and Eigenvectors](/2-linear-algebra/eigenvalues-and-eigenvectors/)
- [Inner Product Spaces](/2-linear-algebra/inner-product-spaces/)
- [Linear Independence, Span, Basis, and Dimension](/2-linear-algebra/linear-independence-span-basis-and-dimension/)
- [Matrices](/2-linear-algebra/matrices/)
