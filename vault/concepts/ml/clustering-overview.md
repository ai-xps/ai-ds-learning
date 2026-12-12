---
id: clustering-overview
title: Clustering methods — when to use which
slug: clustering-overview
domain: ml
status: distilled
prerequisites: []
see_also:
  - k-means
  - k-medoids
  - hierarchical-clustering
  - dbscan
  - optics
  - gmm-clustering
  - spectral-clustering
  - mean-shift
  - birch
  - affinity-propagation
source_ids:
  - src-clustering-isl
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: clust-goal
    prompt: What is clustering trying to do?
    answer: >-
      Partition unlabeled data into groups so items in the same group are more
      similar than to items in other groups (unsupervised structure discovery).
    kind: check
  - id: clust-pick
    prompt: When do you pick k-means vs DBSCAN vs hierarchical vs GMM?
    answer: >-
      k-means: spherical, similar-size clusters, known or tunable K, medium n.
      DBSCAN: arbitrary shape, noise points, unknown K. Hierarchical: dendrogram
      and multi-scale cuts, small/medium n. GMM: soft assignments, elliptical clusters,
      probabilistic scores. Spectral: graph/non-convex structure. k-medoids: robust
      to outliers with same K-means spirit. Mean shift: blob finding without K.
      BIRCH: very large n streaming summaries.
    kind: check
  - id: clust-feynman
    prompt: Explain clustering to a friend in one sentence.
    answer: >-
      Group similar things together when nobody told you the groups — like sorting
      a mixed box of screws by size and thread without labels.
    kind: feynman
  - id: clust-trap
    prompt: Why can clustering be misleading?
    answer: >-
      Clusters may not exist in the data; scaling and distance choice change results;
      algorithms impose shape (e.g. k-means assumes spheres); and without labels
      there is no single ground truth.
    kind: trap
lab_ids: []
---

## L0 Glean

**Source:** ISL Ch. 10; ESL Ch. 14 (unsupervised learning).

Clustering is **unsupervised**: no target label. You choose an algorithm, a **dissimilarity** (usually distance after scaling), and often **K** or density parameters. The output is labels (hard or soft) used for exploration, segmentation, feature engineering, or anomaly screening.

**When clustering is the right tool:** exploratory data analysis, customer/market segmentation, document/topic grouping, image compression (k-means), pre-processing for supervised learning, detecting outliers (DBSCAN noise).

**When it is the wrong tool:** you have labels and care about prediction (use supervised learning); causal groups (clustering finds similarity, not causes); high-stakes decisions without validation (clusters need external sanity checks).

## L1 Intuition

Think **similarity → groups**. Different algorithms define “group” differently:

| Method | Mental model | Use when |
|--------|--------------|----------|
| **k-means** | Find K center points; each point joins nearest center | Fast baseline; clusters roughly round and similar size; you can pick or search K |
| **k-medoids (PAM)** | Like k-means but centers are real data points | Outliers break k-means means; need robust medoids; small/medium n |
| **Hierarchical (agglomerative)** | Start with each point alone; merge closest groups until one tree | Want a **dendrogram**; explore K after the fact; n not huge |
| **DBSCAN** | Dense regions = clusters; sparse = noise | **Arbitrary shapes**; unknown K; want **outliers** labeled noise |
| **OPTICS** | Ordering by density reachability (DBSCAN family) | Varying density; exploratory density structure |
| **GMM + EM** | Mixture of Gaussians; soft membership | **Elliptical** clusters; need probabilities; model-based scoring (BIC for K) |
| **Spectral clustering** | Cluster on graph Laplacian eigenvectors | **Non-convex** / manifold structure; graph-like similarity |
| **Mean shift** | Climb density hills to modes | Unknown K; blob detection; moderate n (costly at scale) |
| **BIRCH** | Summarize data in CF tree, then cluster summaries | **Very large n**; streaming/mini-batch style clustering |
| **Affinity propagation** | Messages between points choose exemplars | Unknown K; exemplar-based; smaller n |

**Always do first:** scale continuous features (standardize or min-max); handle mixed types (Gower, one-hot + weight, or model-based); inspect with PCA/UMAP **colored by cluster** — not as the clusterer itself unless you deliberately pipeline.

## L1 Formal

Given observations \(x_1,\ldots,x_n\), clustering seeks partition \(\mathcal{C}=\{C_1,\ldots,C_K\}\) or assignments \(z_i\) minimizing within-group dissimilarity.

- **k-means:** minimize \(\sum_{k=1}^K \sum_{i:z_i=k} \|x_i - \mu_k\|^2\) (Lloyd’s algorithm; local minima).
- **k-medoids:** minimize \(\sum_k \sum_{i:z_i=k} d(x_i, m_k)\) with medoids \(m_k\) (PAM; NP-hard exact).
- **Agglomerative:** merge clusters with linkage \(d(C_a,C_b)\) — single (min), complete (max), average, Ward (variance increase).
- **DBSCAN:** \(\epsilon\)-neighborhood density; core/border/noise points; clusters = connected core components.
- **GMM:** \(p(x)=\sum_{k=1}^K \pi_k \mathcal{N}(x|\mu_k,\Sigma_k)\); fit via EM; assignments = posterior \(p(z=k|x)\).
- **Spectral:** build affinity \(W\); use eigenvectors of Laplacian \(L=D-W\) for k-means in embedded space.

**Validation (no labels):** silhouette, Calinski–Harabasz, Davies–Bouldin, stability across subsamples — all **heuristics** (`HEURISTIC`). With partial labels: ARI, NMI.

## L2 Compress

**Decision flow:**

1. **Need noise/outliers explicit?** → DBSCAN / OPTICS (not plain k-means).
2. **Need dendrogram or many K views?** → hierarchical.
3. **Need soft scores or ellipses?** → GMM.
4. **Huge n?** → BIRCH or mini-batch k-means; avoid full hierarchical \(O(n^2)\) memory.
5. **Weird shapes / two moons?** → spectral or DBSCAN; k-means will fail (`HEURISTIC`).
6. **Production baseline?** → k-means on standardized data + sweep K with silhouette/domain check.

**Mechanism failures:** curse of dimensionality (distance concentrates); categorical without proper metric; imbalanced cluster sizes (k-means splits poorly); varying density (DBSCAN \(\epsilon\) too global).

**Sketch:** Customer RFM features, standardized → k-means K=5 for marketing segments. Fraud: DBSCAN on transaction embeddings → noise = rare patterns. Genomics: hierarchical heatmap + dendrogram cuts.

## L3 Essence

- **One sentence:** Pick clustering by **cluster shape**, **noise**, **size n**, and whether you need **K fixed**, a **tree**, or **probabilities** — then validate visually and with stability, not vanity metrics alone.
- **Formula cue:** k-means: \(\sum_k\sum_{i:z_i=k}\|x_i-\mu_k\|^2\); DBSCAN: density-connected \(\epsilon\)-neighborhoods; GMM: \(\sum_k \pi_k \mathcal{N}(x|\mu_k,\Sigma_k)\).
- **Trap:** Running k-means on raw mixed-scale features and treating the result as “natural groups.”
- **Explain to a friend:** Clustering is sorting by similarity when you don’t have names for the piles — but the algorithm still guesses what “similar” means.

## Traps

- Assuming clusters are “real” rather than algorithm + metric artifacts.
- Using k-means for non-spherical data without checking.
- Ignoring **scaling** and **missing data** handling.
- Picking K only by elbow without business or stability checks.
- Confusing clustering quality with downstream task performance.

## Sources

- src-clustering-isl: ISL Ch. 10 clustering overview
