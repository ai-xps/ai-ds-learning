# Gradient descent

**Domain:** optimisation · **Confidence:** high · **Tags:** DEFINITION, RESULT, HEURISTIC

One sentence. Gradient descent repeatedly steps opposite the gradient to reduce loss, with step size controlling stability vs speed.

Formula cue: \(x_{k+1} = x_k - \alpha \nabla f(x_k)\)

Trap: Assuming GD always reaches the global minimum — non-convex losses have local minima and saddles.

Explain to a friend: Feel the steepest downhill slope, take a small step, repeat until you're in a valley.

Prerequisites: bias-variance