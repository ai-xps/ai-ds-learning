---
id: islp-curriculum
title: ISLP curriculum hub
slug: islp-curriculum
domain: data
status: distilled
prerequisites: []
see_also:
  - islp-ch01-introduction
  - islp-ch02-statistical-learning
  - islp-ch12-unsupervised
  - clustering-overview
  - train-val-test
  - bias-variance
source_ids:
  - src-islp-python
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: islp-order
    prompt: What is the recommended read order through ISLP for practical DS?
    answer: >-
      Ch1 overview → Ch2 statistical learning → Ch3 regression → Ch4 classification
      → Ch5 resampling → Ch6 regularization → Ch7 nonlinear → Ch8 trees → Ch9 SVM
      → Ch10 deep learning → Ch11 survival (if needed) → Ch12 unsupervised → Ch13
      multiple testing. Pair each chapter lab with vault atomic concepts.
    kind: check
  - id: islp-rag
    prompt: Where is the full ISLP text for RAG search?
    answer: On your machine, in vault/rag/islp/chunks.jsonl, after python -m learn rag build islp. The book text is not published.
    kind: check
lab_ids: []
---

## L0 Glean

**Book:** *An Introduction to Statistical Learning with Applications in Python* (ISLP, 2023).

**Download:** [ISLP PDF redirect](https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html) · [statlearning.com](https://www.statlearning.com/)

**Local only:** the PDF, the chunk file, and the chapter notes that quote the book. They are gitignored because the book is copyrighted. Build them with `python -m learn rag build islp` after downloading the PDF.

**Vault mapping:** One local concept per chapter (`islp-ch01` … `islp-ch13`). Those files stay on your machine. Atomic notes in this repository (for example `bias-variance`, `k-means`) distill further.

## L1 Intuition

ISLP is the spine of the vault: read a chapter, run the Python lab, then distill into L1–L3 on the chapter note or split atomic concepts. Use `learn rag search` to pull passages while writing.

## L1 Formal

Corpus manifest: `vault/rag/islp/manifest.json` lists PDF page ranges per chapter.

## L2 Compress

| Phase | Chapters | Vault focus |
|-------|----------|-------------|
| Foundations | 1–2 | `islp-ch01`, `islp-ch02`, `bias-variance` |
| Supervised core | 3–6 | regression, classification, `train-val-test` |
| Flexible models | 7–9 | trees, SVM |
| Modern | 10 | `gradient-descent`, DL |
| Unsupervised | 12 | `clustering-overview` + method notes |
| Inference at scale | 13 | multiple testing |

## L3 Essence

- **One sentence:** ISLP is the reading spine. This repository stores original concept cards. The book PDF and the chapter extracts stay on your machine.
- **Formula cue:** Search `learn rag search "<topic>"`; distill with `learn export essence`.
- **Trap:** Treating L0 PDF extract as already learned — you still owe L1–L3 and recall.
- **Explain to a friend:** The book lives in chunks you can search; your job is to compress each chapter into cards you can review.

## Traps

- Skipping labs (half the learning is in ISLP Python code).
- Duplicating entire chapters in notes instead of atomic concepts + links.
- Ignoring Ch. 5/13 when doing many hypothesis tests.

## Sources

- src-islp-python
