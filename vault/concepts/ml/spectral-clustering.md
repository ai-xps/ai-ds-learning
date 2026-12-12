---
id: spectral-clustering
title: Spectral clustering
slug: spectral-clustering
domain: ml
status: distilled
prerequisites:
  - clustering-overview
see_also:
  - k-means
  - dbscan
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: spec-graph
    prompt: What does spectral clustering cluster first?
    answer: A graph built from affinity/similarity W, then k-means on eigenvectors of the graph Laplacian (not always raw x).
    kind: check
  - id: spec-when
    prompt: When use spectral over k-means?
    answer: Non-convex clusters (two moons, rings), graph/community structure, similarity already natural (networks, RBF affinity).
    kind: check
  - id: spec-trap
    prompt: Practical cost concern?
    answer: Building dense n×n affinity and eigendecomposition is O(n²) or O(n³) — costly for large n.
    kind: trap
lab_ids: []
---

## L0 Glean

Uses graph spectrum to separate non-linearly separable groups. **Used when:** k-means fails on curved manifolds, image segmentation (Ng-Jordan-Weiss), community detection prototypes.

## L1 Intuition

Connect similar points with edges (affinity). Spectral embedding spreads groups apart in eigenvector space; k-means in that space cuts the graph cleanly.

**Use when:** two moons, concentric rings, kNN/RBF affinity makes sense.

**Avoid:** huge n without sparsifying graph; noisy affinity without tuning σ or neighbors.

## L1 Formal

Affinity \(W_{ij}\), degree \(D_{ii}=\sum_j W_{ij}\), Laplacian \(L=D-W\) (or normalized). Use first \(K\) eigenvectors of \(L\); row-normalize; k-means rows.

## L2 Compress

**When used:** non-linear cluster boundaries, semi-supervised graph cuts, NLP similarity graphs (small/medium).

**Pipeline:** build sparse kNN graph → normalized Laplacian → embed → k-means.

## L3 Essence

- **One sentence:** Spectral clustering cuts a similarity graph via Laplacian eigenmaps — use when clusters are connected in graph space but not convex in raw features.
- **Formula cue:** Embed with eigenvectors of \(L=D-W\); cluster embedded points
- **Trap:** Dense affinity on large n without sparsity.
- **Explain to a friend:** Draw friendship lines between similar points, then split the social graph into K tight-knit islands.

## Traps

- Affinity parameter sensitivity (RBF σ).
- Eigenvector sign / multiplicity ambiguity.
- Interpreting eigenvalues without checking stability.

## Sources

- src-clustering-isl
