---
date: 2026-07-23T13:50:43+01:00
title: "Machine Learning Deep Dive"
description: Comprehensive machine learning guide covering algorithms, neural networks, and practical applications.
---

## Introduction to Machine Learning

- What is ML?
- Types of ML
- ML workflow
- Evaluation metrics

## Supervised Learning

- [Linear regression](/glossary/)
- [Logistic regression](/glossary/)
- Decision trees
- Random forests
- SVM

## Unsupervised Learning

- [K-means clustering](/glossary/)
- [Hierarchical clustering](/glossary/)
- PCA
- [t-SNE](/glossary/)

## Neural Networks

- Perceptrons
- [Backpropagation](/glossary/)
- Activation functions
- [Regularization](/glossary/)

## Deep Learning

- CNNs
- RNNs
- LSTMs
- Transformers
- GANs

## Practical ML

- [Feature](/glossary/) engineering
- [Hyperparameter](/glossary/) tuning
- [Model](/glossary/) deployment
- [MLOps](/glossary/)

## See Also

- [Machine Learning](./)
- [About This Site](/about/)
- [advanced topics](/advanced-topics/)

## Worked Examples

### Example 1: Bias-Variance Trade-off

A model with high [bias](/glossary/) (underfitting) makes strong assumptions and misses
relevant patterns. A model with high variance (overfitting) captures noise
along with signal. The total error decomposes as:

$$
\text{Error} = \text{Bias}^2 + \text{Variance} + \text{Irreducible Noise}
$$

A linear regression on non-linear data has high bias. A [decision tree](/glossary/) with no
depth limit has high variance. Regularisation (L1/L2) and ensemble methods
(bagging, boosting) navigate this trade-off.

### Example 2: Cross-Validation

K-fold [cross-validation](/glossary/) splits data into K folds, training on K-1 and testing
on 1, rotating through all folds. This gives a more reliable estimate of
generalisation performance than a single train/test split, especially with
limited data.

## Common Pitfalls

1. **Evaluating on [training data](/glossary/)**: Always use a held-out test set or
   cross-validation. Training [accuracy](/glossary/) is not generalisation accuracy.
2. **Ignoring class imbalance**: 99% accuracy on a dataset with 99% negative
   class means the model learned nothing. Use [precision](/glossary/), recall, F1, or AUC.
3. **Feature scaling for distance-based methods**: KNN, SVM, and k-means
   require normalised features. Tree-based methods do not.

## Summary

Machine learning encompasses [supervised learning](/glossary/) (classification, regression),
[unsupervised learning](/glossary/) (clustering, dimensionality reduction), and reinforcement
learning. Model selection requires understanding the bias-variance trade-off,
regularisation, and proper evaluation via cross-validation. [Deep learning](/glossary/)
extends classical ML with neural networks (CNNs, RNNs, Transformers) for
unstructured data. Practical ML requires feature engineering, hyperparameter
tuning, and deployment pipelines (MLOps).

## Detailed Content

### Core Concepts

### Worked Examples

### Common Mistakes

- Rushing through foundational material
- Not practising problems after reading
- Failing to connect concepts across topics

### Further Reading

## Related in this track

- [About This Site](/about/)
- [Machine Learning](/intro/)
- [Machine Learning Fundamentals Study Guide](/hub/)
- [Machine Learning Glossary, Key Terms and Definitions](/glossary/)
