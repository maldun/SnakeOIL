import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_above_pos (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 := by
  have hsum : x + a / x > 0 := by
    have hax : a / x > 0 := by
      exact div_pos ha hx
    exact add_pos hx hax
  exact div_pos hsum (by norm_num : (0:ℚ) < 2)

lemma one_step_above_sq (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  -- Use the standard inequality (x + a/x)^2 / 4 >= a for x > 0, a > 0.
  -- This is equivalent to (x + a/x)^2 >= 4a.
  have h_sq : (x + a / x) * (x + a / x) ≥ 4 * a := by
    nlinarith
  have h_div : (x + a / x) * (x + a / x) / 4 ≥ a := by
    exact (div_le_div_of_nonneg_right h_sq (by norm_num : (0:ℚ) ≤ 4))
  have h_expand : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) * (x + a / x) / 4 := by
    ring_nf
    simp [pow_two, mul_assoc, mul_left_comm, mul_comm, div_eq_mul_inv]
  simpa [h_expand] using h_div

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · exact one_step_above_pos a x ha hx
  · exact one_step_above_sq a x ha hx
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
