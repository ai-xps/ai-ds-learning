---
id: dbscan
title: DBSCAN density clustering
slug: dbscan
domain: ml
status: distilled
prerequisites:
  - clustering-overview
see_also:
  - k-means
  - hierarchical-clustering
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: dbscan-params
    prompt: What do eps and min_samples control in DBSCAN?
    answer: >-
      eps is neighborhood radius; min_samples is count needed for a core point.
      Core points seed clusters; border attach; rest are noise.
    kind: check
  - id: dbscan-when
    prompt: When choose DBSCAN over k-means?
    answer: Unknown K, non-spherical clusters, need explicit noise/outlier label, varying density only with care (see OPTICS/HDBSCAN).
    kind: check
  - id: dbscan-trap
    prompt: What happens if eps is wrong?
    answer: Too small → mostly noise; too large → everything merges to one cluster.
    kind: trap
lab_ids: []
---

## L0 Glean

Density-based spatial clustering. **Used when:** anomaly detection, geographic clusters, arbitrary shapes, no fixed K.

## L1 Intuition

A **core point** has at least `min_samples` neighbors within distance **eps**. Core points link into clusters; border points attach; sparse points = **noise** (-1).

**Use when:** fraud/rare events as noise, spatial hotspots, two moons synthetic case.

**Avoid:** high-dimensional Euclidean distance without careful feature work; widely varying density with one global eps (try HDBSCAN/OPTICS).

## L1 Formal

Core: \(|N_\epsilon(x)| \geq \text{min\_samples}\). Directly density-reachable if in each other's eps-neighborhood via core chain. Clusters = maximal density-connected sets.

## L2 Compress

**When used:** GPS check-ins, network community pre-filter, embedding space “weird” points, manufacturing defect isolation.

**Tune:** k-distance plot for eps; min_samples often ≥ dim+1 heuristic.

## L3 Essence

- **One sentence:** DBSCAN finds dense blobs and labels sparsity as noise — use when K is unknown and shapes are not spherical.
- **Formula cue:** Core if \(|N_\epsilon(x)| \geq \text{min\_samples}\); clusters density-connected
- **Trap:** One eps for multi-density data without tuning or HDBSCAN.
- **Explain to a friend:** Crowds form groups; loners in empty space are outliers.

## Traps

- Border point ambiguity between clusters.
- Distance metric dominates (scale features).
- Reporting cluster count as stable without eps sensitivity analysis.

## Sources

- src-clustering-isl
