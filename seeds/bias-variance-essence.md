# Bias–variance tradeoff

**Domain:** ml · **Confidence:** high · **Tags:** DEFINITION, RESULT, HEURISTIC

One sentence. Prediction error splits into how wrong you are on average (bias²), how much your model jumps when data changes (variance), and noise you cannot remove.

Formula cue: \(\text{Error} = \text{Bias}^2 + \text{Variance} + \sigma^2\)

Trap: Chasing zero training error — you are fitting noise, not signal (variance explosion).

Explain to a friend: Bias is being consistently wrong; variance is being wildly inconsistent; good models sit in the middle.

Prerequisites: train-val-test