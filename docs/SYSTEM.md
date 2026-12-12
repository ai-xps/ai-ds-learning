# System design

This document describes the architecture of the AI/DS learning system. It is the contract for humans, agents, and a future app.

## Core idea

The system is a **distillation pipeline**, not a note dump. Every concept moves through layers:

| Layer | Name | Purpose |
|-------|------|---------|
| L0 | Glean | Raw capture with provenance |
| L1 | Understand | Intuition + Formal (dual track) |
| L2 | Compress | Half-page mechanism + failure modes |
| L3 | Essence | Exportable card (one sentence, formula cue, trap, Feynman line) |

Recall items and spaced review sit on top. Optional labs attach measured results.

## Data model

### Concept (`vault/concepts/{domain}/{slug}.md`)

YAML frontmatter validated against [`schema/concept.schema.json`](../schema/concept.schema.json).

Required frontmatter: `id`, `title`, `slug`, `domain`, `status`, `prerequisites`, `see_also`, `source_ids`, `claim_tags`, `confidence`, `recall`.

Body sections (fixed headings):

```
## L0 Glean
## L1 Intuition
## L1 Formal
## L2 Compress
## L3 Essence
## Traps
## Sources
```

### Source (`vault/sources/{id}.md`)

Provenance for where an idea came from. Validated against [`schema/source.schema.json`](../schema/source.schema.json).

### Review state (`vault/reviews/state.json`)

Separate from notes so git diffs on learning content stay clean. Holds SM-2 lite card state and mistake log.

### Lab results (`vault/labs/results/*.json`)

Local compute artefacts: device, memory budget, numbers, fallbacks. Linked from concepts via `lab_ids`.

## Export gates

`learn export essence` refuses a concept unless:

1. L1 Intuition and L1 Formal sections are non-empty
2. L3 Essence section is non-empty
3. At least one `recall[]` item exists
4. At least one `claim_tags` entry exists

Incomplete notes stay in the vault; they do not become condensed exports.

## CLI architecture

```
learn/
  __main__.py      # Entry point
  cli.py           # Argument parsing
  vault.py         # Load/save concepts and sources
  schema.py        # JSON Schema validation
  gates.py         # Layer and export gates
  export.py        # Essence and read-order export
  review.py        # SM-2 lite spaced repetition
  graph.py         # Prerequisite mermaid
  ingest.py        # Source ingestion stub
  device.py        # Unified-memory probe (no torch in __init__)
  labs/            # Optional compute labs
```

Core commands never import `torch`. Compute is opt-in via `pip install -e ".[compute]"`.

## App path (later)

A future app should:

1. Read `schema/*.json` for validation
2. Parse vault markdown the same way the CLI does
3. Call the same device probe for on-device labs
4. Never invent a second data store

## Related docs

- [PEDAGOGY.md](PEDAGOGY.md) — learning science encoded in fields
- [COMPUTE.md](COMPUTE.md) — local unified-memory policy
