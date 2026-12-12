---
id: mean-shift
title: Mean shift clustering
slug: mean-shift
domain: ml
status: distilled
prerequisites:
  - clustering-overview
see_also:
  - dbscan
  - k-means
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: ms-kernel
    prompt: What does bandwidth control in mean shift?
    answer: Kernel width — how far points influence the density hill climb; sets scale of clusters found.
    kind: check
  - id: ms-when
    prompt: When use mean shift?
    answer: Unknown K, find modes of density, image tracking/segmentation prototypes, moderate n with tuned bandwidth.
    kind: check
  - id: ms-trap
    prompt: Scalability issue?
    answer: Naive mean shift is expensive O(n²) per iteration — use accelerations or other methods at large n.
    kind: trap
lab_ids: []
---

## L0 Glean

Non-parametric mode seeking. Points shift toward mean of neighbors in kernel. **Used when:** blob count emerges from data, bandwidth interpretable (e.g. spatial scale).

## L1 Intuition

Each point climbs the density surface toward the average of nearby points. Points landing at same mode form a cluster. K is **not** fixed upfront.

**Use when:** computer vision (color/mode tracking), exploratory “how many bumps?” with clear bandwidth.

## L1 Formal

For each x, iterative update \(x \leftarrow \frac{\sum_i K((x_i-x)/h) x_i}{\sum_i K((x_i-x)/h)}\) until convergence. Merge modes within tolerance.

## L2 Compress

**When used:** image segmentation, spatial hotspot detection with physical h.

**Avoid:** high-dimensional sparse data without careful bandwidth; big n without fast mean shift.

## L3 Essence

- **One sentence:** Mean shift finds density peaks by hill-climbing — use when K is unknown and bandwidth has physical meaning.
- **Formula cue:** Iterate kernel-weighted mean until convergence; merge modes
- **Trap:** Default bandwidth on unscaled high-d data.
- **Explain to a friend:** Everyone walks uphill toward the crowd center until they stop at a hilltop; each hilltop is a cluster.

## Traps

- Many small spurious modes with small h.
- One giant cluster with huge h.

## Sources

- src-clustering-isl
