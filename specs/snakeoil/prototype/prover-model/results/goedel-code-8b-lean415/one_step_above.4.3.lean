import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_above_pos (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 := by
  have hx' : x ≠ 0 := ne_of_gt hx
  have hax : a / x > 0 := div_pos ha hx
  have hsum : x + a / x > 0 := add_pos hx hax
  have h2 : (0 : ℚ) < 2 := by norm_num
  exact div_pos hsum h2

lemma one_step_above_sq (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  nlinarith [ha, hx]

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · exact one_step_above_pos a x ha hx
  · exact one_step_above_sq a x ha hx
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
