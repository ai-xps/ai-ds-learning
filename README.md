# AI / DS Learning System

A markdown vault plus Python CLI that encodes how you learn complex data science and AI concepts: **glean → understand → Feynman-stress → distill → review → export**.

The vault is the database. The CLI is the hood. An app later reads the same files.

## Quick start

```bash
cd AI_DS_Learning
python -m venv .venv && source .venv/bin/activate
pip install -e .

# Optional: local MPS labs
pip install -e ".[compute]"

# Inspect device / unified memory
python -m learn device

# Validate seed concepts
python -m learn check --all

# Export condensed essence cards
python -m learn export essence --all

# Spaced review session
python -m learn review

# Run seed gradient-descent lab (requires [compute])
python -m learn lab run gradient-descent
```

## Vault layout

```
vault/concepts/{domain}/{slug}.md   # One idea per file
vault/sources/{id}.md               # Provenance
vault/reviews/state.json            # SM-2 lite review state
vault/labs/results/*.json           # Local compute artefacts
vault/exports/                      # Generated essence packs
```

## CLI commands

| Command | Purpose |
|---------|---------|
| `learn new concept` | Create concept from template |
| `learn ingest` | Create source + stub concept from a file |
| `learn check` | Schema + layer gates |
| `learn review` | Active recall with spaced repetition |
| `learn export essence` | Sweet condensed notes |
| `learn export read-order` | Time-boxed study paths |
| `learn graph` | Prerequisite mermaid diagram |
| `learn device` | Unified-memory / MPS probe |
| `learn lab run` | Optional local compute lab |

## ISLP (full book RAG + chapter concepts)

PDF from [ISLP download page](https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html) → local `vault/sources/islp/ISLP_website.pdf`.

```bash
pip install -e ".[rag]"
python -m learn rag build islp          # 939 chunks + 13 chapter concepts
python -m learn rag search "lasso regression"
```

Hub: [islp-curriculum](vault/concepts/data/islp-curriculum.md) · Details: [docs/RAG.md](docs/RAG.md)

## Docs

- [SYSTEM.md](docs/SYSTEM.md) — architecture and data model
- [PEDAGOGY.md](docs/PEDAGOGY.md) — why each field exists
- [COMPUTE.md](docs/COMPUTE.md) — local unified-memory policy
- [RAG.md](docs/RAG.md) — ISLP chunking and search

## Seed concepts

Three worked examples prove the format:

1. **Train / validation / test** (`eval/train-val-test`)
2. **Bias–variance** (`ml/bias-variance`)
3. **Gradient descent** (`optimisation/gradient-descent`)

## Clustering track (`ml/`)

Start with **[clustering-overview](vault/concepts/ml/clustering-overview.md)** (when to use which method), then:

| Method | Concept id | Typical use |
|--------|------------|-------------|
| k-means | `k-means` | Fast spherical segments, known/search K |
| k-medoids (PAM) | `k-medoids` | Robust centers, outliers, custom metrics |
| Hierarchical | `hierarchical-clustering` | Dendrogram, small/medium n |
| DBSCAN | `dbscan` | Arbitrary shape, noise, unknown K |
| OPTICS | `optics` | Multi-scale density |
| GMM + EM | `gmm-clustering` | Soft assignments, ellipses, BIC for K |
| Spectral | `spectral-clustering` | Graph / non-convex clusters |
| Mean shift | `mean-shift` | Mode finding, bandwidth-driven K |
| BIRCH | `birch` | Very large n, streaming summaries |
| Affinity propagation | `affinity-propagation` | Exemplars, unknown K, moderate n |

```bash
python -m learn check --strict
python -m learn export essence --id clustering-overview
python -m learn graph
```

## Design principles

- **Progressive summarization:** L0 → L3 layers; essence export is a projection, not the only copy.
- **Dual track:** Intuition before Formal.
- **Active recall:** Reviews quiz `recall[]` items, not the essay.
- **Local first:** Compute stays on this Mac (MPS when available). No silent cloud GPU.
- **App-ready schema:** JSON Schema + parseable markdown sections.

## Sibling repositories

These stay separate. This vault does not import them.

- [clinical-term-kg](https://github.com/ai-xps/clinical-term-kg) uses the same rule taught here: choose floors on a development split, freeze hashes, then score held-out.
- [healthcare-intel-platform](https://github.com/ai-xps/healthcare-intel-platform) is where that projection is loaded beside retrieval.
- [finetune-model-lab](https://github.com/ai-xps/finetune-model-lab) trains answer, abstain, and refuse behaviour with the same held-out honesty.
- [ai-engineering-bridge](https://github.com/ai-xps/ai-engineering-bridge) is the map of Segment 1.

## What stays on your machine

*An Introduction to Statistical Learning* (James, Witten, Hastie, Tibshirani, Taylor; Springer, 2023) is copyrighted. The PDF, the chunk file, and the chapter notes that quote it are gitignored. Rebuild them locally after you download the PDF from [statlearning.com](https://www.statlearning.com/):

```bash
python -m learn rag build islp
```

A rebuild refreshes the local chapter extract. Distillations already written in L1–L3 are kept.

## Explainer Q&A

Fifty progressive questions for walkthroughs and interviews: [docs/EXPLAINER_QA.md](docs/EXPLAINER_QA.md).
