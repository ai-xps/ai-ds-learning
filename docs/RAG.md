# Local RAG (ISLP)

Retrieval chunks live **on disk** next to the vault — no cloud embedding service.

## ISLP corpus

1. Download PDF (once) — redirect from [ISLP PDF page](https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html) → Google Drive; saved locally at `vault/sources/islp/ISLP_website.pdf` (gitignored, ~19 MB).

2. Build chunks + chapter concepts:

```bash
pip install -e ".[rag]"
python -m learn rag build islp
```

Outputs:

- `vault/rag/islp/chunks.jsonl` — one JSON object per chunk (`id`, `chapter`, `text`, page range)
- `vault/rag/islp/manifest.json` — build metadata
- `vault/sources/src-islp-python.md` — provenance
- `vault/concepts/{domain}/islp-ch*.md` — one **gleaned** concept per chapter (L0 = extracted text; you distill L1–L3)

3. Search (keyword overlap, no GPU):

```bash
python -m learn rag search "bias variance tradeoff"
python -m learn rag search "k-means clustering"
```

## Workflow with distillation

1. `learn rag search` → find passage  
2. Edit matching `islp-chXX` concept (or atomic child concepts you split off)  
3. `learn check` → `learn export essence` when gates pass  
4. `learn review` for recall items  

## Limitations

- **Not** a substitute for reading ISLP; L0 glean is machine extraction (OCR/font quirks possible).
- Keyword search only; vector embeddings deferred (local MLX/embedding adapter later).
- Respect Springer copyright: personal study use; do not redistribute the PDF.

## Chapter map

| Ch | Title | Concept id |
|----|-------|------------|
| 1 | Introduction | `islp-ch01-introduction` |
| 2 | Statistical Learning | `islp-ch02-statistical-learning` |
| 3 | Linear Regression | `islp-ch03-linear-regression` |
| 4 | Classification | `islp-ch04-classification` |
| 5 | Resampling Methods | `islp-ch05-resampling` |
| 6 | Regularization | `islp-ch06-regularization` |
| 7 | Beyond Linearity | `islp-ch07-beyond-linearity` |
| 8 | Tree-Based Methods | `islp-ch08-tree-methods` |
| 9 | SVMs | `islp-ch09-svm` |
| 10 | Deep Learning | `islp-ch10-deep-learning` |
| 11 | Survival Analysis | `islp-ch11-survival` |
| 12 | Unsupervised Learning | `islp-ch12-unsupervised` |
| 13 | Multiple Testing | `islp-ch13-multiple-testing` |

Ch. 12 links to your atomic clustering notes (`clustering-overview`, `k-means`, etc.).
