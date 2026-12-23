import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  -- a / x is positive
  have hy : a / x > 0 := div_pos ha hx
  -- the product of x and a / x is a
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hprod : x * (a / x) = a := by field_simp
  constructor
  · linarith
  · -- AM-GM: ((x + y)/2)^2 - x*y = ((x - y)/2)^2 ≥ 0
    nlinarith [sq_nonneg (x - a / x)]
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
