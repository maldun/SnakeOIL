## Proof plan

The goal has two parts, both about the Newton (Babylonian) step `y = (x + a/x) / 2` for approximating √a.

**1. Positivity: `y > 0`**
- Since `a > 0` and `x > 0`, `div_pos` gives `a / x > 0`.
- So `x + a / x > 0`, and halving keeps it positive. `linarith` closes this.

**2. Lower bound: `y * y ≥ a`**
- The key identity is the AM-GM argument:
  $$\left(\frac{x + a/x}{2}\right)^2 - a = \left(\frac{x - a/x}{2}\right)^2 \ge 0$$
- It relies on the cancellation `x * (a / x) = a`, which is valid because `x ≠ 0`. We prove this as a helper fact with `field_simp`.
- We then give `nlinarith` the hint `sq_nonneg (x - a / x)`. Together with the cancellation fact, the inequality becomes linear in the nonlinear terms.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · -- Positivity
    have h1 : a / x > 0 := div_pos ha hx
    linarith
  · -- AM-GM: y² - a = ((x - a/x) / 2)²
    have hx' : x ≠ 0 := ne_of_gt hx
    have h2 : x * (a / x) = a := by field_simp
    nlinarith [sq_nonneg (x - a / x)]
```

I couldn't run Lean in this session, so this code has not been compiled.
