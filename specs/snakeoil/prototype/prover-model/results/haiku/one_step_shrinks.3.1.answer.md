## Proof plan

**Key identity.** Let $t = a/x$. Then $tx = a$, and the goal becomes a polynomial inequality in $x$ and $t$:

- LHS: $\left(\frac{x+t}{2}\right)^2 - a = \frac{(x+t)^2 - 4tx}{4} = \frac{(x-t)^2}{4}$
- RHS: $\frac{x^2 - a}{4} = \frac{x^2 - tx}{4}$

So the goal is $(x-t)^2 \le x^2 - tx$, which simplifies to $t^2 \le tx$, i.e. $t(t - x) \le 0$.

**Why it holds.** Since $t > 0$, it suffices that $t \le x$. This is equivalent to $a/x \le x$, i.e. $a \le x^2$, which is exactly the hypothesis `h`.

**Proof structure.**
1. Introduce $t = a/x$ as a fresh variable, so that `nlinarith` sees a polynomial atom rather than a division.
2. Derive $tx = a$ (from $x \neq 0$) and $t > 0$ (from $a, x > 0$).
3. Derive $t \le x$ by rewriting with `div_le_iff₀` and using `h`.
4. Rewrite the goal in terms of $t$ and close it with `nlinarith`, supplying the product hint $t(x - t) \ge 0$.

I have no tool to compile this, so the code below is checked by hand, not by Lean.

## Lean 4 code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  obtain ⟨t, ht_def⟩ : ∃ t, t = a / x := ⟨_, rfl⟩
  have htx : t * x = a := by
    rw [ht_def]
    field_simp
  have htpos : 0 < t := by
    rw [ht_def]
    exact div_pos ha hx
  have htle : t ≤ x := by
    rw [ht_def, div_le_iff₀ hx]
    nlinarith
  rw [← ht_def]
  nlinarith [mul_nonneg htpos.le (sub_nonneg.mpr htle)]
```

**Choices I made:**
- I used `field_simp` for `a / x * x = a` instead of naming a specific cancellation lemma, since lemma names like `div_mul_cancel₀` have changed across Mathlib versions.
- I used `div_le_iff₀`, the current name for this lemma. If your Mathlib is older, it may be called `div_le_iff`.
