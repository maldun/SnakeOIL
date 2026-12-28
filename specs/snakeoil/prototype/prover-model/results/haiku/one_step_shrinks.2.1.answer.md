## Proof Plan

**Key idea:** Compute the difference between the two sides exactly. Let $t = x^2 - a \ge 0$. Then

$$\left(\frac{x + a/x}{2}\right)^2 - a = \frac{(x - a/x)^2}{4} = \frac{(x^2 - a)^2}{4x^2} = \frac{t^2}{4x^2}.$$

Subtracting the right-hand side $\frac{t}{4}$ gives

$$\frac{t^2}{4x^2} - \frac{t}{4} = \frac{t}{4}\left(\frac{t}{x^2} - 1\right) = \frac{t}{4}\cdot\frac{-a}{x^2} = -\frac{(x^2 - a)\,a}{4x^2}.$$

Since $x^2 - a \ge 0$, $a > 0$, and $x^2 > 0$, this quantity is $\le 0$, which is the goal.

**Steps:**

1. **Establish nonzero-ness.** Derive `x ≠ 0` from `hx`, so `field_simp` can clear the denominators $x$ and $2$.
2. **Prove the exact identity** `LHS - RHS = -(((x*x - a) * a) / (4 * (x*x)))`. This is a rational-function identity, so `field_simp` followed by `ring` should close it.
3. **Show the numerator is nonnegative:** `(x*x - a) * a ≥ 0`, from `h` (giving `x*x - a ≥ 0`) and `ha`.
4. **Show the denominator is positive:** `4 * (x*x) > 0`, by `positivity`.
5. **Conclude:** the fraction is nonnegative by `div_nonneg`, so the negated fraction is $\le 0$. Then `linarith` finishes.

Using `div_nonneg` avoids relying on a lemma name for nonpositive division, which I'm not certain of in current Mathlib.

## Lean 4 Proof

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have key : ((x + a / x) / 2) * ((x + a / x) / 2) - a - (x * x - a) / 4
      = -(((x * x - a) * a) / (4 * (x * x))) := by
    field_simp
    ring
  have hnum : 0 ≤ (x * x - a) * a := mul_nonneg (by linarith) (le_of_lt ha)
  have hden : 0 < 4 * (x * x) := by positivity
  have hfrac : 0 ≤ ((x * x - a) * a) / (4 * (x * x)) := div_nonneg hnum (le_of_lt hden)
  linarith
```

I have no way to run Lean in this environment, so this is unverified. The most likely failure point is the `field_simp; ring` step in `key`. If `ring` fails after `field_simp`, the usual fix is to replace it with `rw [div_add_div _ _ hx0 ..]` or to try `field_simp` followed by `ring_nf`.
