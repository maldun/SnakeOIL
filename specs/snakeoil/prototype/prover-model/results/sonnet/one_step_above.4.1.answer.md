## Proof plan

Let `y = a / x`. The expression `(x + y) / 2` is one step of the Babylonian (Heron) method for approximating √a.

**Goal 1: positivity.** Since `a > 0` and `x > 0`, we have `a / x > 0` (by `div_pos`). The sum `x + a / x` is then positive, and so is half of it.

**Goal 2: the square is at least `a`.** This is the AM-GM inequality.

- The key fact is `x * (a / x) = a`, which holds because `x ≠ 0`.
- The key identity is
  `((x + y) / 2)² - x·y = ((x - y) / 2)²`.
- The right side is nonnegative, so `((x + y) / 2)² ≥ x·y = a`.

In Lean, we give `nlinarith` the hint `sq_nonneg (x - a / x)` and the equation `x * (a / x) = a`. The goal then follows by linear arithmetic over these terms.

## Lean 4 code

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
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hprod : x * (a / x) = a := by field_simp
  constructor
  · linarith
  · -- AM-GM: ((x + y)/2)^2 - x*y = ((x - y)/2)^2 ≥ 0
    nlinarith [sq_nonneg (x - a / x)]
```

I couldn't run Lean in this session, so this code has not been compiled.
