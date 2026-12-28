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
  
  have h₃ : x * (a / x) = a := by
    have h₃₁ : x ≠ 0 := by linarith
    field_simp [h₃₁]
    <;> ring
    <;> linarith
  
  have h₄ : (x - a / x) ^ 2 ≥ 0 := by
    have h₄₁ : (x - a / x) ^ 2 ≥ 0 := by
      nlinarith [sq_nonneg (x - a / x)]
    exact h₄₁
  
  have h₅ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := by
    have h₅₁ : (x - a / x) ^ 2 ≥ 0 := h₄
    have h₅₂ : (x - a / x) ^ 2 = x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 := by
      ring
    rw [h₅₂] at h₅₁
    have h₅₃ : x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 ≥ 0 := h₅₁
    have h₅₄ : x * (a / x) = a := h₃
    have h₅₅ : x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 = x ^ 2 - 2 * a + (a / x) ^ 2 := by
      rw [h₅₄]
      <;> ring
    linarith
  
  have h₆ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := by
    have h₆₁ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := h₅
    linarith
  
  have h₇ : (x + a / x) ^ 2 ≥ 4 * a := by
    have h₇₁ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := by
      have h₇₂ : x * (a / x) = a := h₃
      calc
        (x + a / x) ^ 2 = x ^ 2 + 2 * (x * (a / x)) + (a / x) ^ 2 := by ring
        _ = x ^ 2 + 2 * a + (a / x) ^ 2 := by
          have h₇₃ : x * (a / x) = a := h₃
          rw [h₇₃]
          <;> ring
    rw [h₇₁]
    linarith
  
  have h₈ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₈₁ : (x + a / x) ^ 2 ≥ 4 * a := h₇
    have h₈₂ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring
      <;>
      (try norm_num) <;>
      (try linarith)
    rw [h₈₂]
    have h₈₃ : (x + a / x) ^ 2 / 4 ≥ a := by
      have h₈₄ : (x + a / x) ^ 2 ≥ 4 * a := h₇
      have h₈₅ : (x + a / x) ^ 2 / 4 ≥ a := by
        linarith
      linarith
    linarith
  
  have h₉ : (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    refine' ⟨h₂, h₈⟩
  
  exact h₉
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
