---

sources:
  - text: Spivak - Calculus

date: 2026-07-23T21:57:32+01:00
title: "Real Analysis"
tags:
  - Mathematics
  - University
description: "Real analysis reconstructs the calculus on a rigorous foundation. Where the introductory calculus takes the real numbers, limits, and continuity as informal"
---
sources:
- text: Spivak - Calculus

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "3 Real Analysis", "url": "https://mathematics.wyattau.com/3-real-analysis"}, {"name": "Index", "url": "https://mathematics.wyattau.com/3-real-analysis/index"}]
}
</script>

<!-- Course Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Course",
  "name": "Real Analysis",
  "description": "Real analysis reconstructs the calculus on a rigorous foundation. Where the introductory calculus takes the real numbers, limits, and continuity as informal",
  "provider": {
    "@type": "Organization",
    "name": "Wyatt's Notes",
    "url": "https://mathematics.wyattau.com"
  },
  "url": "https://mathematics.wyattau.com",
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

## Real Analysis

Real analysis reconstructs the calculus on a rigorous foundation. Where the
introductory calculus takes the real numbers, limits, and [continuity](/glossary/) as
informal notions, real analysis defines each precisely and proves the theorems
that justify the operations of [differentiation](/glossary/) and [integration](/glossary/).

The development proceeds in the standard order: the completeness of the real
number system is established first, because every subsequent result (the
Monotone [Convergence](/glossary/) Theorem, the Bolzano-Weierstrass Theorem, the Extreme
Value Theorem) depends on it. Sequences and [series](/glossary/) are then treated rigorously,
followed by the [topology](/glossary/) of the real line, continuity, differentiability, and
finally the Riemann [integral](/glossary/). The section closes with the uniform convergence
of sequences and series of functions, the condition under which limits commute
with integration and differentiation.

## Contents

1. [The Real Number System](/3-real-analysis/the-real-number-system/)
2. [Sequences and Limits](/3-real-analysis/sequences-and-limits/)
3. [Series](/3-real-analysis/series/)
4. [Continuity](/3-real-analysis/continuity/)
5. [Differentiability](/3-real-analysis/differentiability/)
6. [Riemann Integration](/3-real-analysis/riemann-integration/)
7. [Sequences and Series of Functions](/3-real-analysis/sequences-and-series-of-functions/)
8. [Problem Set](/3-real-analysis/problem-set/)

## Suggested reading order

The chapters are already in dependency order; what follows is the reason
each is there, so you know what each step is buying you:

1. [The Real Number System](/3-real-analysis/the-real-number-system/) -- completeness first, because every later theorem secretly leans on it: suprema, the Archimedean property, the density of the rationals.
2. [Sequences and Limits](/3-real-analysis/sequences-and-limits/) -- the epsilon-N language, and the two workhorse theorems: monotone convergence and Bolzano-Weierstrass.
3. [Series](/3-real-analysis/series/) -- convergence tests, absolute versus conditional convergence, and why rearranging a series can change its sum.
4. [Continuity](/3-real-analysis/continuity/) -- epsilon-delta promoted to functions: the intermediate and extreme value theorems proved from completeness.
5. [Differentiability](/3-real-analysis/differentiability/) -- the [mean value theorem](/glossary/) and its family: the bridge from local to global statements.
6. [Riemann Integration](/3-real-analysis/riemann-integration/) -- the integral as a [limit](/glossary/) of sums, and the [fundamental theorem of calculus](/glossary/) actually proved.
7. [Sequences and Series of Functions](/3-real-analysis/sequences-and-series-of-functions/) -- uniform convergence: the exact condition under which limits commute with differentiation and integration, and what breaks without it.
8. [Problem Set](/3-real-analysis/problem-set/) -- the proof rep: this track is learned by writing arguments, not by reading them.

Pair the track with the [flashcards](/3-real-analysis/flashcards-real-analysis/) and the [practice set](/3-real-analysis/practice-real-analysis/) for spaced-repetition retention.

## What you will be able to do

