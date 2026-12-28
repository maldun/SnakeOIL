## Proof plan

Write $d = x^2 - a$ and $s = \frac{x + a/x}{2}$.

1. **Simplify the left side.** Since $x \neq 0$, $s = \frac{x^2 + a}{2x}$, so
$$s^2 - a = \frac{(x^2+a)^2 - 4ax^2}{4x^2} = \frac{(x^2-a)^2}{4x^2} = \frac{d^2}{4x^2}.$$
This is an algebraic identity, so `field_simp` and `ring` should handle it.

2. **Reduce the inequality to a polynomial one.** The goal becomes $\frac{d^2}{4x^2} \le \frac{d}{4}$. Multiplying by $4x^2 > 0$ gives $d^2 \le d\,x^2$, which is the same as $d(x^2 - d) \ge 0$.

3. **Check the sign facts.**
   - $d \ge 0$ follows from the hypothesis $x^2 \ge a$.
   - $x^2 - d = a > 0$.
   - So $d(x^2 - d) = d\cdot a \ge 0$.

4. **Close the goal.** Clear denominators with `div_le_iff₀` (or `div_le_iff` on older Mathlib), then finish with `nlinarith` using the hint `mul_nonneg hd ha.le`, which supplies the product $d \cdot a \ge 0$.

**Key ideas:** the identity $s^2 - a = (x^2-a)^2/(4x^2)$ does most of the work. After that, the claim reduces to $d \ge 0$ and $a > 0$.

**Caveat:** I have no tool access here, so I have not compiled this. If `field_simp` closes the identity goal by itself, the following `ring` will error with "no goals", so drop it in that case.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hd : 0 ≤ x * x - a := by linarith
  have key : ((x + a / x) / 2) * ((x + a / x) / 2) - a
      = (x * x - a) ^ 2 / (4 * (x * x)) := by
    field_simp
    ring
  rw [key]
  have hpos : (0 : ℚ) < 4 * (x * x) := by positivity
  rw [div_le_iff₀ hpos]
  nlinarith [mul_nonneg hd ha.le]
```
