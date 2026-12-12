---
id: birch
title: BIRCH (large-scale clustering)
slug: birch
domain: ml
status: distilled
prerequisites:
  - clustering-overview
  - k-means
see_also:
  - k-means
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: birch-cf
    prompt: What does BIRCH summarize before clustering?
    answer: Clustering features (CF tree) — subcluster statistics (N, linear sums, squared sums) in a hierarchy.
    kind: check
  - id: birch-when
    prompt: When use BIRCH?
    answer: Very large n, streaming/one-pass memory budget, prelude to k-means on CF summaries; need incremental updates.
    kind: check
  - id: birch-trap
    prompt: Limitation vs density methods?
    answer: BIRCH + spherical micro-clusters — poor for arbitrary shapes and noise like DBSCAN unless hybrid pipeline.
    kind: trap
lab_ids: []
---

## L0 Glean

Balanced Iterative Reducing and Clustering using Hierarchies. **Used when:** dataset too big for repeated full k-means passes; sklearn BIRCH wraps CF tree + optional global clusterer.

## L1 Intuition

Scan data once, compress into a tree of **micro-cluster** stats. Cluster the leaves/summary nodes — not every raw row each time.

**Use when:** millions of rows, memory limit, approximate segmentation acceptable.

## L1 Formal

CF vector \((N, \vec{LS}, \vec{SS})\) for subclusters; radius threshold T and branching factor B control tree. Final clustering often k-means on subcluster centroids.

## L2 Compress

**When used:** log clustering, IoT sensor streams, first-pass reduction before detailed modeling.

**Pair:** BIRCH → k-means on subcluster centers for speed.

## L3 Essence

- **One sentence:** BIRCH clusters huge data by summarizing it in a CF tree first — use when n is too large for naive k-means memory/time.
- **Formula cue:** CF stats \((N,\vec{LS},\vec{SS})\); cluster summaries not all points
- **Trap:** Expecting non-spherical/noise-aware clusters from BIRCH alone.
- **Explain to a friend:** Summarize crowds into sticky notes, then group the sticky notes instead of every person.

## Traps

- Threshold T too loose → loss of detail.
- Non-spherical global structure still hard.

## Sources

- src-clustering-isl
