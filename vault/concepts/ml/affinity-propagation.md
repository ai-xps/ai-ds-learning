---
id: affinity-propagation
title: Affinity propagation
slug: affinity-propagation
domain: ml
status: distilled
prerequisites:
  - clustering-overview
see_also:
  - k-medoids
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: ap-exemplars
    prompt: What does affinity propagation choose as cluster centers?
    answer: Exemplars — actual data points selected by message passing on similarities, not preset K.
    kind: check
  - id: ap-when
    prompt: When use affinity propagation?
    answer: Unknown K, exemplar interpretation matters, similarity matrix already defined, moderate n (O(n²) messages).
    kind: check
  - id: ap-trap
    prompt: Main practical limitation?
    answer: Quadratic memory/time in n; preference parameter tuning; not for million-row tables.
    kind: trap
lab_ids: []
---

## L0 Glean

Message-passing selects exemplars and assignments. **Used when:** K unknown, want representative points (medoid-like), similarity custom.

## L1 Intuition

Each point votes whether it should be an exemplar and which exemplar to follow. Converges to K implied by data and **preference** (self-similarity bias).

**Use when:** small gene sets, prototype selection, image patch exemplars.

## L1 Formal

Similarity matrix S; messages update responsibilities and availabilities until convergence (`HEURISTIC`).

## L2 Compress

**When used:** interpretable exemplars without specifying K upfront.

**Avoid:** large n, need noise label like DBSCAN.

## L3 Essence

- **One sentence:** Affinity propagation picks real exemplars by message passing on similarities — use for moderate n when K should emerge and exemplars must be actual points.
- **Formula cue:** Message passing on S until exemplar assignments stabilize
- **Trap:** O(n²) cost and opaque preference tuning at scale.
- **Explain to a friend:** Data points gossip until they agree who represents whom as group spokesperson.

## Traps

- Preference too high → too many clusters.
- Symmetric S required; outliers skew messages.

## Sources

- src-clustering-isl
