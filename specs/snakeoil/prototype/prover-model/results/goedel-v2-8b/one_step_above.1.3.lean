import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have h₁ : x + a / x > 0 := by
    have h₁₁ : a / x > 0 := by
      apply div_pos ha hx
    -- Since both x and a/x are positive, their sum is positive.
    linarith
  
  have h₂ : (x + a / x) / 2 > 0 := by
    -- Since x + a / x > 0, dividing by 2 preserves the positivity.
    have h₂₁ : 0 < (x + a / x) / 2 := by positivity
    exact h₂₁
  
  have h₃ : (x + a / x) ^ 2 ≥ 4 * a := by
    have h₃₁ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + a ^ 2 / x ^ 2 := by
      have h₃₂ : x ≠ 0 := by linarith
      field_simp [h₃₂]
      <;> ring_nf
      <;> field_simp [h₃₂]
      <;> ring_nf
      <;> nlinarith
    rw [h₃₁]
    have h₃₂ : x ^ 2 + a ^ 2 / x ^ 2 ≥ 2 * a := by
      have h₃₃ : x ≠ 0 := by linarith
      have h₃₄ : 0 < x ^ 2 := by positivity
      have h₃₅ : 0 < a ^ 2 := by positivity
      have h₃₆ : 0 < x ^ 2 * a ^ 2 := by positivity
      have h₃₇ : 0 < x ^ 2 := by positivity
      have h₃₈ : 0 < a ^ 2 := by positivity
      have h₃₉ : 0 < x ^ 2 * a ^ 2 := by positivity
      field_simp [h₃₃]
      rw [le_div_iff (by positivity)]
      nlinarith [sq_nonneg (x ^ 2 - a), sq_nonneg (x - a), sq_nonneg (x + a)]
    nlinarith
  
  have h₄ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₄₁ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring
    rw [h₄₁]
    have h₄₂ : (x + a / x) ^ 2 / 4 ≥ a := by
      -- Use the given inequality (x + a / x) ^ 2 ≥ 4 * a to prove the desired inequality
      have h₄₃ : (x + a / x) ^ 2 ≥ 4 * a := h₃
      have h₄₄ : (x + a / x) ^ 2 / 4 ≥ a := by
        -- Divide both sides of the inequality by 4
        linarith
      exact h₄₄
    exact h₄₂
  
  have h₅ : (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    refine' ⟨h₂, _⟩
    exact h₄
  
  exact h₅
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
