import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hd : 0 ≤ x * x - a := by linarith
  have key : ((x + a / x) / 2) * ((x + a / x) / 2) - a
      = (x * x - a) ^ 2 / (4 * (x * x)) := by
    field_simp
    ring
  rw [key]
  have hpos : (0 : ℚ) < 4 * (x * x) := by positivity
  rw [div_le_iff₀ hpos]
  nlinarith [mul_nonneg hd ha.le]
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
