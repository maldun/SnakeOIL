import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hax : a / x > 0 := div_pos ha hx
  have hpos : (x + a / x) / 2 > 0 := by linarith
  refine ⟨hpos, ?_⟩
  have hmul : a / x * x = a := by field_simp
  have hid : ((x + a / x) / 2) * ((x + a / x) / 2) - a
      = ((x - a / x) / 2) ^ 2 := by
    linear_combination hmul
  have hsq : ((x - a / x) / 2) ^ 2 ≥ 0 := sq_nonneg _
  linarith
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
