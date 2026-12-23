## Proof plan

**Key identity.** Subtracting `a` from the square of the Newton step gives a perfect square:

$$\left(\frac{x + a/x}{2}\right)^2 - a = \frac{(x - a/x)^2}{4} = \frac{(x^2-a)^2}{4x^2}$$

**Compare with the right-hand side.** The difference between the two sides factors cleanly:

$$\frac{x^2-a}{4} - \frac{(x^2-a)^2}{4x^2} = \frac{a\,(x^2-a)}{4x^2}$$

**Sign analysis.** This quantity is nonnegative because:
- `a > 0` is given,
- `x * x - a ≥ 0` follows from `h`,
- `4 * (x * x) > 0` since `x > 0`.

**Lean structure.**
1. Record `x ≠ 0` so that `field_simp` can clear denominators.
2. Prove the identity for `RHS - LHS` using `field_simp` and `ring`.
3. Prove the resulting fraction is nonnegative using `div_nonneg`, `mul_nonneg` and `positivity`.
4. Conclude with `linarith`.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- x is nonzero, so denominators can be cleared
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- Express RHS - LHS as a single fraction
  have key : (x * x - a) / 4 - (((x + a / x) / 2) * ((x + a / x) / 2) - a)
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- That fraction is nonnegative
  have nonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) := by
    apply div_nonneg
    · exact mul_nonneg ha.le (by linarith)
    · positivity
  linarith
```

I couldn't compile this here because I have no tools for running code. I checked the algebraic identity by hand.
