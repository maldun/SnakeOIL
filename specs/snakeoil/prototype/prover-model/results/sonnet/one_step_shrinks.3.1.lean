import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- Step 1: the denominator is nonzero
  have hx0 : x ≠ 0 := ne_of_gt hx
  -- Step 2: factored form of the difference RHS - LHS
  have key : (x * x - a) / 4 - (((x + a / x) / 2) * ((x + a / x) / 2) - a)
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- Step 3: the factored form is nonnegative
  have nonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) :=
    div_nonneg (mul_nonneg ha.le (sub_nonneg.mpr h)) (by positivity)
  -- Step 4: conclude
  linarith
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
