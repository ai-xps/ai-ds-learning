# Explainer Q&A — AI / DS Learning System

**One line:** A markdown vault plus CLI for learning AI/DS: glean → understand → Feynman-stress → distill → review → export.

**How to read this:** Start at Q1. Later answers build on earlier ones. No prior knowledge of this repo is assumed. When an answer claims something exists, it names a file or folder you can open.

**Audience:** Peers and interviewers curious how you learn deeply without drowning in unfinished notes.

**Related repositories:**

- [healthcare-intel-platform](https://github.com/ai-xps/healthcare-intel-platform) — applies evaluation floors in a retrieval service
- [clinical-term-kg](https://github.com/ai-xps/clinical-term-kg) — freezes a projection, then scores held-out
- [finetune-model-lab](https://github.com/ai-xps/finetune-model-lab) — behaviour training with the same split discipline
- [ai-engineering-bridge](https://github.com/ai-xps/ai-engineering-bridge) — map of Segment 1; this vault is method, not runtime

---

## Foundations (start here)

### Q1. What is this?

A learning system: vault of markdown concepts plus a Python CLI (`python -m learn`).

### Q2. What is the loop?

glean → understand → Feynman-stress → distill → review → export.

### Q3. Is the vault a database?

Yes in spirit: markdown files are the source of truth; CLI validates and exports.

### Q4. Quick start?

venv, `pip install -e .`, then `python -m learn check --all`.

### Q5. Optional compute extras?

`pip install -e ".[compute]"` for local MPS labs.

### Q6. Device command?

`python -m learn device` inspects device / unified memory.

### Q7. Export example?

`python -m learn export essence --all` for condensed cards.

### Q8. Who is it for?

You — and anyone reviewing how you structure learning.

### Q9. Is it a deployed product?

No. An app may later read the same files.

### Q10. Where are seeds?

`seeds/` holds seed concepts the checker validates.

---

## What this project does

### Q1. What problem does it solve?

Learning complex topics with a repeatable, auditable method instead of scattered notes.

### Q2. What is Feynman-stress?

Explain the idea simply; if you cannot, you do not understand it yet.

### Q3. What is distill?

Compress understanding into essence cards you can review.

### Q4. What is review?

Spaced return to distilled cards rather than re-reading everything.

### Q5. What does check --all do?

Validates seed concepts against the system's rules.

### Q6. What does export produce?

Condensed essence cards for study or later apps.

### Q7. Does it train models?

No. It structures learning; training lives elsewhere.

### Q8. Does it serve HTTP?

Not required for the core loop.

### Q9. How does it help portfolio work?

Teaches why HIP chooses floors on dev and scores held-out.

### Q10. What should not go in the vault?

Secrets, patient data, confidential employer material.

---

## How it works

### Q1. Layout?

docs, learn package, schema, seeds, templates, vault (see repo tree).

### Q2. How do concepts enter?

Seed/template → glean notes → stress → distill into vault cards.

### Q3. How do you know a card is healthy?

CLI checks and your own Feynman pass.

### Q4. MPS labs?

Optional compute extras for local Apple Silicon experiments.

### Q5. Schema role?

Constrains what a valid concept/card looks like.

### Q6. Templates role?

Consistent structure so future-you can find things.

### Q7. Can Cursor agents use it?

Yes as durable learning context; still not runtime for HIP.

### Q8. How to start a new topic?

Add a seed, run check, then walk the loop — don't skip stress.

### Q9. How to avoid infinite reading?

Time-box glean; force distill; export only what you can teach.

### Q10. Evidence of use?

Validated seeds + exported essence cards + links from bridge/HIP docs.

---

## Quality, safety, and limits

### Q1. Is unfinished vault content failure?

No — unfinished is normal. Failure is never distilling.

### Q2. How do you avoid note hoarding?

Export essence; archive or delete stale raw glean.

### Q3. Quality bar for a card?

You can teach it; it cites sources; it states limits.

### Q4. Relation to ISLP?

ISLP index/materials stay here as learning resources (per bridge).

### Q5. Does this claim research novelty?

No. It claims a personal learning method.

### Q6. Testing?

Package tests/check commands; treat broken seeds as bugs.

### Q7. Versioning?

Git the vault; avoid binary blobs.

### Q8. Privacy?

Local-first notes; share only what you intend.

### Q9. When to stop studying and build?

When a distilled card has a next experiment in a real repo.

### Q10. Interview angle?

Show the loop + one card + how it changed a HIP eval decision.

---

## How it connects to other work

### Q1. HIP?

Evaluation discipline lands in HIP eval/.

### Q2. Bridge?

Points here for method continuity.

### Q3. Where do ports and decision records live?

In the platform, under `docs/adr/` and `src/hip/retrieve/ports.py`. This vault teaches the evaluation method, not that vocabulary.

### Q4. finetune lab?

[finetune-model-lab](https://github.com/ai-xps/finetune-model-lab) uses the same honesty about baselines and held-out evaluation.

### Q5. Does this vault mix in other research notebooks?

No. The public siblings are the platform, the terminology authority, the fine-tune lab, and the bridge.

### Q6. Where do reading notes live?

In this vault, as concept cards you write. Copyrighted textbook text stays on your machine.

### Q7. Does this vault study model internals?

No. It stores concepts, recall prompts, and the evaluation loop.

### Q8. Where is the wider plan?

In [ai-engineering-bridge](https://github.com/ai-xps/ai-engineering-bridge). Prefer the git evidence when a note and a commit disagree.

### Q9. Is this connected to any other product?

No.

### Q10. Next step for a visitor?

Run `python -m learn check --all` and open one essence card.

---

*Generated for interview and walkthrough use. Prefer repo evidence over memory. Update answers when the code changes.*
