"""Export essence cards and read-order paths."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from learn.gates import export_ready
from learn.paths import EXPORTS, iter_concepts
from learn.vault import load_concept_obj, section_nonempty


def _clean_field(value: str) -> str:
    v = value.strip().lstrip("- ").strip()
    for prefix in ("**One sentence:**", "**Formula cue:**", "**Trap:**", "**Explain to a friend:**"):
        if v.lower().startswith(prefix.lower()):
            v = v[len(prefix) :].strip()
    return v.strip("* ").strip()


def _parse_essence_lines(text: str) -> dict[str, str]:
    """Best-effort parse of L3 Essence bullet structure."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    result = {
        "one_sentence": "",
        "formula_cue": "",
        "trap": "",
        "feynman": "",
    }
    for line in lines:
        lower = line.lower()
        if "one sentence" in lower:
            result["one_sentence"] = _clean_field(line.split(":", 1)[-1])
        elif "formula" in lower and ":" in line:
            result["formula_cue"] = _clean_field(line.split(":", 1)[-1])
        elif lower.startswith("- **trap**") or lower.startswith("**trap**") or (
            "trap" in lower and ":" in line and not result["trap"]
        ):
            result["trap"] = _clean_field(line.split(":", 1)[-1])
        elif "explain to a friend" in lower:
            result["feynman"] = _clean_field(line.split(":", 1)[-1])
    if not result["one_sentence"] and lines:
        result["one_sentence"] = _clean_field(lines[0])
    return result


def render_essence(concept) -> str:
    title = concept.meta.get("title", concept.meta.get("id", "Untitled"))
    parsed = _parse_essence_lines(concept.sections.get("L3 Essence", ""))
    tags = ", ".join(concept.meta.get("claim_tags", []))
    lines = [
        f"# {title}",
        "",
        f"**Domain:** {concept.meta.get('domain', '?')} · **Confidence:** {concept.meta.get('confidence', '?')} · **Tags:** {tags}",
        "",
        f"One sentence. {parsed['one_sentence']}",
        "",
    ]
    if parsed["formula_cue"]:
        lines.append(f"Formula cue: {parsed['formula_cue']}")
        lines.append("")
    if parsed["trap"]:
        lines.append(f"Trap: {parsed['trap']}")
        lines.append("")
    elif section_nonempty(concept.sections.get("Traps")):
        trap_lines = concept.sections["Traps"].splitlines()
        first_trap = next((l.strip().lstrip("- ") for l in trap_lines if l.strip()), "")
        if first_trap:
            lines.append(f"Trap: {first_trap}")
            lines.append("")
    if parsed["feynman"]:
        lines.append(f"Explain to a friend: {parsed['feynman']}")
    else:
        for item in concept.meta.get("recall", []):
            if item.get("kind") == "feynman":
                lines.append(f"Explain to a friend: {item.get('answer', '')}")
                break
    lines.append("")
    prereqs = concept.meta.get("prerequisites", [])
    if prereqs:
        lines.append(f"Prerequisites: {', '.join(prereqs)}")
    return "\n".join(lines)


def export_essence(concept_id: str | None = None, export_all: bool = False) -> list[Path]:
    EXPORTS.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    skipped: list[str] = []

    for path in iter_concepts():
        concept = load_concept_obj(path)
        cid = concept.meta.get("id", path.stem)
        if concept_id and cid != concept_id:
            continue
        if not export_all and concept_id is None:
            continue
        if not export_ready(concept):
            skipped.append(cid)
            continue
        out = EXPORTS / f"{cid}-essence.md"
        out.write_text(render_essence(concept), encoding="utf-8")
        written.append(out)

    if skipped and (export_all or concept_id):
        for cid in skipped:
            print(f"  skipped (not export-ready): {cid}")

    return written


def export_read_order() -> str:
    by_status: dict[str, list] = {
        "stub": [],
        "gleaned": [],
        "understood": [],
        "distilled": [],
        "reviewing": [],
    }
    exportable = []
    for path in iter_concepts():
        concept = load_concept_obj(path)
        status = concept.meta.get("status", "stub")
        entry = (concept.meta.get("title"), concept.meta.get("id"), concept.meta.get("domain"))
        by_status.setdefault(status, []).append(entry)
        if export_ready(concept):
            exportable.append(entry)

    lines = [
        f"# Read order — generated {date.today().isoformat()}",
        "",
        "## I have 5 minutes",
        "",
    ]
    if exportable:
        for title, cid, domain in exportable[:3]:
            lines.append(f"- [{title}](vault/exports/{cid}-essence.md) — essence card (`{domain}`)")
    else:
        lines.append("- Run `learn export essence --all` after concepts pass gates.")
    lines.extend(["", "## I have 30 minutes", ""])
    for status in ("gleaned", "understood"):
        for title, cid, domain in by_status.get(status, []):
            lines.append(f"- [{title}](vault/concepts/{domain}/{cid}.md) — finish layers (`{status}`)")
    if not any(by_status.get(s) for s in ("gleaned", "understood")):
        lines.append("- All seed concepts are distilled — review or add new concepts.")
    lines.extend(["", "## Deep dive", ""])
    for title, cid, domain in by_status.get("distilled", []) + by_status.get("reviewing", []):
        lines.append(f"- [{title}](vault/concepts/{domain}/{cid}.md) — full note + labs")
    lines.extend([
        "",
        "## Review (spaced repetition)",
        "",
        "- Run `learn review` for due recall items",
        "- Check `vault/reviews/state.json` mistakes",
        "",
        "## Do NOT read first",
        "",
        "- Empty stub concepts",
        "- Raw lab JSON without reading the linked concept",
    ])
    return "\n".join(lines) + "\n"
