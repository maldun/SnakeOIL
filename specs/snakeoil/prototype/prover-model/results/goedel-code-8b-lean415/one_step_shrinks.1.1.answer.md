```lean
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

-- Helper lemma 1: simplify the square of the average (x + a/x)/2
lemma sq_avg (a x : ℚ) (hx : x ≠ 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) = (x * x + 2 * a + a * (a / x) / x) / 4 := by
  field_simp [hx]
  ring

-- Helper lemma 2: relate (x*x - a)/4 to the target inequality
lemma target_eq (a x : ℚ) :
    (x * x - a) / 4 = (x * x) / 4 - a / 4 := by
  ring

-- Helper lemma 3: show that the "new" difference is smaller than the "old" difference
lemma one_step_shrinks_core (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- Expand the LHS using the square of the average
  simp [sq_avg a x hx0]
  -- Now we need to show:
  -- (x*x + 2*a + a*(a/x)/x) / 4 - a ≤ (x*x - a) / 4
  -- Multiply by 4 and simplify
  have : (x * x + 2 * a + a * (a / x) / x) - 4 * a ≤ x * x - a := by
    -- Simplify constants
    simp [sub_eq_add_neg]
    -- Reduce to showing: x*x + 2*a + a*(a/x)/x - 4*a ≤ x*x - a
    -- which is: x*x + 2*a + a*(a/x)/x - 4*a - (x*x - a) ≤ 0
    -- i.e.: a*(a/x)/x - a ≤ 0
    -- i.e.: a*(a/x^2) - a ≤ 0
    -- i.e.: a*(a - x^2)/x^2 ≤ 0
    -- Since ha : a > 0, hx : x > 0, and h : x^2 ≥ a, we have a - x^2 ≤ 0
    -- so the product is ≤ 0.
    have h_nonneg : x * x ≥ a := h
    have hx_sq_pos : x * x > 0 := mul_pos hx hx
    have ha_pos : a > 0 := ha
    -- Work on the simplified goal
    calc
      x * x + 2 * a + a * (a / x) / x - 4 * a
          = x * x + (2 * a - 4 * a) + a * (a / x) / x := by ring
      _   = x * x + (-2 * a) + a * (a / x) / x := by ring
      _   = x * x - a + a * (a / x) / x - a := by ring
      _   ≤ x * x - a := by
            -- it suffices to show: a * (a / x) / x ≤ a
            -- i.e.: a^2 / x^2 ≤ a
            -- i.e.: a^2 ≤ a * x^2
            -- i.e.: a ≤ x^2
            -- which follows from h
            have : a * (a / x) / x ≤ a := by
              have h1 : a / x ≤ x := by
                -- a/x ≤ x  <-> a ≤ x^2
                -- since x > 0
                have : a ≤ x * x := h
                simpa [div_le_iff (show x > 0 from hx), mul_assoc] using this
              -- multiply both sides by a (a > 0)
              have h2 : a * (a / x) ≤ a * x := mul_le_mul_of_nonneg_left h1 (le_of_lt ha_pos)
              -- divide by x (x > 0)
              simpa [mul_assoc, div_eq_mul_inv] using (mul_le_mul_of_nonneg_left h2 (le_of_lt hx_sq_pos))
            linarith
  -- Convert the scaled inequality back
  -- (x*x + 2*a + a*(a/x)/x)/4 - a ≤ (x*x - a)/4
  -- is equivalent to: (x*x + 2*a + a*(a/x)/x) - 4*a ≤ x*x - a
  exact (mul_le_mul_of_nonneg_left this (by norm_num : (0:ℚ) ≤ 4)).trans_le' (by ring)

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  exact one_step_shrinks_core a x ha hx h
```
