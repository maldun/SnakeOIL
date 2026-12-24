import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := 
by
  have h₁ : a / x > 0 := by
    apply div_pos ha hx
  
  have h₂ : x + a / x > 0 := by
    linarith
  
  have h₃ : (x + a / x) / 2 > 0 := by
    linarith
  
  have h₄ : (x - a / x) ^ 2 ≥ 0 := by
    nlinarith [sq_nonneg (x - a / x)]
  
  have h₅ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := by
    have h₅₁ : (x - a / x) ^ 2 ≥ 0 := h₄
    have h₅₂ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := by
      have h₅₃ : (x - a / x) ^ 2 = x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 := by
        ring
      have h₅₄ : x * (a / x) = a := by
        have h₅₅ : x ≠ 0 := by linarith
        field_simp [h₅₅] at *
        <;> ring_nf at * <;> nlinarith
      have h₅₅ : (x - a / x) ^ 2 = x ^ 2 - 2 * a + (a / x) ^ 2 := by
        rw [h₅₃]
        have h₅₆ : x * (a / x) = a := by
          have h₅₇ : x ≠ 0 := by linarith
          field_simp [h₅₇] at *
          <;> ring_nf at * <;> nlinarith
        simp [h₅₆]
        <;> ring_nf
        <;> linarith
      have h₅₆ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := by
        linarith
      linarith
    linarith
  
  have h₆ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := by
    have h₆₁ : x * (a / x) = a := by
      have h₆₂ : x ≠ 0 := by linarith
      field_simp [h₆₂] at *
      <;> ring_nf at * <;> nlinarith
    calc
      (x + a / x) ^ 2 = x ^ 2 + 2 * (x * (a / x)) + (a / x) ^ 2 := by ring
      _ = x ^ 2 + 2 * a + (a / x) ^ 2 := by
        have h₆₃ : x * (a / x) = a := h₆₁
        rw [h₆₃]
        <;> ring
      _ = x ^ 2 + 2 * a + (a / x) ^ 2 := by ring
  
  have h₇ : (x + a / x) ^ 2 ≥ 4 * a := by
    have h₇₁ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := h₅
    have h₇₂ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := h₆
    nlinarith
  
  have h₈ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h₈₁ : (x + a / x) ^ 2 ≥ 4 * a := h₇
    have h₈₂ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring
      <;>
      (try norm_num) <;>
      (try linarith) <;>
      (try ring_nf at *) <;>
      (try norm_num at *) <;>
      (try linarith)
    rw [h₈₂]
    have h₈₃ : (x + a / x) ^ 2 / 4 ≥ a := by
      have h₈₄ : (x + a / x) ^ 2 ≥ 4 * a := h₇
      have h₈₅ : (x + a / x) ^ 2 / 4 ≥ a := by
        linarith
      exact h₈₅
    linarith
  
  have h₉ : (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    refine' ⟨h₃, h₈⟩
  
  exact h₉
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
