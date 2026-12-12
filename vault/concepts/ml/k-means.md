---
id: k-means
title: k-means clustering
slug: k-means
domain: ml
status: distilled
prerequisites:
  - clustering-overview
see_also:
  - k-medoids
  - gmm-clustering
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: km-objective
    prompt: What does k-means minimize?
    answer: Within-cluster sum of squared Euclidean distances to centroids (WCSS / inertia).
    kind: check
  - id: km-when
    prompt: When is k-means a good default?
    answer: >-
      Medium n, roughly spherical/equal-variance clusters, Euclidean geometry after
      scaling, and you can choose or search K; need speed (Lloyd, mini-batch variants).
    kind: check
  - id: km-feynman
    prompt: Explain k-means without jargon.
    answer: >-
      Pick K meeting points, assign everyone to the nearest meeting point, move each
      meeting point to the average of its group, repeat until stable.
    kind: feynman
  - id: km-trap
    prompt: When does k-means fail badly?
    answer: >-
      Elongated, nested, or varying-density clusters; outliers pulling centroids;
      wrong K; unscaled features; categorical data without encoding.
    kind: trap
lab_ids: []
---

## L0 Glean

Workhorse partition clustering. Lloyd’s algorithm alternates assignment and update. **Used when:** fast segmentation, vector quantization, initialization for GMM, large-scale pipelines (mini-batch k-means in sklearn).

## L1 Intuition

Place K “centers” in feature space. Everyone joins the nearest center. Recompute each center as the mean of its members. Repeat. Result depends on **random init** — use k-means++ and multiple restarts.

**Use when:** blobs of similar size, roughly round in Euclidean space (e.g. standardized RFM, embedding clusters).

**Avoid when:** two moons, rings, or one cluster inside another — use DBSCAN or spectral.

## L1 Formal

Minimize \(\sum_{k=1}^K \sum_{i: z_i=k} \|x_i - \mu_k\|_2^2\). Assignment: \(z_i = \arg\min_k \|x_i-\mu_k\|^2\). Update: \(\mu_k = \frac{1}{|C_k|}\sum_{i:z_i=k} x_i\).

Complexity: roughly \(O(n K d \cdot \text{iterations})\). Converges to local minimum (`HEURISTIC` global quality).

## L2 Compress

**When used in practice:** customer segments, color quantization, document clustering on TF-IDF (after scaling), pre-clustering for hierarchical refinement.

**Tune:** K via elbow, silhouette, domain; `n_init`; max_iter; optionally mini-batch for big data.

**Sketch:** Standardize 10k users × 20 features → k-means++ K=4 → profile centroids for marketing.

## L3 Essence

- **One sentence:** k-means splits data into K spherical groups by iteratively moving centroids to cluster means — fast default after scaling when clusters look like balls.
- **Formula cue:** \(\min \sum_k \sum_{i:z_i=k} \|x_i-\mu_k\|^2\)
- **Trap:** Applying k-means to non-spherical or unscaled data and trusting the labels.
- **Explain to a friend:** Repeat “nearest center, then average” until the groups stop moving.

## Traps

- Local minima from bad initialization.
- Empty clusters (rare with k-means++).
- Confusing inertia across different K without relative metrics.

## Sources

- src-clustering-isl
