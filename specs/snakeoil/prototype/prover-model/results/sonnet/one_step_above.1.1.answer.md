## Proof Plan

The statement is one step of the **Babylonian (Heron's) method** for square roots: starting from any positive guess `x`, the next iterate `(x + a/x)/2` is positive and its square is at least `a`.

**Key idea.** Set `y = a / x`. Then `x * y = a`, and the second claim is the AM-GM inequality:

$$\left(\frac{x+y}{2}\right)^2 - xy = \left(\frac{x-y}{2}\right)^2 \ge 0$$

**Steps.**

1. **Split the conjunction** with `constructor`.
2. **Positivity:** `a / x > 0` by `div_pos ha hx`. With `x > 0`, linear arithmetic gives `(x + a/x)/2 > 0`.
3. **Product identity:** show `x * (a / x) = a`, using `x ≠ 0`.
4. **Lower bound:** give `nlinarith` the hint `sq_nonneg (x - a / x)`. Expanding it gives `x² + (a/x)² ≥ 2·x·(a/x)`. So `(x + a/x)² ≥ 4·x·(a/x) = 4a`.

## Lean 4 Code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  -- a / x is positive
  have hy : a / x > 0 := div_pos ha hx
  -- the product of x and a / x is a
  have hx' : x ≠ 0 := ne_of_gt hx
  have hprod : x * (a / x) = a := by field_simp
  constructor
  · -- positivity
    linarith
  · -- AM-GM
    nlinarith [sq_nonneg (x - a / x)]
```

I couldn't compile this here because I have no tool for running Lean.
