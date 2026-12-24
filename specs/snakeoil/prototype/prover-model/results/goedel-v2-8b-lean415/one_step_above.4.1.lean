import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have h₁ : (x + a / x) / 2 > 0 := by
    have h₂ : x + a / x > 0 := by
      have h₃ : a / x > 0 := by
        -- Prove that a / x > 0 using the fact that a > 0 and x > 0
        apply div_pos ha hx
      -- Since x > 0 and a / x > 0, their sum is positive
      linarith
    -- Since x + a / x > 0, dividing by 2 (which is positive) preserves the inequality
    linarith
  
  have h₂ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₃ : 0 < x := hx
    have h₄ : 0 < a := ha
    have h₅ : 0 < x ^ 2 := by positivity
    have h₆ : 0 < x ^ 4 := by positivity
    have h₇ : 0 < a * x ^ 2 := by positivity
    have h₈ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + a ^ 2 / x ^ 2 := by
      have h₈₁ : (x + a / x) ^ 2 = x ^ 2 + 2 * (x * (a / x)) + (a / x) ^ 2 := by
        ring
      rw [h₈₁]
      have h₈₂ : x * (a / x) = a := by
        field_simp [h₃.ne']
        <;> ring
        <;> field_simp [h₃.ne']
        <;> ring
      have h₈₃ : (a / x) ^ 2 = a ^ 2 / x ^ 2 := by
        field_simp [h₃.ne']
        <;> ring
        <;> field_simp [h₃.ne']
        <;> ring
      rw [h₈₂, h₈₃]
      <;> ring
      <;> field_simp [h₃.ne']
      <;> ring
    have h₉ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring
    rw [h₉]
    have h₁₀ : (x + a / x) ^ 2 / 4 = (x ^ 2 + 2 * a + a ^ 2 / x ^ 2) / 4 := by
      rw [h₈]
      <;> ring
    rw [h₁₀]
    have h₁₁ : (x ^ 2 + 2 * a + a ^ 2 / x ^ 2) / 4 ≥ a := by
      have h₁₂ : x ^ 2 + a ^ 2 / x ^ 2 ≥ 2 * a := by
        have h₁₃ : 0 < x ^ 2 := by positivity
        have h₁₄ : 0 < a ^ 2 := by positivity
        have h₁₅ : 0 < x ^ 2 * a := by positivity
        field_simp [h₁₃.ne']
        rw [le_div_iff (by positivity)]
        nlinarith [sq_nonneg (x ^ 2 - a)]
      have h₁₆ : x ^ 2 + 2 * a + a ^ 2 / x ^ 2 ≥ 4 * a := by
        linarith
      have h₁₇ : (x ^ 2 + 2 * a + a ^ 2 / x ^ 2) / 4 ≥ a := by
        linarith
      exact h₁₇
    linarith
  
  exact ⟨h₁, h₂⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
