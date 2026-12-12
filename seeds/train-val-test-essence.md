# Train / validation / test split

**Domain:** eval · **Confidence:** high · **Tags:** DEFINITION, HEURISTIC

One sentence. Train fits, validation chooses, test reports — and the test set must never influence any modeling decision.

Formula cue: Report \(\mathcal{R}(D_{\text{test}}; \hat{\theta}(\hat{\lambda}))\) once, after all choices are frozen.

Trap: Tuning on the test set (or repeatedly peeking at test metrics) leaks information and inflates scores.

Explain to a friend: Learn on train, pick your recipe on validation, bake the final cake for the test audience you never peeked at.
