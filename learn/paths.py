"""Repository path helpers."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
CONCEPTS = VAULT / "concepts"
SOURCES = VAULT / "sources"
REVIEWS = VAULT / "reviews"
EXPORTS = VAULT / "exports"
LABS = VAULT / "labs" / "results"
SCHEMA = ROOT / "schema"
TEMPLATES = ROOT / "templates"


def concept_path(domain: str, slug: str) -> Path:
    return CONCEPTS / domain / f"{slug}.md"


def find_concept_by_id(concept_id: str) -> Path | None:
    for path in CONCEPTS.rglob("*.md"):
        from learn.vault import load_concept

        data, _ = load_concept(path)
        if data.get("id") == concept_id:
            return path
    return None


def iter_concepts() -> list[Path]:
    if not CONCEPTS.exists():
        return []
    return sorted(CONCEPTS.rglob("*.md"))
