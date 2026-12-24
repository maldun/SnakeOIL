import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have h_main_ineq : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₁ : 0 < x * x := by positivity
    have h₂ : 0 < a * x := by positivity
    have h₃ : 0 < a * x * x := by positivity
    field_simp [h₁.ne', hx.ne', ha.ne']
    rw [le_div_iff (by positivity)]
    ring_nf
    nlinarith [sq_nonneg (x ^ 2 - a), sq_nonneg (x - a), sq_nonneg (x + a), sq_nonneg (x ^ 2 - a),
      sq_nonneg (x ^ 2 + a), sq_nonneg (x ^ 2 - 2 * a), sq_nonneg (x ^ 2 + 2 * a),
      sq_nonneg (a - x ^ 2), sq_nonneg (a + x ^ 2), sq_nonneg (x ^ 2 - 2 * a),
      sq_nonneg (x ^ 2 + 2 * a), sq_nonneg (2 * a - x ^ 2), sq_nonneg (2 * a + x ^ 2)]
  
  have h_pos : (x + a / x) / 2 > 0 := by
    have h₁ : 0 < x + a / x := by
      have h₂ : 0 < a / x := by
        apply div_pos ha hx
      linarith
    linarith
  
  exact ⟨h_pos, h_main_ineq⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
