"""Build and search ISLP (Python) RAG corpus from local PDF."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from learn.paths import CONCEPTS, ROOT, SOURCES
from learn.vault import load_concept, parse_sections, save_concept, save_source, section_nonempty, slugify

PDF_PATH = SOURCES / "islp" / "ISLP_website.pdf"
RAG_DIR = ROOT / "vault" / "rag" / "islp"
CHUNKS_PATH = RAG_DIR / "chunks.jsonl"
MANIFEST_PATH = RAG_DIR / "manifest.json"
SOURCE_ID = "src-islp-python"

CHUNK_SIZE = 1800
CHUNK_OVERLAP = 250

CHAPTER_SCOPE: dict[int, str] = {
    1: "Wage, stock, and cancer data examples; supervised vs unsupervised; regression vs classification.",
    2: "What is statistical learning, estimating f, accuracy, bias-variance, classification metrics; Python lab.",
    3: "Simple and multiple linear regression, assumptions, diagnostics, labs on real data.",
    4: "Logistic regression, LDA/QDA, naive Bayes, GLMs, classification lab.",
    5: "Validation set, CV, bootstrap; bias-variance for k-fold; resampling lab.",
    6: "Subset selection, ridge, lasso, elastic net, PCR, PLS; regularization lab.",
    7: "Polynomial, step functions, splines, GAMs, local regression.",
    8: "Trees, bagging, random forests, boosting, BART.",
    9: "Maximal margin, SVM, kernels, multiclass, ROC; SVM lab.",
    10: "MLPs, CNNs, RNNs, when to use DL, backprop, tuning, DL lab.",
    11: "Kaplan-Meier, log-rank, Cox models, censoring, survival lab.",
    12: "PCA, matrix completion, k-means, hierarchical clustering, unsupervised lab.",
    13: "FWER, FDR, Benjamini-Hochberg, resampling for multiple testing lab.",
}

ISLP_CHAPTERS: list[dict] = [
    {"num": 1, "title": "Introduction", "slug": "islp-ch01-introduction", "domain": "stats", "see_also": []},
    {
        "num": 2,
        "title": "Statistical Learning",
        "slug": "islp-ch02-statistical-learning",
        "domain": "stats",
        "see_also": ["bias-variance", "train-val-test"],
        "prerequisites": ["islp-ch01-introduction"],
    },
    {
        "num": 3,
        "title": "Linear Regression",
        "slug": "islp-ch03-linear-regression",
        "domain": "stats",
        "see_also": ["bias-variance"],
        "prerequisites": ["islp-ch02-statistical-learning"],
    },
    {
        "num": 4,
        "title": "Classification",
        "slug": "islp-ch04-classification",
        "domain": "ml",
        "prerequisites": ["islp-ch03-linear-regression"],
        "see_also": [],
    },
    {
        "num": 5,
        "title": "Resampling Methods",
        "slug": "islp-ch05-resampling",
        "domain": "eval",
        "prerequisites": ["islp-ch04-classification"],
        "see_also": ["train-val-test"],
    },
    {
        "num": 6,
        "title": "Linear Model Selection and Regularization",
        "slug": "islp-ch06-regularization",
        "domain": "ml",
        "prerequisites": ["islp-ch03-linear-regression"],
        "see_also": ["bias-variance"],
    },
    {
        "num": 7,
        "title": "Moving Beyond Linearity",
        "slug": "islp-ch07-beyond-linearity",
        "domain": "ml",
        "prerequisites": ["islp-ch03-linear-regression"],
        "see_also": [],
    },
    {
        "num": 8,
        "title": "Tree-Based Methods",
        "slug": "islp-ch08-tree-methods",
        "domain": "ml",
        "prerequisites": ["islp-ch04-classification"],
        "see_also": [],
    },
    {
        "num": 9,
        "title": "Support Vector Machines",
        "slug": "islp-ch09-svm",
        "domain": "ml",
        "prerequisites": ["islp-ch04-classification"],
        "see_also": [],
    },
    {
        "num": 10,
        "title": "Deep Learning",
        "slug": "islp-ch10-deep-learning",
        "domain": "dl",
        "prerequisites": ["islp-ch04-classification", "gradient-descent"],
        "see_also": ["gradient-descent"],
    },
    {
        "num": 11,
        "title": "Survival Analysis and Censored Data",
        "slug": "islp-ch11-survival",
        "domain": "stats",
        "prerequisites": ["islp-ch03-linear-regression"],
        "see_also": [],
    },
    {
        "num": 12,
        "title": "Unsupervised Learning",
        "slug": "islp-ch12-unsupervised",
        "domain": "ml",
        "prerequisites": ["islp-ch02-statistical-learning"],
        "see_also": ["clustering-overview", "k-means", "hierarchical-clustering"],
    },
    {
        "num": 13,
        "title": "Multiple Testing",
        "slug": "islp-ch13-multiple-testing",
        "domain": "stats",
        "prerequisites": ["islp-ch05-resampling"],
        "see_also": [],
    },
]


@dataclass
class PageText:
    page_index: int  # 0-based in PDF
    text: str


def _require_pypdf():
    try:
        from pypdf import PdfReader
    except ImportError as e:
        raise RuntimeError("Install RAG extra: pip install -e '.[rag]'") from e
    return PdfReader


def extract_pages(pdf_path: Path) -> list[PageText]:
    PdfReader = _require_pypdf()
    reader = PdfReader(str(pdf_path))
    pages: list[PageText] = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        text = re.sub(r"\s+", " ", text).strip()
        pages.append(PageText(page_index=i, text=text))
    return pages


def _chapter_start_patterns() -> dict[int, re.Pattern[str]]:
    raw = {
        1: r"1\s+Introduction",
        2: r"2\s+Statistical Learning",
        3: r"3\s+Linear Regression",
        4: r"4\s+Classification",
        5: r"5\s+Resampling Methods",
        6: r"6\s+Linear Model Selection",
        7: r"7\s+Moving Beyond Linearity",
        8: r"8\s+Tree-Based Methods",
        9: r"9\s+Support V?\s*ector Machines",
        10: r"10\s+Deep Learning",
        11: r"11\s+Survival Analysis",
        12: r"12\s+Unsupervised Learning",
        13: r"13\s+Multiple T?\s*esting",
    }
    return {n: re.compile(pat, re.I) for n, pat in raw.items()}


def _is_contents_page(text: str) -> bool:
    head = text[:80]
    if head.startswith("Contents"):
        return True
    # TOC lines are full of dot leaders
    return text.count(". . .") > 8 or text.count(" . . ") > 12


def _find_chapter_starts(pages: list[PageText]) -> dict[int, int]:
    """Map chapter number -> PDF page index (0-based), skipping TOC hits."""
    patterns = _chapter_start_patterns()
    starts: dict[int, int] = {}
    min_page = 0
    for num in sorted(patterns.keys()):
        pat = patterns[num]
        for p in pages:
            if p.page_index < min_page:
                continue
            if _is_contents_page(p.text):
                continue
            head = p.text[:200]
            if not pat.search(head):
                continue
            # Body chapters are substantial; skip spurious matches
            if len(p.text) < 400 and num not in (1,):
                continue
            starts[num] = p.page_index
            min_page = p.page_index + 1
            break
    return starts


def _chunk_text(text: str, chapter: int, slug: str, page_start: int, page_end: int) -> list[dict]:
    chunks: list[dict] = []
    if not text.strip():
        return chunks
    start = 0
    idx = 0
    while start < len(text):
        end = min(len(text), start + CHUNK_SIZE)
        piece = text[start:end].strip()
        if piece:
            chunks.append(
                {
                    "id": f"islp-{chapter:02d}-{idx:04d}",
                    "source_id": SOURCE_ID,
                    "chapter": chapter,
                    "chapter_slug": slug,
                    "page_start": page_start + 1,
                    "page_end": page_end + 1,
                    "text": piece,
                }
            )
            idx += 1
        if end >= len(text):
            break
        start = end - CHUNK_OVERLAP
    return chunks


def build_corpus(pdf_path: Path | None = None, write_concepts: bool = True) -> dict:
    pdf_path = pdf_path or PDF_PATH
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"ISLP PDF not found at {pdf_path}. Download from "
            "https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html"
        )

    pages = extract_pages(pdf_path)
    starts = _find_chapter_starts(pages)
    ordered_nums = sorted(ISLP_CHAPTERS, key=lambda c: c["num"])
    chapter_ranges: dict[int, tuple[int, int]] = {}
    nums = [c["num"] for c in ordered_nums]
    for i, ch in enumerate(ordered_nums):
        n = ch["num"]
        start_pi = starts.get(n, pages[0].page_index if n == 1 else 0)
        if i + 1 < len(nums):
            next_n = nums[i + 1]
            end_pi = starts.get(next_n, len(pages) - 1) - 1
        else:
            end_pi = len(pages) - 1
        end_pi = max(start_pi, end_pi)
        chapter_ranges[n] = (start_pi, end_pi)

    all_chunks: list[dict] = []
    chapter_texts: dict[int, str] = {}
    for ch in ordered_nums:
        n = ch["num"]
        s, e = chapter_ranges[n]
        combined = "\n\n".join(pages[i].text for i in range(s, e + 1) if pages[i].text)
        chapter_texts[n] = combined
        all_chunks.extend(_chunk_text(combined, n, ch["slug"], s, e))

    RAG_DIR.mkdir(parents=True, exist_ok=True)
    with CHUNKS_PATH.open("w", encoding="utf-8") as f:
        for row in all_chunks:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    manifest = {
        "source_id": SOURCE_ID,
        "title": "An Introduction to Statistical Learning with Applications in Python (ISLP)",
        "uri": "https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html",
        "pdf_path": str(pdf_path.resolve()),
        "built": date.today().isoformat(),
        "pages": len(pages),
        "chunks": len(all_chunks),
        "chapters": [
            {
                "num": c["num"],
                "title": c["title"],
                "slug": c["slug"],
                "page_range_pdf": [
                    chapter_ranges[c["num"]][0] + 1,
                    chapter_ranges[c["num"]][1] + 1,
                ],
                "chars": len(chapter_texts.get(c["num"], "")),
            }
            for c in ordered_nums
        ],
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    _write_book_source()
    if write_concepts:
        _write_chapter_concepts(chapter_texts, manifest)

    return manifest


def _write_book_source() -> None:
    # Keep an existing citation card. A rebuild must not replace it with a
    # claim that the book text is part of the published repository.
    path = SOURCES / f"{SOURCE_ID}.md"
    if path.exists():
        return
    body = """# ISLP (Python edition)

