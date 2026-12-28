import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := 
by
  have h₁ : x + a / x > 0 := by
    have h₁₁ : a / x > 0 := by
      apply div_pos ha hx
    have h₁₂ : x > 0 := hx
    linarith
  
  have h₂ : (x + a / x) / 2 > 0 := by
    have h₂₁ : (x + a / x) > 0 := h₁
    have h₂₂ : (2 : ℚ) > 0 := by norm_num
    have h₂₃ : (x + a / x) / 2 > 0 := by
      have h₂₄ : (x + a / x) / 2 > 0 := by
        linarith
      exact h₂₄
    exact h₂₃
  
  have h₃ : (x + a / x) ^ 2 ≥ 4 * a := by
    have h₃₁ : (x - a / x) ^ 2 ≥ 0 := by
      nlinarith [sq_nonneg (x - a / x)]
    have h₃₂ : (x + a / x) ^ 2 - 4 * a = (x - a / x) ^ 2 := by
      have h₃₃ : x ≠ 0 := by linarith
      have h₃₄ : (a / x : ℚ) = a / x := rfl
      field_simp [h₃₃]
      <;> ring_nf
      <;> field_simp [h₃₃]
      <;> ring_nf
      <;> linarith
    have h₃₅ : (x + a / x) ^ 2 - 4 * a ≥ 0 := by
      linarith
    linarith
  
  have h₄ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₄₁ : ((x + a / x) / 2) * ((x + a / x) / 2) = ((x + a / x) ^ 2) / 4 := by
      ring
    rw [h₄₁]
    have h₄₂ : ((x + a / x) ^ 2) / 4 ≥ a := by
      have h₄₃ : (x + a / x) ^ 2 ≥ 4 * a := h₃
      have h₄₄ : ((x + a / x) ^ 2) / 4 ≥ a := by
        linarith
      exact h₄₄
    linarith
  
  have h₅ : (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    refine' ⟨h₂, h₄⟩
  
  exact h₅
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
