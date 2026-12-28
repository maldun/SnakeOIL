## Proof plan

**Key idea.** Show that the difference RHS − LHS is nonnegative by writing it in a factored form where each factor's sign is obvious.

**Algebra.** Expanding the square gives

$$\left(\frac{x + a/x}{2}\right)^2 - a = \frac{x^2 - 2a + a^2/x^2}{4}.$$

Subtracting this from $(x^2 - a)/4$ gives

$$\frac{a - a^2/x^2}{4} = \frac{a\,(x^2 - a)}{4x^2}.$$

**Steps.**
1. Record that `x ≠ 0` (from `x > 0`), so denominators can be cleared.
2. Prove the identity above using `field_simp` followed by `ring`.
3. Show the right-hand side of the identity is nonnegative:
   - `a ≥ 0` follows from `ha`.
   - `x * x - a ≥ 0` follows from `h`.
   - `4 * (x * x) ≥ 0` follows by `positivity`.
4. Conclude with `linarith`.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- Step 1: the denominator is nonzero
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- Step 2: factored form of the difference RHS - LHS
  have key : (x * x - a) / 4 - (((x + a / x) / 2) * ((x + a / x) / 2) - a)
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- Step 3: the factored form is nonnegative
  have nonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) :=
    div_nonneg (mul_nonneg ha.le (sub_nonneg.mpr h)) (by positivity)
  -- Step 4: conclude
  linarith
```

I couldn't run Lean in this session, so I haven't compiled this proof.
