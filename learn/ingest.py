"""Ingest a source file and create stub concept."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from learn.paths import SOURCES, concept_path
from learn.vault import save_concept, save_source, slugify


def ingest_source(
    source_path: Path,
    title: str | None = None,
    domain: str = "data",
    concept_title: str | None = None,
) -> tuple[Path, Path]:
    """Create source note + stub concept from a local file."""
    if not source_path.exists():
        raise FileNotFoundError(f"Source not found: {source_path}")

    src_title = title or source_path.stem.replace("-", " ").replace("_", " ").title()
    slug = slugify(concept_title or src_title)
    src_id = f"src-{slug}"
    concept_id = slug

    accessed = date.today().isoformat()
    uri = str(source_path.resolve())

    # Read excerpt for L0
    try:
        excerpt = source_path.read_text(encoding="utf-8")[:2000]
    except UnicodeDecodeError:
        excerpt = "(binary file — add manual glean notes)"

    src_meta = {
        "id": src_id,
        "title": src_title,
        "kind": "other",
        "uri": uri,
        "accessed": accessed,
        "authors": [],
        "notes": f"Ingested from {source_path.name}",
    }
    src_out = SOURCES / f"{src_id}.md"
    save_source(src_out, src_meta, f"# {src_title}\n\n## Summary\n\nIngested source.\n\n## Key excerpts\n\n```\n{excerpt}\n```\n")

    sections = {
        "L0 Glean": f"Source: [{src_title}]({uri})\n\n```\n{excerpt[:800]}\n```\n",
        "L1 Intuition": "<!-- Plain language. -->",
        "L1 Formal": "<!-- Notation, conditions. -->",
        "L2 Compress": "<!-- Half-page summary. -->",
        "L3 Essence": "<!-- One sentence, formula cue, trap, explain-to-a-friend. -->",
        "Traps": "",
        "Sources": f"- {src_id}: {src_title}",
    }
    c_meta = {
        "id": concept_id,
        "title": concept_title or src_title,
        "slug": slug,
        "domain": domain,
        "status": "gleaned",
        "prerequisites": [],
        "see_also": [],
        "source_ids": [src_id],
        "claim_tags": [],
        "confidence": "low",
        "recall": [],
        "lab_ids": [],
    }
    c_out = concept_path(domain, slug)
    save_concept(c_out, c_meta, sections)
    return src_out, c_out
