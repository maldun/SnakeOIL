import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_above_pos (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 := by
  have hx' : x / 2 > 0 := by
    exact div_pos hx (show (0:ℚ) < 2 by norm_num)
  have ha' : a / (2:ℚ) > 0 := by
    exact div_pos ha (show (0:ℚ) < 2 by norm_num)
  have hx_div : x / 2 = x * (1/2) := by ring
  have ha_div : a / 2 = a * (1/2) := by ring
  have hsum : x + a / x > 0 := by
    have hax : a / x > 0 := by
      exact div_pos ha hx
    exact add_pos hx hax
  have hdiv2 : (x + a / x) / 2 > 0 := by
    exact div_pos hsum (show (0:ℚ) < 2 by norm_num)
  exact hdiv2

lemma one_step_above_sq (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  -- Use the inequality (x + a/x)^2 / 4 >= a
  have hx_inv : x ≠ 0 := ne_of_gt hx
  have h_mul : x * (a / x) = a := by
    field_simp [hx_inv]
  have h_sq : (x + a / x) * (x + a / x) ≥ (2 * (x * (a / x))) := by
    -- Expand and use x*x + a/x*a/x + x*(a/x) + a/x*x >= ...
    have h1 : x * x + a / x * a / x ≥ 0 := by
      have hxx : x * x ≥ 0 := sq_nonneg x
      have hax : a / x * a / x ≥ 0 := sq_nonneg (a / x)
      exact add_nonneg hxx hax
    have h2 : x * (a / x) + a / x * x ≥ 2 * (x * (a / x)) := by
      -- a/x*x = x*(a/x)
      have : a / x * x = x * (a / x) := by
        simp [mul_comm, mul_left_comm, mul_assoc]
      -- Use a*x + a*x >= 2*a*x
      rw [this]
      nlinarith
    -- Combine
    nlinarith [h1, h2]
  have h_div : (x + a / x) * (x + a / x) / 4 ≥ a := by
    -- Replace 2*(x*(a/x)) with 2*a
    have h2a : 2 * (x * (a / x)) = 2 * a := by
      rw [h_mul, mul_assoc]
    -- Divide the inequality by 4
    have : (x + a / x) * (x + a / x) / 4 ≥ (2 * (x * (a / x))) / 4 := by
      exact (div_le_div_of_nonneg_right h_sq (by norm_num : (0:ℚ) ≤ 4))
    -- Simplify RHS
    simpa [h2a] using this
  -- Relate (x + a/x)/2 * (x + a/x)/2 with (x + a/x)*(x + a/x)/4
  have h_expand : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) * (x + a / x) / 4 := by
    ring_nf
    -- (x+a/x)^2 / 4
    simp [pow_two, mul_assoc, mul_left_comm, mul_comm, div_eq_mul_inv]
  -- Finish
  simpa [h_expand] using h_div

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · exact one_step_above_pos a x ha hx
  · exact one_step_above_sq a x ha hx
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
