---
id: gmm-clustering
title: Gaussian mixture models (GMM) for clustering
slug: gmm-clustering
domain: ml
status: distilled
prerequisites:
  - clustering-overview
  - bias-variance
see_also:
  - k-means
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - RESULT
  - HEURISTIC
confidence: high
recall:
  - id: gmm-soft
    prompt: How are GMM assignments different from k-means labels?
    answer: GMM gives posterior probabilities p(z=k|x) — soft membership; k-means is hard 0/1 assignment.
    kind: check
  - id: gmm-when
    prompt: When prefer GMM over k-means?
    answer: Elliptical clusters, need likelihoods/BIC for K, soft assignments, generative scoring of new points.
    kind: check
  - id: gmm-em
    prompt: What algorithm fits GMMs?
    answer: >-
      Expectation-Maximization (E-step responsibilities; M-step update pi, mu, Sigma).
    kind: check
  - id: gmm-trap
    prompt: What goes wrong with full covariance in high dimension?
    answer: Many parameters → overfitting, singular covariances; use tied/diag constraints or regularization.
    kind: trap
lab_ids: []
---

## L0 Glean

Model-based clustering: data drawn from mixture of Gaussians. **Used when:** soft segmentation, anomaly via low \(p(x)\), BIC model selection for K.

## L1 Intuition

Each cluster is a bell-shaped cloud (ellipse in 2D). Every point has a **fractional** belonging to each cluster. EM fits means, covariances, and mixing weights.

**Use when:** overlapping groups, need “60% A, 40% B”, finance/regime-ish elliptical blobs.

**Avoid:** very high d without covariance constraints; categorical-only data without mixture models for discrete.

## L1 Formal

\(p(x) = \sum_{k=1}^K \pi_k \mathcal{N}(x|\mu_k, \Sigma_k)\). EM maximizes log-likelihood. k-means ≈ GMM with equal spherical covariances (`HEURISTIC` limit).

## L2 Compress

**When used:** speaker diarization-ish features, multi-modal continuous sensors, initialization-sensitive k-means replacement with BIC sweep.

**Select K:** BIC/AIC on validation likelihood; hold-out log-likelihood if generative use matters.

## L3 Essence

- **One sentence:** GMM clusters with soft probabilities and elliptical shapes — use when you need a generative mixture, not just hard partitions.
- **Formula cue:** \(p(x)=\sum_k \pi_k \mathcal{N}(x|\mu_k,\Sigma_k)\); EM fit
- **Trap:** Full \(\Sigma_k\) in high dimensions without constraints.
- **Explain to a friend:** Several overlapping bell curves generate the data; EM learns each bell’s center, stretch, and weight.

## Traps

- Singular covariances (duplicate points, collinearity).
- Label switching (cluster index arbitrary).
- Assuming Gaussian when tails are heavy (use robust or other mixtures).

## Sources

- src-clustering-isl
