---

sources:
  - text: Spivak - Calculus

date: 2026-07-23T21:57:32+01:00
title: "Measure Theory"
tags:
  - Mathematics
  - University
description: "Measure Theory: comprehensive educational content notes with precise definitions, worked examples, common pitfalls, and practice problems."
---
sources:
- text: Spivak - Calculus

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "10 Measure Theory", "url": "https://mathematics.wyattau.com/10-measure-theory"}, {"name": "Index", "url": "https://mathematics.wyattau.com/10-measure-theory/index"}]
}
</script>

<!-- Course Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Course",
  "name": "Measure Theory",
  "description": "Measure Theory: comprehensive educational content notes with precise definitions, worked examples, common pitfalls, and practice problems.",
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

## Measure Theory

## Contents

1. [Sigma-Algebras and Measurable Spaces](/10-measure-theory/sigma-algebras-and-measurable-spaces/)
2. [Measures](/10-measure-theory/measures/)
3. [Lebesgue Outer Measure and Caratheodory Extension](/10-measure-theory/lebesgue-outer-measure-and-caratheodory-extension/)
4. [Lebesgue Measurable Sets and Non-Measurable Sets](/10-measure-theory/lebesgue-measurable-sets-and-non-measurable-sets/)
5. [Measurable Functions](/10-measure-theory/measurable-functions/)
6. [Lebesgue Integration](/10-measure-theory/lebesgue-integration/)
7. [$L^p$ Spaces](/10-measure-theory/l-p-spaces/)
8. [Fubini and Tonelli Theorems](/10-measure-theory/fubini-and-tonelli-theorems/)
9. [Radon-Nikodym Derivative and Lebesgue Decomposition](/10-measure-theory/radon-nikodym-derivative-and-lebesgue-decomposition/)
10. [Summary of Key Results](/10-measure-theory/summary-of-key-results/)

## Suggested reading order

The track is dependency-ordered, so read the chapters in number order;
these are the reasons each stage is there:

1. [Sigma-Algebras and Measurable Spaces](/10-measure-theory/sigma-algebras-and-measurable-spaces/) -- deciding which sets can be measured before measuring anything: complements and countable unions.
2. [Measures](/10-measure-theory/measures/) -- the axioms of size, and their immediate consequences: [continuity](/glossary/) from below and above.
3. [Lebesgue Outer Measure and Caratheodory Extension](/10-measure-theory/lebesgue-outer-measure-and-caratheodory-extension/) -- the construction: outer measure, the Caratheodory condition, and extension from intervals to a vast class of sets.
4. [Lebesgue Measurable Sets and Non-Measurable Sets](/10-measure-theory/lebesgue-measurable-sets-and-non-measurable-sets/) -- the boundary of the theory: the Vitali construction shows why not everything can be measured.
5. [Measurable Functions](/10-measure-theory/measurable-functions/) -- the class of functions the [integral](/glossary/) can handle, closed under the operations analysis needs.
6. [Lebesgue Integration](/10-measure-theory/lebesgue-integration/) -- the payoff chapter: the integral, and the [convergence](/glossary/) theorems that let limits pass through it.
7. [$L^p$ Spaces](/10-measure-theory/l-p-spaces/) -- [integration](/glossary/) turned into geometry: norms, completeness, and the duals functional analysis lives on.
8. [Fubini and Tonelli Theorems](/10-measure-theory/fubini-and-tonelli-theorems/) -- when an iterated integral equals a double integral, and why each hypothesis is doing work.
9. [Radon-Nikodym Derivative and Lebesgue Decomposition](/10-measure-theory/radon-nikodym-derivative-and-lebesgue-decomposition/) -- comparing measures: densities, and the birthplace of conditional expectation.
10. [Summary of Key Results](/10-measure-theory/summary-of-key-results/) -- the whole track on one page: use it as the retrieval checklist.

Pair the track with the [flashcards](/10-measure-theory/flashcards-measure-theory/) and the [practice set](/10-measure-theory/practice-measure-theory/) for spaced-repetition retention.

## What you will be able to do

