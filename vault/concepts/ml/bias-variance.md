---
id: bias-variance
title: Bias–variance tradeoff
slug: bias-variance
domain: ml
status: distilled
prerequisites:
  - train-val-test
see_also:
  - gradient-descent
source_ids:
  - src-bias-variance
claim_tags:
  - DEFINITION
  - RESULT
  - HEURISTIC
confidence: high
recall:
  - id: bv-decompose
    prompt: What three terms make up expected prediction error (squared loss)?
    answer: Bias², variance, and irreducible noise (Bayes error).
    kind: check
  - id: bv-complexity
    prompt: What typically happens to bias and variance as model complexity increases?
    answer: Bias decreases, variance increases. Total error often forms a U-shape.
    kind: check
  - id: bv-feynman
    prompt: Explain bias-variance without formulas.
    answer: >-
      Bias is being consistently wrong (too simple). Variance is being wildly different
      when the training data changes (too flexible). Good models balance both.
    kind: feynman
  - id: bv-trap
    prompt: Can you eliminate irreducible error with a better model?
    answer: >-
      No. Irreducible error comes from noise and missing features. Better models
      reduce bias and variance, not Bayes error.
    kind: trap
lab_ids: []
---

## L0 Glean

**Source:** Fortmann-Roe bias-variance article; ESL §7.3.

When a model performs poorly, ask: is it because it cannot capture the pattern (bias), or because it chases noise (variance)? The tradeoff is the central diagnostic for model complexity.

## L1 Intuition

- **Bias** — systematic error from wrong assumptions. A straight line fit to a curved relationship is biased: always off in the same direction.
- **Variance** — sensitivity to training data. A high-degree polynomial wiggles to hit every training point; change the data slightly and the curve changes a lot.
- **Irreducible error** — noise in the world. Even the true function plus noise has a floor you cannot beat.

Simple models: high bias, low variance. Complex models: low bias, high variance. The sweet spot minimizes total error.

## L1 Formal

For squared loss at point \(x\), with true function \(f(x)\) and noise \(\varepsilon\) (mean 0, variance \(\sigma^2\)):

\[
\mathbb{E}\big[(y - \hat{f}(x))^2\big] = \underbrace{\big(\mathbb{E}[\hat{f}(x)] - f(x)\big)^2}_{\text{Bias}^2} + \underbrace{\mathbb{E}\big[(\hat{f}(x) - \mathbb{E}[\hat{f}(x)])^2\big]}_{\text{Variance}} + \sigma^2
\]

**Tag:** `RESULT` — decomposition for squared loss under standard assumptions (ESL Thm 7.1).

**Heuristic:** increasing complexity ↓ bias, ↑ variance — tagged `HEURISTIC` because the curve shapes depend on model class and data.

## L2 Compress

**Mechanism:** Training minimizes error on a finite sample. Too simple → underfit (bias). Too flexible → fits noise (variance). Validation error traces a U-curve vs complexity.

**When it fails:**
- Misspecified loss (bias-variance story differs for 0-1 loss vs squared loss).
- Heavy regularization blurs the complexity axis (L2 shrinks variance without adding parameters).
- Double descent in overparameterized nets — variance does not always monotonically increase.

**Sketch:** k-NN with k=1: low bias, high variance on noisy data. k=100: high bias, low variance. Optimal k in between on validation.

## L3 Essence

- **One sentence:** Prediction error splits into how wrong you are on average (bias²), how much your model jumps when data changes (variance), and noise you cannot remove.
- **Formula cue:** \(\text{Error} = \text{Bias}^2 + \text{Variance} + \sigma^2\)
- **Trap:** Chasing zero training error — you are fitting noise, not signal (variance explosion).
- **Explain to a friend:** Bias is being consistently wrong; variance is being wildly inconsistent; good models sit in the middle.

## Traps

- Using training error to judge generalization (ignores variance).
- Assuming more parameters always help (variance cost).
- Confusing high validation error with only bias (could be either — diagnose with learning curves).
- Treating the decomposition as exact for all losses and all model classes.

## Sources

- src-bias-variance: Fortmann-Roe bias-variance article
- ESL §7.3 (accepted external)
