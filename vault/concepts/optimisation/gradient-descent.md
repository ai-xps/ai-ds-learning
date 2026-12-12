---
id: gradient-descent
title: Gradient descent
slug: gradient-descent
domain: optimisation
status: distilled
prerequisites:
  - bias-variance
see_also: []
source_ids:
  - src-gradient-descent
claim_tags:
  - DEFINITION
  - RESULT
  - HEURISTIC
confidence: high
recall:
  - id: gd-update
    prompt: Write the gradient descent update rule.
    answer: "x_{k+1} = x_k - α ∇f(x_k) where α is the learning rate (step size)."
    kind: check
  - id: gd-direction
    prompt: Why step opposite the gradient?
    answer: >-
      The gradient points steepest uphill. Negative gradient is steepest downhill
      (for minimization), giving local decrease when α is small enough.
    kind: check
  - id: gd-feynman
    prompt: Explain gradient descent on a hiking metaphor.
    answer: >-
      Stand on a hillside, look around for the steepest downhill direction, take
      a small step that way, repeat until the valley floor.
    kind: feynman
  - id: gd-trap
    prompt: Does gradient descent always find the global minimum?
    answer: >-
      No. Non-convex losses have local minima and saddle points. GD finds a
      stationary point depending on initialization and learning rate.
    kind: trap
lab_ids:
  - gd_seed
---

## L0 Glean

**Source:** Boyd & Vandenberghe; standard ML optimisation lectures.

Almost every neural network is trained by variants of gradient descent. Understanding the basic update is prerequisite for SGD, Adam, and learning-rate schedules.

## L1 Intuition

You are on a hilly landscape (the loss). You feel the slope under your feet (the gradient). You take a small step downhill (negative gradient direction). Repeat.

If your steps are too big, you overshoot the valley and bounce. Too small, you take forever. The landscape may have multiple valleys (local minima) — you find the one your starting point flows into.

## L1 Formal

Minimize \(f: \mathbb{R}^n \to \mathbb{R}\) differentiable.

**Update:** \(x_{k+1} = x_k - \alpha_k \nabla f(x_k)\)

**Conditions for decrease (smooth \(f\)):** if \(\alpha_k\) satisfies Armijo or is small enough, \(f(x_{k+1}) < f(x_k)\) locally.

**Convex \(f\):** GD with appropriate step size converges to global minimum (`RESULT`).

**Non-convex:** converges to stationary point where \(\nabla f \approx 0\) (`HEURISTIC` for deep learning practice).

**Lab:** Run `learn lab run gradient-descent` — 2-D bowl \(f(x,y)=x^2+4y^2\) on MPS when available. See `vault/labs/results/gd_seed.json`.

## L2 Compress

**Mechanism:** First-order method — uses gradient only (not curvature matrix like Newton). Cheap per step, scales to millions of parameters.

**When it fails:**
- Ill-conditioned valleys (oscillates across narrow canyons — need momentum or Adam).
- Vanishing gradients in deep nets (solved partly by ReLU, skip connections, better init).
- Saddle points in high dimensions (plateaus look like convergence).

**Sketch:** \(f(x,y)=x^2+4y^2\), start (3,2), \(\alpha=0.1\), 50 steps → approaches (0,0). Loss drops from 25 to ~0.

## L3 Essence

- **One sentence:** Gradient descent repeatedly steps opposite the gradient to reduce loss, with step size controlling stability vs speed.
- **Formula cue:** \(x_{k+1} = x_k - \alpha \nabla f(x_k)\)
- **Trap:** Assuming GD always reaches the global minimum — non-convex losses have local minima and saddles.
- **Explain to a friend:** Feel the steepest downhill slope, take a small step, repeat until you're in a valley.

## Traps

- Learning rate too large → divergence or oscillation.
- Learning rate too small → impractically slow training.
- Confusing zero gradient with global optimum (could be saddle or local max in non-convex case).
- Forgetting that mini-batch SGD adds noise — not identical to full-batch GD.

## Sources

- src-gradient-descent: Boyd & Vandenberghe optimisation notes
- Lab result: vault/labs/results/gd_seed.json (local MPS/CPU run)
