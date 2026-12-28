import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_above_pos (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 := by
  have hx' : x / 2 > 0 := by
    have : (0 : ℚ) < 2 := by norm_num
    exact div_pos hx this
  have ha' : a / 2 > 0 := by
    have : (0 : ℚ) < 2 := by norm_num
    exact div_pos ha this
  have h1 : x / 2 > 0 := hx'
  have h2 : a / 2 > 0 := ha'
  have hsum : x + a / x > 0 := by
    have hax : a / x > 0 := div_pos ha hx
    exact add_pos h1 hax
  -- divide_pos: x/2 > 0 ↔ 0 < x ∧ 0 < 2
  have h2' : (0 : ℚ) < 2 := by norm_num
  exact div_pos hsum h2'

lemma one_step_above_sq (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  -- Use the inequality: (x + a/x)/2 ≥ sqrt(a)
  have hx' : x ≠ 0 := ne_of_gt hx
  have h_nonneg : 0 ≤ (x + a / x) / 2 := by
    have : 0 ≤ x + a / x := add_nonneg (le_of_lt hx) (div_nonneg ha (le_of_lt hx))
    exact le_trans (by exact div_nonneg this (le_of_lt (by norm_num : (0:ℚ) < 2))) (le_rfl)
  -- We can just use the algebraic identity:
  -- ((x + a/x)/2)^2 = (x^2 + 2*a + a^2/x^2)/4 ≥ (4*a)/4 = a
  -- since x^2 + a^2/x^2 ≥ 2*a
  have hx2 : 0 ≤ x^2 := by nlinarith
  have h_recip : 0 ≤ a^2 / x^2 := by
    have : 0 ≤ a^2 := by nlinarith
    exact div_nonneg this (pow_two_pos_iff.mpr hx')
  have h_ge_2a : x^2 + a^2 / x^2 ≥ 2 * a := by
    -- Apply (b-a)^2 ≥ 0 -> b^2 + a^2 ≥ 2ab
    -- Here: x^2 + (a/x)^2 ≥ 2 * x * (a/x) = 2a
    have : (x - a / x)^2 ≥ 0 := by exact sq_nonneg _
    nlinarith
  have h_num : x^2 + a^2 / x^2 ≥ 2 * a := h_ge_2a
  -- Now compute the square
  -- ((x + a/x)/2)^2 = (x^2 + 2*a + a^2/x^2)/4
  -- and show it's ≥ a
  have : (x + a / x) * (x + a / x) ≥ 4 * a := by
    nlinarith
  -- divide both sides by 4 (>0)
  have h4 : (0 : ℚ) < 4 := by norm_num
  simpa [pow_two] using (div_le_div_of_nonneg_right (show (x + a / x) * (x + a / x) / 4 ≥ a from by
    -- from (x+a/x)^2 ≥ 4a
    nlinarith) (by norm_num : (0 : ℚ) ≤ 4))

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  refine ⟨one_step_above_pos a x ha hx, one_step_above_sq a x ha hx⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
