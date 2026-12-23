import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have key : ((x + a / x) / 2) * ((x + a / x) / 2) - a - (x * x - a) / 4
      = -(((x * x - a) * a) / (4 * (x * x))) := by
    field_simp
    ring
  have hnum : 0 ≤ (x * x - a) * a := mul_nonneg (by linarith) (le_of_lt ha)
  have hden : 0 < 4 * (x * x) := by positivity
  have hfrac : 0 ≤ ((x * x - a) * a) / (4 * (x * x)) := div_nonneg hnum (le_of_lt hden)
  linarith
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
