import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx' : x ≠ 0 := ne_of_gt hx
  have hdiv : a / x > 0 := div_pos ha hx
  have hmul : a / x * x = a := div_mul_cancel₀ a hx'
  have hpos : (x + a / x) / 2 > 0 := by
    have hsum : x + a / x > 0 := by linarith
    linarith
  refine ⟨hpos, ?_⟩
  nlinarith [sq_nonneg (x - a / x), hmul]
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
