---
id: train-val-test
title: Train / validation / test split
slug: train-val-test
domain: eval
status: distilled
prerequisites: []
see_also:
  - bias-variance
source_ids:
  - src-train-val-test
claim_tags:
  - DEFINITION
  - HEURISTIC
confidence: high
recall:
  - id: tvt-roles
    prompt: What is each split for — train, validation, and test?
    answer: >-
      Train fits parameters. Validation chooses among models/hyperparameters.
      Test estimates generalization once, at the end, on data never used for any decision.
    kind: check
  - id: tvt-leak
    prompt: What goes wrong if you tune on the test set?
    answer: >-
      You overfit the test set indirectly. Reported test performance is optimistically
      biased and no longer estimates true generalization.
    kind: trap
  - id: tvt-feynman
    prompt: Explain train/val/test to a friend in one sentence.
    answer: >-
      Learn on train, pick your recipe on validation, and only then bake the final
      cake for the test audience you never peeked at.
    kind: feynman
lab_ids: []
---

## L0 Glean

**Source:** ESL Ch. 7 — model assessment and selection.

We need three disjoint sets because every decision we make on data consumes information about that data. If we pick hyperparameters using the same data we report as "final performance," the report is cheating.

**Why it matters:** Nearly every ML pipeline claim of "95% accuracy" is meaningless without knowing which split was used for what.

## L1 Intuition

Imagine studying for an exam:

- **Train** — the textbook you learn from (fit the model).
- **Validation** — practice exams you use to adjust your study strategy (pick hyperparameters, architecture, features).
- **Test** — the real exam, taken once, with no prior peeking (final unbiased estimate).

If you keep retaking the "real exam" until you score well, your score no longer tells you how you'd do on a genuinely new exam. That is **leakage**.

## L1 Formal

Given dataset \(D\), partition into disjoint \(D_{\text{train}}\), \(D_{\text{val}}\), \(D_{\text{test}}\).

- **Training:** \(\hat{\theta} = \arg\min_\theta \mathcal{L}(D_{\text{train}}; \theta)\)
- **Validation:** \(\hat{\lambda} = \arg\min_\lambda \mathcal{R}(D_{\text{val}}; \hat{\theta}(\lambda))\) where \(\lambda\) are hyperparameters.
- **Test:** report \(\mathcal{R}(D_{\text{test}}; \hat{\theta}(\hat{\lambda}))\) once.

**Assumption:** splits are i.i.d. samples from the same distribution as future deployment data.

## L2 Compress

**Mechanism:** Each split answers a different question. Train asks "what fits?" Validation asks "what generalizes among choices?" Test asks "how good is the final choice really?"

**When it fails:**
- Temporal data (train on past, test on future — random split leaks future into past).
- Grouped data (multiple rows per patient — split by patient, not row).
- Small data (hold-out too noisy — use cross-validation on train+val, keep test sacred).

**Sketch:** 80/10/10 split, tune learning rate on val, report accuracy on test once → 0.87. Re-tune on test until 0.92 → reported 0.92 is biased.

## L3 Essence

- **One sentence:** Train fits, validation chooses, test reports — and the test set must never influence any modeling decision.
- **Formula cue:** Report \(\mathcal{R}(D_{\text{test}}; \hat{\theta}(\hat{\lambda}))\) once, after all choices are frozen.
- **Trap:** Tuning on the test set (or repeatedly peeking at test metrics) leaks information and inflates scores.
- **Explain to a friend:** Learn on train, pick your recipe on validation, bake the final cake for the test audience you never peeked at.

## Traps

- Using test set for feature selection or early stopping without a separate val set.
- Random split on time-series or grouped clinical data.
- Reporting "cross-validation score" as final performance when a held-out test set exists.
- Repeatedly re-running experiments until test looks good (implicit test tuning).

## Sources

- src-train-val-test: ESL model assessment (Hastie, Tibshirani, Friedman)
