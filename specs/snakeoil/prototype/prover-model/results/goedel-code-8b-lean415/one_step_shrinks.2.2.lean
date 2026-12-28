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
  ring

lemma sq_of_avg_le_x_sq_sub_a_div_two (x : ℚ) (a : ℚ) (hx : x > 0) (ha : a > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≤ x * x - a / 2 := by
  simpa [sq_of_avg_eq_x_sq_plus_a_div_two_minus_a_div_four x a]

lemma one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := by
    exact ne_of_gt hx
  have ha0 : a ≠ 0 := by
    exact ne_of_gt ha
  have h_sq : ((x + a / x) / 2) * ((x + a / x) / 2) = x * x - a / 2 := by
    ring_nf
    ring
  have h_x_sq_ge_a : 4 * (x * x - a) ≥ 0 := by
    have : x * x - a ≥ 0 := sub_nonneg.mpr h
    nlinarith
  -- Clear denominators on the target inequality
  have h_div : (x * x - a) / 4 = x * x - a * 4 / 16 := by
    ring
  -- Use `le_div_iff_mul_le` (since 4 > 0)
  have h_pos : (0:ℚ) < 4 := by norm_num
  have : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 ↔
      4 * (((x + a / x) / 2) * ((x + a / x) / 2) - a) ≤ x * x - a := by
    exact (le_div_iff_mul_le h_pos).symm
  apply (this.mpr)
  -- Now expand and use the square identity
  simp [h_sq]
  ring
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
