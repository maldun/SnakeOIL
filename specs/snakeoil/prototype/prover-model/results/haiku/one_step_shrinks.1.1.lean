import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hxne : x ≠ 0 := ne_of_gt hx
  have hxx : 0 < x * x := by positivity
  -- Step 1: the left side equals (x*x - a)^2 / (4*(x*x))
  have key1 : ((x + a / x) / 2) * ((x + a / x) / 2) - a
      = (x * x - a) ^ 2 / (4 * (x * x)) := by
    field_simp
    ring
  -- Step 2: the gap between the right side and the left side
  have key2 : (x * x - a) / 4 - (x * x - a) ^ 2 / (4 * (x * x))
      = a * (x * x - a) / (4 * (x * x)) := by
    field_simp
    ring
  -- Step 3: that gap is nonnegative
  have hnonneg : 0 ≤ a * (x * x - a) / (4 * (x * x)) := by
    apply div_nonneg
    · exact mul_nonneg (le_of_lt ha) (sub_nonneg.mpr h)
    · positivity
  -- Step 4: conclude
  rw [key1]
  linarith [key2, hnonneg]
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
