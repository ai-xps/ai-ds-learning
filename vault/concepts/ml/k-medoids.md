---
id: k-medoids
title: k-medoids (PAM)
slug: k-medoids
domain: ml
status: distilled
prerequisites:
  - clustering-overview
  - k-means
see_also:
  - dbscan
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: km-medoid-def
    prompt: How is a medoid different from a centroid?
    answer: A medoid is an actual data point minimizing total dissimilarity to its cluster; a centroid is usually a mean and may not be an observation.
    kind: check
  - id: km-medoid-when
    prompt: When use k-medoids over k-means?
    answer: Outliers present; arbitrary metric (e.g. Gower); need robust representatives; small/medium n where PAM is feasible.
    kind: check
  - id: km-medoid-trap
    prompt: Main scalability limitation?
    answer: Classic PAM is O(n²) per swap — impractical for very large n (use CLARA sampling or other approximations).
    kind: trap
lab_ids: []
---

## L0 Glean

Partition clustering like k-means but centers are **observed points**. **Used when:** robustness matters more than speed; mixed metrics via chosen dissimilarity.

## L1 Intuition

Pick K actual data points as “exemplars.” Assign each point to nearest medoid. Swap medoids if total distance improves. Outliers pull k-means means; medoids resist.

**Use when:** small customer sets with outliers, categorical-heavy Gower distance, interpretable “typical member” per segment.

## L1 Formal

Minimize \(\sum_{k=1}^K \sum_{i:z_i=k} d(x_i, m_k)\) with medoids \(m_k \in \{x_1,\ldots,x_n\}\). PAM: swap steps; CLARA: sample subsets.

## L2 Compress

**When used:** robust market segments, facility location style “representative store” problems, any k-means-shaped task with non-Euclidean \(d\).

**Avoid:** millions of rows without CLARA/approximation.

## L3 Essence

- **One sentence:** k-medoids is k-means with real data points as centers — use when outliers or custom distances break mean-based centroids.
- **Formula cue:** \(\min \sum_k \sum_{i:z_i=k} d(x_i, m_k)\), \(m_k\) a data point
- **Trap:** Running full PAM on huge n without sampling.
- **Explain to a friend:** Pick K real people as group captains and swap captains until total travel distance shrinks.

## Traps

- Confusing medoid with median per feature (multivariate medoid is different).
- Same K and scaling issues as k-means for cluster shape.

## Sources

- src-clustering-isl
