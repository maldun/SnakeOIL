import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have h_main : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₁ : 0 < x := by linarith
    have h₂ : 0 < x * x := by positivity
    have h₃ : 0 < x * x * x := by positivity
    field_simp [h₁.ne', h₂.ne', h₃.ne']
    rw [div_le_div_iff (by positivity) (by positivity)]
    ring_nf
    nlinarith [sq_nonneg (x ^ 2 - a), sq_nonneg (x ^ 2 - 2 * x * a + a),
      sq_nonneg (x - a), mul_nonneg ha.le (sub_nonneg.mpr h),
      mul_nonneg (sq_nonneg (x - a)) ha.le,
      mul_nonneg (sq_nonneg (x + a)) ha.le,
      mul_nonneg (sq_nonneg (x ^ 2 - a)) ha.le,
      mul_nonneg (sq_nonneg (x ^ 2 - 2 * x * a + a)) ha.le]
  exact h_main
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
