---
id: hierarchical-clustering
title: Hierarchical (agglomerative) clustering
slug: hierarchical-clustering
domain: ml
status: distilled
prerequisites:
  - clustering-overview
see_also:
  - k-means
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: hier-dendro
    prompt: What extra artifact does hierarchical clustering give you vs k-means?
    answer: A dendrogram (merge tree) showing nested groups at all levels; you cut the tree to get K.
    kind: check
  - id: hier-linkage
    prompt: What does Ward linkage tend to favor?
    answer: Compact, similar-variance clusters (merges that minimize increase in within-cluster variance).
    kind: check
  - id: hier-when
    prompt: When is hierarchical clustering preferred?
    answer: Small/medium n, need multi-scale structure, heatmaps with tree ordering, exploratory K without fixing upfront.
    kind: check
  - id: hier-trap
    prompt: Why not hierarchical on 1M rows?
    answer: Agglomerative needs O(n²) memory/time for naive implementations — use k-means/BIRCH at scale.
    kind: trap
lab_ids: []
---

## L0 Glean

**Agglomerative:** start with n clusters, merge until one. **Divisive** (split top-down) less common. **Used when:** biologists’ heatmaps, taxonomies, any “how nested are groups?” question.

## L1 Intuition

Each point is its own cluster. Repeatedly merge the two **closest** clusters (linkage rule decides “closest”). Draw the merge history as a tree; cut horizontally for K clusters.

**Use when:** n up to low tens of thousands (with efficient implementations), dendrogram visualization, comparing K without re-running.

**Avoid:** massive datasets, need for noise points (use DBSCAN).

## L1 Formal

Linkage between clusters \(A,B\): single \( \min_{a\in A,b\in B} d(a,b)\); complete \( \max\); average; Ward: minimize \(\Delta\) within-cluster SS.

Cut dendrogram at height \(h\) → partition. No global objective like k-means once linkage chosen (`HEURISTIC` interpretation).

## L2 Compress

**When used:** gene expression heatmaps, document similarity trees, survey item grouping, sanity check before picking K for k-means.

**Linkage choice:** Ward + Euclidean ≈ k-means spirit; single linkage → chaining elongated clusters.

## L3 Essence

- **One sentence:** Hierarchical clustering builds a merge tree so you can choose K after seeing structure — best for small/medium n and dendrogram workflows.
- **Formula cue:** Merge argmin\(_{A,B}\) linkage\((A,B)\); cut tree for K clusters
- **Trap:** Running agglomerative clustering on huge n or interpreting linkage without checking chaining.
- **Explain to a friend:** Keep merging the two closest groups until everyone is one family tree, then cut the tree where it makes sense.

## Traps

- Irreversible merges (greedy).
- Single-link chaining on noise.
- Confusing tree height with meaningful distance without scaling.

## Sources

- src-clustering-isl
