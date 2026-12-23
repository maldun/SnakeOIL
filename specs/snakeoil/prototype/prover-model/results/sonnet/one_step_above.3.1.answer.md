## Proof plan

Let `y = a / x`. The expression `(x + y) / 2` is the Babylonian (Newton) step for approximating √a. The theorem says that one step gives a positive number whose square is at least `a`.

**Part 1: positivity.** Since `a > 0` and `x > 0`, we have `a / x > 0`. Therefore `x + a / x > 0`, and dividing by 2 keeps it positive. The `positivity` tactic handles this.

**Part 2: the lower bound.** This is the AM–GM inequality.

1. The key fact is `x * (a / x) = a`, which holds because `x ≠ 0`.
2. There is an algebraic identity:
   `((x + y) / 2)² - x * y = ((x - y) / 2)²`
3. The right side is a square, so it is nonnegative. Hence `((x + y) / 2)² ≥ x * y = a`.

In Lean, `nlinarith` can finish this once it has the hint `sq_nonneg (x - a / x)` and the equation from step 1. It can treat `a / x` as a single atom.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · -- positivity of the Newton step
    positivity
  · -- AM–GM: ((x + y)/2)² - x*y = ((x - y)/2)² ≥ 0, with y = a / x
    have h : x * (a / x) = a := mul_div_cancel₀ a hx.ne'
    nlinarith [sq_nonneg (x - a / x)]
```

I couldn't run Lean in this session, so this code hasn't been compiled.
