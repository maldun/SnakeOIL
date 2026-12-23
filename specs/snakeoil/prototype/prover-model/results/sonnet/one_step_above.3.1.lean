import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · -- positivity of the Newton step
    positivity
  · -- AM–GM: ((x + y)/2)² - x*y = ((x - y)/2)² ≥ 0, with y = a / x
    have h : x * (a / x) = a := mul_div_cancel₀ a hx.ne'
    nlinarith [sq_nonneg (x - a / x)]
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
