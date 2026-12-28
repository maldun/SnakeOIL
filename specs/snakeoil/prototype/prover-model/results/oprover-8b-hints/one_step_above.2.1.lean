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
    linarith
  
  have h₂ : (x + a / x) / 2 > 0 := by
    have h₂₁ : (x + a / x) > 0 := h₁
    linarith
  
  have h₃ : (x - a / x) * (x - a / x) ≥ 0 := by
    have h₃₁ : (x - a / x) * (x - a / x) ≥ 0 := by
      nlinarith [sq_nonneg (x - a / x)]
    exact h₃₁
  
  have h₄ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := by
    have h₄₁ : (x - a / x) * (x - a / x) ≥ 0 := h₃
    have h₄₂ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := by
      nlinarith
    nlinarith
  
  have h₅ : (x + a / x) ^ 2 ≥ 4 * a := by
    have h₅₁ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := h₄
    have h₅₂ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := by
      ring
    nlinarith
  
  have h₆ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₆₁ : (x + a / x) ^ 2 ≥ 4 * a := h₅
    have h₆₂ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring
    rw [h₆₂]
    have h₆₃ : (x + a / x) ^ 2 / 4 ≥ a := by
      have h₆₄ : (x + a / x) ^ 2 ≥ 4 * a := h₅
      have h₆₅ : (x + a / x) ^ 2 / 4 ≥ a := by
        linarith
      exact h₆₅
    linarith
  
  have h₇ : (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    refine' ⟨h₂, h₆⟩
  
  exact h₇
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