## Summary

Primary textbook corpus for this vault. Full text chunked in `vault/rag/islp/chunks.jsonl`.

## Citation

James, Witten, Hastie, Tibshirani, Taylor — *An Introduction to Statistical Learning with Applications in Python* (Springer, 2023).

## Download

https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html

Also listed at https://www.statlearning.com/
"""
    save_source(
        SOURCES / f"{SOURCE_ID}.md",
        {
            "id": SOURCE_ID,
            "title": "ISLP — Statistical Learning (Python)",
            "kind": "book",
            "uri": "https://hastie.su.domains/ISLP/ISLP_website.pdf.download.html",
            "accessed": date.today().isoformat(),
            "authors": ["James", "Witten", "Hastie", "Tibshirani", "Taylor"],
            "notes": "Local PDF + RAG chunks in vault/rag/islp/",
        },
        body,
    )


def _summarize_for_glean(text: str, max_len: int = 6000) -> str:
    """First substantive slice for L0 (human distillation still required for L1+)."""
    if len(text) <= max_len:
        return text
    return text[:max_len] + "\n\n… [truncated — full text in vault/rag/islp/chunks.jsonl]"


def _write_chapter_concepts(chapter_texts: dict[int, str], manifest: dict) -> None:
    meta_by_num = {c["num"]: c for c in ISLP_CHAPTERS}
    for ch in manifest["chapters"]:
        n = ch["num"]
        cfg = meta_by_num[n]
        slug = cfg["slug"]
        concept_id = slug
        glean = _summarize_for_glean(chapter_texts.get(n, ""))
        pr = cfg.get("prerequisites", [])
        see = cfg.get("see_also", [])
        sections = {
            "L0 Glean": (
                f"**ISLP Chapter {n}: {cfg['title']}**\n\n"
                f"Source: {SOURCE_ID} · PDF pages {ch['page_range_pdf'][0]}–{ch['page_range_pdf'][1]}\n\n"
                f"RAG chunks: `vault/rag/islp/chunks.jsonl` (filter `chapter: {n}`)\n\n"
                f"{glean}\n"
            ),
            "L1 Intuition": "<!-- Distill: plain language summary of this chapter. -->",
            "L1 Formal": "<!-- Key notation, objectives, and conditions from ISLP. -->",
            "L2 Compress": "<!-- Half-page: methods, when to use, failure modes. -->",
            "L3 Essence": "<!-- One sentence, formula cue, trap, explain-to-a-friend. -->",
            "Traps": "<!-- Common mistakes from exercises/lab. -->",
            "Sources": f"- {SOURCE_ID}: ISLP Ch. {n} {cfg['title']}",
        }
        scope = CHAPTER_SCOPE.get(n, cfg["title"])
        c_meta = {
            "id": concept_id,
            "title": f"ISLP Ch.{n} — {cfg['title']}",
            "slug": slug,
            "domain": cfg["domain"],
            "status": "gleaned",
            "prerequisites": pr,
            "see_also": see,
            "source_ids": [SOURCE_ID],
            "claim_tags": ["DEFINITION"],
            "confidence": "medium",
            "recall": [
                {
                    "id": f"{slug}-scope",
                    "prompt": f"What does ISLP Chapter {n} ({cfg['title']}) cover?",
                    "answer": scope,
                    "kind": "check",
                }
            ],
            "lab_ids": [],
        }
        out = CONCEPTS / cfg["domain"] / f"{slug}.md"
        # L0 is a local book extract. A later rebuild may refresh that extract.
        # Layers the reader has already written stay, including status and recall.
        if out.exists():
            old_meta, old_body = load_concept(out)
            old_sections = parse_sections(old_body)
            for key, value in old_sections.items():
                if key == "L0 Glean":
                    continue
                if section_nonempty(value):
                    sections[key] = value
            if old_meta.get("status") in {"understood", "distilled", "reviewing"}:
                c_meta["status"] = old_meta["status"]
            if old_meta.get("recall"):
                c_meta["recall"] = old_meta["recall"]
            if old_meta.get("claim_tags"):
                c_meta["claim_tags"] = old_meta["claim_tags"]
            if old_meta.get("confidence"):
                c_meta["confidence"] = old_meta["confidence"]
        save_concept(out, c_meta, sections)


def _tokenize(q: str) -> set[str]:
    return {w.lower() for w in re.findall(r"[a-zA-Z0-9_]+", q) if len(w) > 2}


def search(query: str, limit: int = 8) -> list[dict]:
    if not CHUNKS_PATH.exists():
        raise FileNotFoundError("RAG corpus missing. Run: python -m learn rag build islp")
    qtok = _tokenize(query)
    if not qtok:
        return []
    scored: list[tuple[float, dict]] = []
    with CHUNKS_PATH.open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            ttok = _tokenize(row.get("text", ""))
            if not ttok:
                continue
            overlap = len(qtok & ttok)
            if overlap == 0:
                continue
            score = overlap / (len(qtok) ** 0.5)
            scored.append((score, row))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    return [r for _, r in scored[:limit]]