- Write complete epsilon-delta and epsilon-N proofs -- limits, continuity, and convergence -- with the quantifier order right.
- Prove the canonical theorems from the definitions with no borrowed lemmas: Bolzano-Weierstrass, the [intermediate value theorem](/glossary/), the [extreme value theorem](/glossary/), and the [mean](/glossary/) value theorem.
- Determine convergence of sequences and series with the standard tests, and explain why absolute convergence is the safe currency.
- State precisely why uniform convergence lets limits pass through integrals and derivatives, and produce the pointwise-convergence counterexamples that show why pointwise is not enough.
- Read the later shelves fluently: the measure theory track and the graduate analysis shelf both assume this track's rigour.

## Overview

University-level real analysis notes covering rigorous calculus, sequences, and integration.

## Topics Covered

- **Real Number System**: Completeness, Archimedean property, density of rationals
- **Sequences and Limits**: Convergence, monotone convergence, Bolzano-Weierstrass
- **Series**: Convergence tests, absolute convergence, power series
- **Continuity and Differentiability**: Limits, derivatives, mean value theorem

## Prerequisites

Single-[variable](/glossary/) calculus used fluently -- limits, derivatives, and integrals as tools -- plus basic proof technique: this track is where calculus is re-derived, not where it is learned. Spivak's *Calculus* is the named companion if you want a book at your elbow.

- Calculus (sequences, series, differentiation, integration)
- Basic logic and mathematical proofs
- Mathematical maturity

## How to Use These Notes

Start with the real number system to build foundational knowledge, then progress to sequences, series, and calculus. Each section includes worked examples and practice problems.

## Navigation

## Additional Resources

Each section includes:

- Detailed explanations of key concepts
- Worked examples with step-by-step solutions
- Practice problems with answers
- Common pitfalls and how to avoid them
- Connections to other areas of mathematics

## Intuition

Real analysis provides the rigorous foundation for calculus, replacing intuition with precise definitions. The key idea is the epsilon-delta definition of limits, which captures convergence without relying on infinitesimals. Sequences and series are the discrete scaffolding: convergence means the terms eventually settle down, and absolute convergence means they settle down regardless of order. The real numbers themselves are constructed to fill gaps in the rationals, ensuring every [Cauchy sequence](/glossary/) converges. This completeness is what makes analysis work, distinguishing the real line from the rationals and enabling continuous functions to have intermediate value and extreme value properties.

## Study Tips

1. **Master the definitions**: Real analysis requires precise understanding of limits and continuity
2. **Practise proofs**: Learn to write clear, rigorous proofs
3. **Draw diagrams**: Visualise sequences, series, and functions
4. **Learn standard examples**: Know the properties of common functions (polynomials, trigonometric, exponential)
5. **Connect to calculus**: Relate real analysis to the calculus you already know

### 3.1 Common Mistakes

**Mistake 1: Confusing pointwise convergence with uniform convergence**
Pointwise convergence requires $\lim_{n \to \infty} f_n(x) = f(x)$ for each $x$, while uniform convergence requires the same limit to hold uniformly across all $x$ simultaneously. A [sequence](/glossary/) of continuous functions can converge pointwise to a discontinuous [function](/glossary/), but uniform convergence preserves continuity. Always verify the $\varepsilon$ does not depend on $x$.

**Mistake 2: Assuming completeness implies [compactness](/glossary/)**
A complete metric space need not be compact; compactness requires both completeness and total boundedness. For example, $\mathbb{R}$ is complete but not compact. Conversely, a compact subset of a metric space is always complete. Do not confuse these properties when constructing counterexamples.

**Mistake 3: Ignoring the Archimedean property in proofs**
Many proofs in real analysis implicitly rely on the Archimedean property (for any real $x$, there exists an integer $n > x$). For instance, showing that $\inf S = 0$ for $S = \{1/n : n \in \mathbb{N}\}$ requires it. Always check whether your argument needs this property or can proceed without it.

## Cross-References

- **Linear Algebra:** Metric spaces and normed spaces.
- **Multivariable Calculus:** Extensions to several variables.
- **Measure Theory:** Lebesgue integration extending Riemann integration.

- [Classical Mechanics](https://physics.wyattau.com/1-classical-mechanics/)
- [Electromagnetism](https://physics.wyattau.com/3-electromagnetism/)
