import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := 
by
  have h1 : (x + a / x) / 2 > 0 := by
    have h1₁ : a / x > 0 := by
      apply div_pos ha hx
    have h1₂ : x + a / x > 0 := by linarith
    have h1₃ : (x + a / x) / 2 > 0 := by linarith
    exact h1₃
  
  have h2 : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h2₁ : (x - a / x) ^ 2 ≥ 0 := by
      nlinarith [sq_nonneg (x - a / x)]
    have h2₂ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := by
      have h2₂₁ : (x - a / x) ^ 2 = x ^ 2 - 2 * a + (a / x) ^ 2 := by
        have h2₂₂ : x ≠ 0 := by linarith
        have h2₂₃ : (x - a / x) ^ 2 = x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 := by
          ring_nf
          <;> field_simp [h2₂₂]
          <;> ring_nf
        have h2₂₄ : x * (a / x) = a := by
          have h2₂₅ : x ≠ 0 := by linarith
          field_simp [h2₂₅]
          <;> ring_nf
          <;> linarith
        rw [h2₂₃, h2₂₄]
        <;> ring_nf
      have h2₂₂ : (x - a / x) ^ 2 ≥ 0 := h2₁
      linarith
    have h2₃ : (x + a / x) ^ 2 ≥ 4 * a := by
      have h2₃₁ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := h2₂
      have h2₃₂ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := by
        have h2₃₃ : x ≠ 0 := by linarith
        have h2₃₄ : (x + a / x) ^ 2 = x ^ 2 + 2 * (x * (a / x)) + (a / x) ^ 2 := by
          ring_nf
          <;> field_simp [h2₃₃]
          <;> ring_nf
        have h2₃₅ : x * (a / x) = a := by
          have h2₃₆ : x ≠ 0 := by linarith
          field_simp [h2₃₆]
          <;> ring_nf
          <;> linarith
        rw [h2₃₄, h2₃₅]
        <;> ring_nf
        <;> linarith
      nlinarith
    have h2₄ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
      have h2₄₁ : (x + a / x) ^ 2 ≥ 4 * a := h2₃
      have h2₄₂ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
        ring_nf
        <;> field_simp
        <;> ring_nf
      rw [h2₄₂]
      have h2₄₃ : (x + a / x) ^ 2 / 4 ≥ a := by
        have h2₄₄ : (x + a / x) ^ 2 ≥ 4 * a := h2₃
        have h2₄₅ : (x + a / x) ^ 2 / 4 ≥ (4 * a) / 4 := by
          have h2₄₆ : (x + a / x) ^ 2 ≥ 4 * a := h2₃
          have h2₄₇ : (x + a / x) ^ 2 / 4 ≥ (4 * a) / 4 := by
            linarith
          linarith
        have h2₄₈ : (4 * a) / 4 = a := by
          ring_nf
          <;> linarith
        linarith
      linarith
    exact h2₄
  
  exact ⟨h1, h2⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
