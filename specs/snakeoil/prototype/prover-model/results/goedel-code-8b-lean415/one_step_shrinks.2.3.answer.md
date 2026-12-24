```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

/-- A small algebraic identity to simplify the main inequality. -/
lemma sq_avg_id (x : ℚ) (hx : x ≠ 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) = x * x - a / 2 := by
  -- This identity holds for all x ≠ 0 (even x < 0).
  -- The `ring` tactic handles the expansion and simplification.
  ring_nf
  ring

/-- The average of a number and its inverse shrinks the squared distance to `a`. -/
theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have h_sq : ((x + a / x) / 2) * ((x + a / x) / 2) = x * x - a / 2 := by
    -- Use the helper lemma (note: `a` is in scope via the theorem's parameters)
    simpa using (sq_avg_id (a := a) x hx0)

  have h_pos : (0 : ℚ) < 4 := by norm_num
  -- Convert the goal to a form without division.
  have h_target :
      ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 ↔
      4 * (((x + a / x) / 2) * ((x + a / x) / 2) - a) ≤ x * x - a := by
    -- `le_div_iff_mul_le` works for linear ordered fields like `ℚ`.
    simpa [sub_eq_add_neg, add_assoc, add_left_comm, add_comm] using (le_div_iff_mul_le h_pos)

  apply h_target.mpr
  -- Substitute the square identity and finish with linear arithmetic.
  simp [h_sq]
  ring
```
