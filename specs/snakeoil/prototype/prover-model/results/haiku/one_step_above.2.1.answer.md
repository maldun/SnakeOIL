## Proof Plan

**Key idea:** Let $t = a/x$ and $y = (x + t)/2$. Positivity of $y$ follows from $x > 0$ and $t > 0$. For the inequality, expand $y^2 - a$ using $xt = a$:

$$y^2 - a = \frac{(x+t)^2}{4} - a = \frac{(x-t)^2}{4} + xt - a = \left(\frac{x-t}{2}\right)^2 + (xt - a).$$

Since $xt = a$, the last term vanishes, so $y^2 - a = \left(\frac{x-t}{2}\right)^2 \ge 0$.

**Steps:**

1. **Positivity of $a/x$:** `div_pos ha hx` gives $a/x > 0$.
2. **Positivity of $y$:** Both $x$ and $a/x$ are positive, so $(x + a/x)/2 > 0$ follows by `linarith`.
3. **Cancellation identity:** Prove $(a/x) \cdot x = a$ using `field_simp` with $x \neq 0$. This avoids lemma-name issues with `div_mul_cancel₀`.
4. **Polynomial identity:** Show $y \cdot y - a = ((x - a/x)/2)^2$ with `linear_combination` applied to the cancellation identity. The difference between the two sides is exactly $xt - a$, so `ring` closes it. This avoids `field_simp` on a goal that may already be closed, which would make a following `ring` fail.
5. **Nonnegativity of the square:** `sq_nonneg` gives $((x - a/x)/2)^2 \ge 0$.
6. **Conclusion:** Combine steps 4 and 5 with `linarith`.

**Intermediate lemmas:** `hax` ($a/x > 0$), `hpos` ($y > 0$), `hmul` ($a/x \cdot x = a$), `hid` (the identity), `hsq` (the square is nonnegative).

## Lean 4 Code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hax : a / x > 0 := div_pos ha hx
  have hpos : (x + a / x) / 2 > 0 := by linarith
  refine ⟨hpos, ?_⟩
  have hmul : a / x * x = a := by field_simp
  have hid : ((x + a / x) / 2) * ((x + a / x) / 2) - a
      = ((x - a / x) / 2) ^ 2 := by
    linear_combination hmul
  have hsq : ((x - a / x) / 2) ^ 2 ≥ 0 := sq_nonneg _
  linarith
```

I have no way to run Lean in this environment, so this code is unverified. The one step most likely to need adjustment is `hmul` (`field_simp` should close it given `hx0`). If it fails, `div_mul_cancel₀` is the fallback, though its argument order varies across Mathlib versions.
