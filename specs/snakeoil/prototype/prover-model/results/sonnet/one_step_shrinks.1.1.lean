import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- x is nonzero, so denominators can be cleared
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- Express RHS - LHS as a single fraction
  have key : (x * x - a) / 4 - (((x + a / x) / 2) * ((x + a / x) / 2) - a)
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- That fraction is nonnegative
  have nonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) := by
    apply div_nonneg
    · exact mul_nonneg ha.le (by linarith)
    · positivity
  linarith
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
