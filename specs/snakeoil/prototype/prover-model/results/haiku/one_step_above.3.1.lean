import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · have h1 : a / x > 0 := div_pos ha hx
    have h2 : x + a / x > 0 := add_pos hx h1
    linarith
  · have hx0 : x ≠ 0 := ne_of_gt hx
    have key : ((x + a / x) / 2) * ((x + a / x) / 2) - a
        = ((x - a / x) / 2) * ((x - a / x) / 2) := by
      field_simp
      ring
    have hsq : ((x - a / x) / 2) * ((x - a / x) / 2) ≥ 0 := mul_self_nonneg _
    linarith
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
