import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have h_main₁ : (x + a / x) / 2 > 0 := by
    have h₁ : x + a / x > 0 := by
      -- Prove that x + a / x > 0 using the fact that x > 0 and a > 0
      have h₂ : a / x > 0 := by
        -- Since a > 0 and x > 0, a / x > 0
        apply div_pos ha hx
      -- Since x > 0 and a / x > 0, x + a / x > 0
      linarith
    -- Since x + a / x > 0, (x + a / x) / 2 > 0
    have h₃ : (x + a / x) / 2 > 0 := by
      linarith
    exact h₃
  
  have h_main₂ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₁ : 0 < x := by linarith
    have h₂ : 0 < a := by linarith
    have h₃ : 0 < x * x := by positivity
    have h₄ : 0 < x * a := by positivity
    have h₅ : 0 < x * x * x := by positivity
    have h₆ : 0 < x * x * a := by positivity
    -- Use the fact that the square of a real number is non-negative to prove the inequality
    have h₇ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
      field_simp [h₁.ne', h₂.ne', h₃.ne', h₄.ne', h₅.ne', h₆.ne']
      rw [le_div_iff (by positivity)]
      -- Use nlinarith to prove the inequality
      nlinarith [sq_nonneg (x - a), sq_nonneg (x + a), sq_nonneg (x ^ 2 - a),
        sq_nonneg (x ^ 2 + a), sq_nonneg (x ^ 2 - 2 * x * a + a),
        sq_nonneg (x ^ 2 + 2 * x * a + a), sq_nonneg (x ^ 2 - 2 * x * a - a),
        sq_nonneg (x ^ 2 + 2 * x * a - a)]
    exact h₇
  
  exact ⟨h_main₁, h_main₂⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
