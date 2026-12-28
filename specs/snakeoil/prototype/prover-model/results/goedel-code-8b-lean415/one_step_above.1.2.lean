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
  have hax : a / x > 0 := div_pos ha hx
  have hsum : x + a / x > 0 := add_pos (by linarith) hax
  have : (0 : ℚ) < 2 := by norm_num
  exact div_pos hsum this

lemma one_step_above_sq (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx' : x ≠ 0 := ne_of_gt hx
  have h_ge_2a : x^2 + a^2 / x^2 ≥ 2 * a := by
    have : (x - a / x)^2 ≥ 0 := by exact sq_nonneg _
    nlinarith
  have h_sq : (x + a / x)^2 ≥ 4 * a := by
    -- (x + a/x)^2 = x^2 + 2*a + a^2/x^2 ≥ 2*a + 2*a = 4*a
    nlinarith
  have h4 : (0 : ℚ) < 4 := by norm_num
  -- Use: (x + a/x)^2 / 4 ≥ a  <-> (x + a/x)^2 ≥ 4*a
  have h_div : (x + a / x)^2 / 4 ≥ a := by
    exact (div_le_iff₀ h4).2 h_sq
  -- ((x + a/x)/2)^2 = (x + a/x)^2 / 4
  simpa [pow_two, mul_assoc] using h_div

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  refine ⟨one_step_above_pos a x ha hx, one_step_above_sq a x ha hx⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
