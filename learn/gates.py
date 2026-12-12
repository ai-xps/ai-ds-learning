"""Layer and export gates."""

from __future__ import annotations

from learn.vault import Concept, section_nonempty


def check_layers(concept: Concept) -> list[str]:
    """Return list of gate failures (empty = pass)."""
    failures: list[str] = []
    required = ["L1 Intuition", "L1 Formal", "L3 Essence"]
    for heading in required:
        if not section_nonempty(concept.sections.get(heading)):
            failures.append(f"Missing or empty section: {heading}")
    if not concept.meta.get("recall"):
        failures.append("No recall items in frontmatter")
    if not concept.meta.get("claim_tags"):
        failures.append("No claim_tags in frontmatter")
    return failures


def export_ready(concept: Concept) -> bool:
    return len(check_layers(concept)) == 0


def status_suggestion(concept: Concept) -> str:
    s = concept.sections
    if export_ready(concept):
        return "distilled"
    if section_nonempty(s.get("L2 Compress")):
        return "understood"
    if section_nonempty(s.get("L1 Intuition")) or section_nonempty(s.get("L1 Formal")):
        return "understood"
    if section_nonempty(s.get("L0 Glean")):
        return "gleaned"
    return "stub"
