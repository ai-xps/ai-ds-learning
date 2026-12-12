# Pedagogy

Each field in the concept schema maps to a learning method. The CLI enforces structure; you supply the thinking.

## Methods encoded

| Method | Field / section | What the CLI enforces |
|--------|-----------------|----------------------|
| Capture with provenance | `source_ids`, `## L0 Glean` | Source file exists; L0 non-empty for `gleaned+` status |
| Dual coding | `## L1 Intuition` then `## L1 Formal` | Intuition must come before formal in file order; both required for export |
| Feynman technique | `recall[].kind: feynman` | At least one feynman recall item recommended; export gate requires recall |
| Progressive summarization | L0 → L1 → L2 → L3 | Layers cannot be skipped for export; L3 is the condensed card |
| Active recall | `recall[]` | Review quizzes prompts only; answers hidden until you reveal |
| Spaced repetition | `vault/reviews/state.json` | SM-2 lite intervals; mistakes shorten interval |
| Atomic notes | One concept per file | `id` is unique; prerequisites form a DAG |
| Epistemic hygiene | `claim_tags` | Every exportable concept tags claims: DEFINITION, RESULT, HEURISTIC, ASSUMED, DISPUTED |
| Time-boxed study | `learn export read-order` | Generated paths by status, not a static reading list |
| Mistake-driven review | `mistakes[]` in review state | Failed recall writes a mistake and re-queues the card |

## Layer guide

### L0 Glean

Paste or paraphrase the source. Write *why this matters to you*. Link `source_ids`.

Do not distill yet. Honest capture beats premature summary.

### L1 Intuition

Explain as if to a curious colleague with no ML background. Define every jargon term inline.

If you cannot explain without jargon, you do not understand it yet.

### L1 Formal

Notation, conditions, assumptions. Same concept as intuition, different register.

Formula is optional. Conditions are not.

### L2 Compress

Half a page: mechanism, when it fails, one worked sketch or numeric example.

This is the "textbook margin note" layer.

### L3 Essence

The exportable card:

- **One sentence** — the core claim
- **Formula cue** — one line or "none"
- **Trap** — the most common mistake
- **Explain to a friend** — Feynman in one breath

### Traps

Bullets of misconceptions. These feed `recall[].kind: trap` items.

## Claim tags

| Tag | Use when |
|-----|----------|
| `DEFINITION` | Naming a term or partition |
| `RESULT` | Theorem, bound, or published fact |
| `HEURISTIC` | Rule of thumb; may fail |
| `ASSUMED` | Used but not proved here |
| `DISPUTED` | Active debate or context-dependent |

Tag honestly. A heuristic tagged as RESULT is a standards violation.

## Review protocol

1. Run `learn review`
2. Read the prompt only
3. Answer aloud or in writing
4. Reveal the answer
5. Rate: again / hard / good / easy
6. Failed items become mistakes and re-enter sooner

## Trade-offs

- **Slower capture** than dumping a blog post — better retention and honest condensation
- **Not a tutor** — the CLI does not grade proofs
- **Not Anki** — export targets Anki later; recall lives in the vault first
