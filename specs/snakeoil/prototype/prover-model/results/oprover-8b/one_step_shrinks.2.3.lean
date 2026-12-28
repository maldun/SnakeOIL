import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := 
by
  have h₁ : x ≥ a / x := by
    have h₁₁ : x - a / x = (x * x - a) / x := by
      have h₁₂ : x ≠ 0 := by linarith
      field_simp [h₁₂]
      <;> ring
      <;> field_simp [h₁₂] at *
      <;> ring_nf at *
      <;> linarith
    have h₁₂ : (x * x - a) / x ≥ 0 := by
      have h₁₃ : x * x - a ≥ 0 := by linarith
      have h₁₄ : x > 0 := hx
      have h₁₅ : (x * x - a) / x ≥ 0 := by
        apply div_nonneg
        · linarith
        · linarith
      exact h₁₅
    have h₁₃ : x - a / x ≥ 0 := by linarith
    linarith
  
  have h₂ : (a / x) * (a / x) ≤ a := by
    have h₂₁ : a / x > 0 := by
      have h₂₂ : 0 < (a : ℚ) := by positivity
      have h₂₃ : 0 < (x : ℚ) := by positivity
      have h₂₄ : 0 < (a : ℚ) / (x : ℚ) := by
        apply div_pos
        · exact h₂₂
        · exact h₂₃
      simpa using h₂₄
    have h₂₂ : a / x ≤ x := by linarith
    have h₂₃ : (a / x) * (a / x) ≤ (a / x) * x := by
      have h₂₄ : 0 < a / x := h₂₁
      nlinarith
    have h₂₄ : (a / x) * x = a := by
      have h₂₅ : x ≠ 0 := by linarith
      field_simp [h₂₅] at *
      <;> ring_nf at *
      <;> nlinarith
    nlinarith
  
  have h₃ : (x + a / x) * (x + a / x) - 4 * a ≤ x * x - a := by
    have h₃₁ : (x + a / x) * (x + a / x) = x * x + 2 * a + (a / x) * (a / x) := by
      have h₃₂ : x ≠ 0 := by linarith
      have h₃₃ : (a / x) * x = a := by
        have h₃₄ : x ≠ 0 := by linarith
        field_simp [h₃₄] at *
        <;> ring_nf at *
        <;> nlinarith
      calc
        (x + a / x) * (x + a / x) = x * x + x * (a / x) + (a / x) * x + (a / x) * (a / x) := by ring
        _ = x * x + a + a + (a / x) * (a / x) := by
          have h₃₄ : x * (a / x) = a := by
            have h₃₅ : x ≠ 0 := by linarith
            field_simp [h₃₅] at *
            <;> ring_nf at *
            <;> nlinarith
          have h₃₅ : (a / x) * x = a := by
            have h₃₆ : x ≠ 0 := by linarith
            field_simp [h₃₆] at *
            <;> ring_nf at *
            <;> nlinarith
          simp [h₃₄, h₃₅]
          <;> ring_nf at *
          <;> linarith
        _ = x * x + 2 * a + (a / x) * (a / x) := by ring
    rw [h₃₁]
    nlinarith [h₂]
  
  have h₄ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₄₁ : ((x + a / x) / 2) * ((x + a / x) / 2) - a = ((x + a / x) * (x + a / x) - 4 * a) / 4 := by
      ring_nf
      <;>
      (try
        {
          field_simp [hx.ne'] at *
          <;>
          ring_nf at *
          <;>
          nlinarith
        }) <;>
      (try
        {
          nlinarith
        }) <;>
      (try
        {
          linarith
        })
    rw [h₄₁]
    have h₄₂ : ((x + a / x) * (x + a / x) - 4 * a) / 4 ≤ (x * x - a) / 4 := by
      have h₄₃ : (x + a / x) * (x + a / x) - 4 * a ≤ x * x - a := h₃
      linarith
    linarith
  
  exact h₄
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
