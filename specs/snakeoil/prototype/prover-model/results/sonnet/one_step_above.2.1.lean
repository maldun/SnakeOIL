import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · -- Positivity
    have h1 : a / x > 0 := div_pos ha hx
    linarith
  · -- AM-GM: y² - a = ((x - a/x) / 2)²
    have hx' : x ≠ 0 := ne_of_gt hx
    have h2 : x * (a / x) = a := by field_simp
    nlinarith [sq_nonneg (x - a / x)]
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
