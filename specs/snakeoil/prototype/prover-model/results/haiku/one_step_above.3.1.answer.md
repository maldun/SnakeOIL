## Proof Plan

Write $y = \frac{x + a/x}{2}$. The statement has two parts.

**Part 1: $y > 0$.** Since $a > 0$ and $x > 0$, we have $a/x > 0$ by `div_pos`. Then $x + a/x > 0$ by `add_pos`. Dividing by the numeral 2 keeps it positive, so `linarith` closes the goal.

**Part 2: $y^2 \ge a$.** Expanding the square gives

$$y^2 - a = \frac{x^2 + 2a + a^2/x^2}{4} - a = \frac{x^2 - 2a + a^2/x^2}{4} = \left(\frac{x - a/x}{2}\right)^2.$$

So the key steps are:

1. **Algebraic identity (`key`):** $y \cdot y - a = \left(\frac{x - a/x}{2}\right)\left(\frac{x - a/x}{2}\right)$. This needs $x \neq 0$ to clear denominators. `field_simp` followed by `ring` should close it.
2. **Nonnegativity:** the right-hand side is a square, so it is $\ge 0$ by `mul_self_nonneg`.
3. **Conclusion:** combine the identity and the nonnegativity with `linarith`.

**Intermediate facts:** `a / x > 0`, `x + a / x > 0`, `x ≠ 0`, and the identity `key`.

## Lean 4 Code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · have h1 : a / x > 0 := div_pos ha hx
    have h2 : x + a / x > 0 := add_pos hx h1
    linarith
  · have hx0 : x ≠ 0 := ne_of_gt hx
    have key : ((x + a / x) / 2) * ((x + a / x) / 2) - a
        = ((x - a / x) / 2) * ((x - a / x) / 2) := by
      field_simp
      ring
    have hsq : ((x - a / x) / 2) * ((x - a / x) / 2) ≥ 0 := mul_self_nonneg _
    linarith
```

I could not compile this here, since I have no tool that runs Lean. The most likely point of failure is `field_simp; ring` in `key`. If `ring` fails after `field_simp`, the usual fix is to replace those two lines with `rw [div_add_div _ _ hx0 two_ne_zero]`-style rewriting, or to try `field_simp` followed by `ring_nf`. Running `lake env lean` on the file would confirm which, if any, of these is needed.