- Construct Lebesgue measure through the Caratheodory extension, and explain why a non-measurable set must exist.
- Evaluate integrals with the monotone convergence, Fatou, and dominated convergence theorems, stating which hypothesis each application consumes.
- Work in $L^p$: prove completeness, identify the duals, and know what makes $L^2$ special.
- Use Fubini and Tonelli correctly, and produce the counterexample that each one's hypotheses exclude.
- Read [probability](/glossary/) as measure theory: random variables as measurable functions, expectation as integration, conditional expectation as Radon-Nikodym.

## Overview

University-level measure theory notes covering sigma-algebras, measures, and Lebesgue integration.

## Topics Covered

- **Sigma-Algebras and Measures**: Definitions, properties, measurable spaces
- **Lebesgue Measure**: Outer measure, Caratheodory extension, non-measurable sets
- **Lebesgue Integration**: Convergence theorems, Fatou's lemma, dominated convergence
- **Lp Spaces**: Norms, completeness, dual spaces

## Prerequisites

Track 3 ([Real Analysis](/3-real-analysis/)) through uniform convergence -- the Riemann integral built there is the one being replaced here -- plus the basic [topology](/glossary/) of the real line.

- Real analysis (sequences, [series](/glossary/), continuity, [differentiation](/glossary/))
- Basic topology (open sets, [compactness](/glossary/))
- Mathematical proofs and logic

## How to Use These Notes

Start with sigma-algebras and measures to build foundational knowledge, then progress to Lebesgue integration and Lp spaces. Each section includes worked examples and practice problems.

## Navigation

## Additional Resources

Each section includes:

- Detailed explanations of key concepts
- Worked examples with step-by-step solutions
- Practice problems with answers
- Common pitfalls and how to avoid them
- Connections to other areas of mathematics

## Intuition

Measure theory provides the rigorous foundation for integration and probability. A measure assigns sizes to sets, generalising length, area, and volume. Sigma-algebras specify which sets can be measured: they are collections closed under complements and countable unions, large enough to contain all open sets yet small enough to avoid paradoxical constructions. Lebesgue measure extends the intuitive notion of length to a vast class of subsets of the real line. The power of measure theory lies in its convergence theorems: the monotone convergence theorem and dominated convergence theorem justify passing limits inside integrals, operations that fail spectacularly for the Riemann integral. Measure theory thus transforms integration from a computational tool into a flexible framework for analysis.

## Study Tips

1. **Master the definitions**: Measure theory requires precise understanding of sigma-algebras and measures
2. **Practise proofs**: Learn to write clear, rigorous proofs
3. **Draw diagrams**: Visualise measurable sets and functions
4. **Learn standard examples**: Know the properties of Lebesgue measure and integration
5. **Connect to analysis**: Relate measure theory to real analysis and probability

## Common Mistakes

**Mistake 1: Assuming every subset of $\mathbb{R}$ is Lebesgue measurable**
Not all subsets of $\mathbb{R}$ are measurable. The Vitali construction produces a non-measurable set using the axiom of choice. Students sometimes assume that any set they can define is automatically measurable, which leads to paradoxes when computing outer measures or applying the Lebesgue differentiation theorem.

**Mistake 2: Confusing the Borel sigma-algebra with the Lebesgue sigma-algebra**
The Borel sigma-algebra is generated by open sets, while the Lebesgue sigma-algebra is its completion with respect to Lebesgue measure. The Lebesgue sigma-algebra is strictly larger: it contains all subsets of Borel null sets. Students often assume these are the same, which matters when discussing completeness of measure spaces.

**Mistake 3: Assuming that pointwise convergence of measurable functions implies $L^p$ convergence**
Pointwise convergence does not imply convergence in $L^p$ without a dominating [function](/glossary/) (Dominated Convergence Theorem) or monotonicity (Monotone Convergence Theorem). The [sequence](/glossary/) $f_n = n\chi_{(0,1/n)}$ converges pointwise to $0$ but $\int f_n = 1$ for all $n$.

## Cross-References

- **Real Analysis:** Foundational analysis concepts extended by measure theory.
- **Functional Analysis:** L^p spaces and operator theory built on measure.
- **Probability and Statistics:** Measure-theoretic probability foundations.

- [Classical Mechanics](https://physics.wyattau.com/1-classical-mechanics/)
- [Electromagnetism](https://physics.wyattau.com/3-electromagnetism/)
- [Statistical Learning](https://machine-learning.wyattau.com/docs/statistical-learning)
- [Statistical Mechanics](https://physics.wyattau.com/docs/statistical-mechanics)
