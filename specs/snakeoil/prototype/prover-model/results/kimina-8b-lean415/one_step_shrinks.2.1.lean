import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx2_pos : x ^ 2 > 0 := by
    nlinarith [hx]
  have h1 : x * x ≥ a := h
  have h4 : 0 < x ^ 2 := by nlinarith [hx]
  have h7 : ((x + a / x) / 2) * ((x + a / x) / 2) - a - ((x * x - a) / 4) ≤ 0 := by
    have h8 : ((x + a / x) / 2) * ((x + a / x) / 2) - a - ((x * x - a) / 4) = (a ^ 2 - a * x ^ 2) / (4 * x ^ 2) := by
      field_simp
      ring
    rw [h8]
    have h9 : a ^ 2 - a * x ^ 2 ≤ 0 := by
      have h10 : x ^ 2 ≥ a := by nlinarith [h]
      nlinarith [sq_nonneg (x ^ 2 - a), sq_nonneg (a - x ^ 2), sq_nonneg (x), sq_nonneg (a), h10, mul_pos ha (show 0 < x by linarith)]
    have h11 : 0 ≤ 4 * x ^ 2 := by
      positivity
    apply div_nonpos_of_nonpos_of_nonneg
    · -- Show numerator is nonpositive
      linarith
    · -- Show denominator is nonnegative
      positivity
  linarith
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
