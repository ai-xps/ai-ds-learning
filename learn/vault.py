"""Load and save vault markdown files."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

SECTION_HEADINGS = [
    "L0 Glean",
    "L1 Intuition",
    "L1 Formal",
    "L2 Compress",
    "L3 Essence",
    "Traps",
    "Sources",
]

SECTION_PATTERN = re.compile(r"^## (.+)$", re.MULTILINE)


@dataclass
class Concept:
    meta: dict[str, Any]
    sections: dict[str, str]
    path: Path
    body_raw: str


def _split_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta = yaml.safe_load(parts[1]) or {}
    body = parts[2].lstrip("\n")
    return meta, body


def _join_frontmatter(meta: dict[str, Any], body: str) -> str:
    dumped = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True).strip()
    return f"---\n{dumped}\n---\n\n{body}"


def parse_sections(body: str) -> dict[str, str]:
    sections: dict[str, str] = {h: "" for h in SECTION_HEADINGS}
    matches = list(SECTION_PATTERN.finditer(body))
    for i, match in enumerate(matches):
        heading = match.group(1).strip()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        content = body[start:end].strip()
        if heading in sections:
            sections[heading] = content
    return sections


def load_concept(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    meta, body = _split_frontmatter(text)
    return meta, body


def load_concept_obj(path: Path) -> Concept:
    meta, body = load_concept(path)
    return Concept(meta=meta, sections=parse_sections(body), path=path, body_raw=body)


def save_concept(path: Path, meta: dict[str, Any], sections: dict[str, str]) -> None:
    parts = []
    for heading in SECTION_HEADINGS:
        content = sections.get(heading, "")
        parts.append(f"## {heading}\n\n{content}\n")
    body = "\n".join(parts).rstrip() + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_join_frontmatter(meta, body), encoding="utf-8")


def load_source(path: Path) -> tuple[dict[str, Any], str]:
    return load_concept(path)  # same frontmatter format


def save_source(path: Path, meta: dict[str, Any], body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_join_frontmatter(meta, body), encoding="utf-8")


def slugify(title: str) -> str:
    s = title.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")


def section_nonempty(section: str | None) -> bool:
    if not section:
        return False
    stripped = re.sub(r"<!--.*?-->", "", section, flags=re.DOTALL).strip()
    return len(stripped) > 0
