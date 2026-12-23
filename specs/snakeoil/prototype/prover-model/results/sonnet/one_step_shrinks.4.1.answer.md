## Proof plan

**1. Rewrite the difference.** Let y = (x + a/x)/2. Instead of bounding y² − a directly, compute the gap between the two sides:

$$\frac{x^2-a}{4} - \left(y^2 - a\right) = \frac{x^2 - a - \left(x^2 + 2a + a^2/x^2\right) + 4a}{4} = \frac{a - a^2/x^2}{4} = \frac{a\,(x^2-a)}{4x^2}$$

**2. Show the gap is nonnegative.**
- `a ≥ 0` follows from `ha`.
- `x * x - a ≥ 0` follows from `h`.
- The denominator `4 * (x * x)` is positive because `x > 0`.

**3. Conclude.** The right side minus the left side is nonnegative, so `linarith` closes the goal.

**Lean tactics:** `field_simp` and `ring` prove the algebraic identity, using `x ≠ 0`. `div_nonneg`, `mul_nonneg` and `positivity` handle the sign argument.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- The gap between the two sides, written as a single fraction
  have key : (x * x - a) / 4 - (((x + a / x) / 2) * ((x + a / x) / 2) - a)
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- The gap is nonnegative
  have gap_nonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) :=
    div_nonneg (mul_nonneg ha.le (by linarith)) (by positivity)
  linarith
```

I couldn't compile this here because I have no tool for running Lean. I checked the algebraic identity by hand.
