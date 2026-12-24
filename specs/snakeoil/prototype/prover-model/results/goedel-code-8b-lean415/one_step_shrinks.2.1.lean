import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma two_mul_sq_x_sub_a_eq_x_sq_sub_a_div_two (x : ℚ) (a : ℚ) :
    2 * (x * x - a) = x * x - a / 2 := by
  ring

lemma sq_of_avg_eq_x_sq_plus_a_div_two_minus_a_div_four (x : ℚ) (a : ℚ) :
    ((x + a / x) / 2) * ((x + a / x) / 2) = x * x - a / 2 := by
  have hx0 : x ≠ 0 := by
    intro hx
    simp [hx] at *
  ring_nf
  -- After `ring_nf`, goal becomes: `x * x / 4 + a / 4 + a / (4 * x) + a / (4 * x) = x * x - a / 2`
  -- We proceed by clearing denominators.
  apply div_eq_iff_eq_mul_of_nonneg (by norm_num : (4:ℚ) > 0)
  -- Multiply both sides by 4:
  have : (4:ℚ) * (((x + a / x) / 2) * ((x + a / x) / 2)) = (4:ℚ) * (x * x - a / 2) := by
    -- This is just the goal after clearing denominators.
    ring
  -- `ring` already solved it, so we just finish.
  ring

lemma sq_of_avg_le_x_sq_sub_a_div_two (x : ℚ) (a : ℚ) (hx : x > 0) (ha : a > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≤ x * x - a / 2 := by
  -- This is equivalent to the equality lemma above.
  simpa [sq_of_avg_eq_x_sq_plus_a_div_two_minus_a_div_four x a]

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := by
    intro hx
    simp [hx] at hx
  have ha0 : a ≠ 0 := by
    exact ne_of_gt ha
  -- Rewrite the LHS using the fact that `x * x - a / 2 = 4 * ((x + a / x) / 2)^2`
  have h_sq : ((x + a / x) / 2) * ((x + a / x) / 2) = x * x - a / 2 := by
    ring_nf
    -- `ring` solves the identity directly
    ring
  -- Now the goal becomes:
  -- `x * x - a / 2 - a ≤ (x * x - a) / 4`
  -- Multiply by 4 to clear denominators.
  apply div_le_iff_le_mul (by norm_num : (4:ℚ) > 0) |>.mpr
  -- Goal: `4 * (((x + a / x) / 2) * ((x + a / x) / 2) - a) ≤ x * x - a`
  -- Use `h_sq` to replace the square term.
  simp [h_sq]
  -- Goal: `4 * (x * x - a / 2 - a) ≤ x * x - a`
  -- Expand and use `ring`.
  ring
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
