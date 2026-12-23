## Proof plan

**Key idea:** The expression simplifies exactly. Write $y = (x + a/x)/2 = (x^2 + a)/(2x)$. Then

$$y^2 - a = \frac{(x^2+a)^2 - 4ax^2}{4x^2} = \frac{(x^2-a)^2}{4x^2}.$$

So the claim becomes $\dfrac{(x^2-a)^2}{4x^2} \le \dfrac{x^2-a}{4}$.

**Reducing the inequality:** The difference of the right side and left side is

$$\frac{x^2-a}{4} - \frac{(x^2-a)^2}{4x^2} = \frac{(x^2-a)\,a}{4x^2}.$$

Since $a > 0$, $x^2 \ge a$ (from `h`), and $x^2 > 0$, this is nonnegative. The theorem follows.

**Proof structure:**
1. **Field identity:** Prove `y*y - a = (x*x - a)^2 / (4*(x*x))` using `field_simp` and `ring`, which needs `x ≠ 0`.
2. **Difference identity:** Prove `(x*x - a)/4 - (x*x - a)^2/(4*(x*x)) = a*(x*x - a)/(4*(x*x))`, again by `field_simp` and `ring`.
3. **Sign argument:** The numerator $a(x^2-a)$ is nonnegative by `mul_nonneg`, using `sub_nonneg.mpr h`. The denominator is positive by `positivity`. So `div_nonneg` gives the difference is $\ge 0$.
4. **Conclude:** Rewrite the goal with step 1 and finish with `linarith` using step 2 and step 3.

I have no tool to compile Lean here, so the code below is unverified. The `field_simp; ring` steps are the most likely places to need adjustment.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hxne : x ≠ 0 := ne_of_gt hx
  have hxx : 0 < x * x := by positivity
  -- Step 1: the left side equals (x*x - a)^2 / (4*(x*x))
  have key1 : ((x + a / x) / 2) * ((x + a / x) / 2) - a
      = (x * x - a) ^ 2 / (4 * (x * x)) := by
    field_simp
    ring
  -- Step 2: the gap between the right side and the left side
  have key2 : (x * x - a) / 4 - (x * x - a) ^ 2 / (4 * (x * x))
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- Step 3: that gap is nonnegative
  have hnonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) := by
    apply div_nonneg
    · exact mul_nonneg (le_of_lt ha) (sub_nonneg.mpr h)
    · positivity
  -- Step 4: conclude
  rw [key1]
  linarith [key2, hnonneg]
```
