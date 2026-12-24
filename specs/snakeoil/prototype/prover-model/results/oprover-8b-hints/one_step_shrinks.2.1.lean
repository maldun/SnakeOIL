import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := 
by
  have h₁ : x ≥ a / x := by
    have h₁₁ : x * x ≥ a := h
    have h₁₂ : x > 0 := hx
    have h₁₃ : a / x ≤ x := by
      have h₁₄ : a ≤ x * x := by linarith
      have h₁₅ : a / x ≤ x := by
        rw [div_le_iff (by positivity)]
        nlinarith
      exact h₁₅
    linarith
  
  have h₂ : (a / x) * (a / x) ≤ a := by
    have h₂₁ : a / x > 0 := by
      apply div_pos
      · exact ha
      · exact hx
    have h₂₂ : x ≥ a / x := h₁
    have h₂₃ : (a / x) * (a / x) ≤ a := by
      have h₂₄ : (a / x) * x = a := by
        field_simp [hx.ne']
        <;> ring
        <;> linarith
      have h₂₅ : (a / x) * (a / x) ≤ (a / x) * x := by
        have h₂₅₁ : a / x ≤ x := by linarith
        have h₂₅₂ : 0 < a / x := by positivity
        nlinarith
      have h₂₆ : (a / x) * x = a := by
        field_simp [hx.ne']
        <;> ring
        <;> linarith
      linarith
    exact h₂₃
  
  have h₃ : (x + a / x) * (x + a / x) - 4 * a ≤ x * x - a := by
    have h₃₁ : (x + a / x) * (x + a / x) - 4 * a = x * x + 2 * (a / x) * x + (a / x) * (a / x) - 4 * a := by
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
        })
      <;>
      (try
        {
          linarith
        })
    rw [h₃₁]
    have h₃₂ : x * x + 2 * (a / x) * x + (a / x) * (a / x) - 4 * a ≤ x * x - a := by
      have h₃₃ : 2 * (a / x) * x = 2 * a := by
        have h₃₄ : (a / x) * x = a := by
          field_simp [hx.ne']
          <;> ring
          <;> linarith
        calc
          2 * (a / x) * x = 2 * ((a / x) * x) := by ring
          _ = 2 * a := by
            rw [h₃₄]
            <;> ring
      have h₃₄ : (a / x) * (a / x) ≤ a := h₂
      nlinarith
    linarith
  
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
