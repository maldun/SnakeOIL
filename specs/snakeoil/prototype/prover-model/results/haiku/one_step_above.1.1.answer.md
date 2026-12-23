## Proof plan

The statement has two parts. Let $y = \frac{x + a/x}{2}$.

1. **Positivity, $y > 0$.** Since $a > 0$ and $x > 0$, we have $a/x > 0$ by `div_pos`. Then $x + a/x > 0$, and dividing by $2$ keeps it positive.

2. **Lower bound, $y^2 \ge a$.** This is the AM-GM step. Let $t = a/x$, so $t \cdot x = a$. Expanding the square gives the identity
$$y^2 - a = \frac{(x+t)^2}{4} - tx = \frac{(x-t)^2}{4} + (tx - a).$$
Since $tx = a$ and $(x-t)^2 \ge 0$, we get $y^2 \ge a$.

**Lean strategy:**
- Use `div_pos` and `linarith` for part 1.
- Record the fact `a / x * x = a` (from `div_mul_cancel₀`) so the division is handled as an atom.
- Provide `sq_nonneg (x - a / x)` as a hint to `nlinarith`. Its ring normalization then finds the linear combination above.

I can't run Lean in this environment, so the code below is unverified.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx' : x ≠ 0 := ne_of_gt hx
  have hdiv : a / x > 0 := div_pos ha hx
  have hmul : a / x * x = a := div_mul_cancel₀ a hx'
  have hpos : (x + a / x) / 2 > 0 := by
    have hsum : x + a / x > 0 := by linarith
    linarith
  refine ⟨hpos, ?_⟩
  nlinarith [sq_nonneg (x - a / x), hmul]
```
