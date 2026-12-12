---
id: optics
title: OPTICS (ordering points to identify clustering structure)
slug: optics
domain: ml
status: distilled
prerequisites:
  - clustering-overview
  - dbscan
see_also:
  - dbscan
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: optics-vs-dbscan
    prompt: Why OPTICS instead of DBSCAN?
    answer: Varying density — OPTICS produces reachability ordering to extract clusters at multiple eps levels; DBSCAN uses one global eps.
    kind: check
  - id: optics-when
    prompt: When use OPTICS?
    answer: Explore density structure, multi-scale clusters, DBSCAN eps unclear; medium n with distance matrix cost acceptable.
    kind: check
  - id: optics-trap
    prompt: What do you still need after OPTICS ordering?
    answer: Extract clusters from reachability plot (xi method, etc.) — ordering alone is not final labels.
    kind: trap
lab_ids: []
---

## L0 Glean

Extension of DBSCAN ideas: **ordering** by density reachability. **Used when:** density varies across space and single eps fails.

## L1 Intuition

Similar to DBSCAN but records **how far** you must stretch eps to connect points. Plot reachability → valleys = clusters at different scales.

**Use when:** astronomy/geospatial varying density, exploratory alternative to HDBSCAN family.

## L1 Formal

Core distance, reachability distance, ordering \(\mathcal{O}\). Cluster extraction via threshold on reachability (implementation-specific).

## L2 Compress

**When used:** after DBSCAN fails with one eps; sanity-check density landscape.

**Avoid:** very large n without approximate methods.

## L3 Essence

- **One sentence:** OPTICS orders points by density reachability so you can see multi-scale clusters — use when DBSCAN’s single eps is too brittle.
- **Formula cue:** Reachability ordering + extract valleys from plot
- **Trap:** Stopping at the plot without extracting stable cluster labels.
- **Explain to a friend:** Line people up by how deep in a crowd they sit, then spot valleys in the line as separate gatherings.

## Traps

- Confusing ordering with final segmentation.
- Same high-d distance issues as DBSCAN.

## Sources

- src-clustering-isl
