## Proof plan

**Key idea.** The expression is one step of the Newton (Babylonian) iteration for √a. The gap between the two sides of the inequality factors into a quantity that is visibly nonnegative.

**Step 1: Simplify the left-hand side.** Since x ≠ 0,

$$\left(\frac{x + a/x}{2}\right)^2 - a = \frac{(x - a/x)^2}{4}.$$

**Step 2: Compute the gap (right side minus left side).**

$$\frac{x^2 - a}{4} - \frac{(x - a/x)^2}{4} = \frac{a - a^2/x^2}{4} = \frac{a\,(x^2 - a)}{4x^2}.$$

**Step 3: Show the gap is nonnegative.**
- a ≥ 0 follows from `ha`.
- x² − a ≥ 0 follows from `h`.
- 4x² ≥ 0 holds because it is a product of nonnegative terms.

**Step 4: Conclude** with `linarith`, combining the identity from Step 2 with the nonnegativity from Step 3.

**Lean structure.**
- `hx0 : x ≠ 0` lets `field_simp` clear denominators.
- `key` is the algebraic identity, proved by `field_simp` and then `ring`.
- `hgap` is the nonnegativity fact, proved with `div_nonneg` and `mul_nonneg`.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- The gap between the two sides, written in factored form
  have key : (x * x - a) / 4 - (((x + a / x) / 2) * ((x + a / x) / 2) - a)
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- The gap is nonnegative
  have hgap : 0 ≤ a * (x * x - a) / (4 * (x * x)) := by
    apply div_nonneg
    · exact mul_nonneg ha.le (by linarith)
    · positivity
  linarith
```

I haven't compiled this, because I have no way to run Lean in this session. I checked the algebraic identity in `key` by hand.
