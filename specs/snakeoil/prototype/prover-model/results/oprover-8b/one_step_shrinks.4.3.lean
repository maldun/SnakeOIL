import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := 
by
  have h₁ : a / x ≤ x := by
    by_contra h₁
    have h₂ : a / x > x := by linarith
    have h₃ : a > x * x := by
      have h₄ : 0 < x := hx
      have h₅ : a / x > x := h₂
      have h₆ : a / x * x > x * x := by
        nlinarith
      have h₇ : a / x * x = a := by
        field_simp [hx.ne']
        <;> ring
        <;> linarith
      linarith
    have h₄ : x * x ≥ a := h
    linarith
  
  have h₂ : a / x > 0 := by
    have h₂₁ : 0 < a := ha
    have h₂₂ : 0 < x := hx
    have h₂₃ : 0 < a / x := by
      have h₂₄ : 0 < a := ha
      have h₂₅ : 0 < x := hx
      have h₂₆ : 0 < a / x := by positivity
      exact h₂₆
    linarith
  
  have h₃ : (a / x) ^ 2 ≤ a := by
    have h₃₁ : a / x ≤ x := h₁
    have h₃₂ : 0 < a / x := h₂
    have h₃₃ : (a / x) * (a / x) ≤ (a / x) * x := by
      nlinarith
    have h₃₄ : (a / x) * x = a := by
      field_simp [hx.ne']
      <;> ring
      <;> linarith
    nlinarith
  
  have h₄ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₄₁ : ((x + a / x) / 2) * ((x + a / x) / 2) - a = ((x + a / x) ^ 2) / 4 - a := by
      ring_nf
      <;> field_simp [hx.ne']
      <;> ring_nf
    rw [h₄₁]
    have h₄₂ : ((x + a / x) ^ 2) / 4 - a ≤ (x * x - a) / 4 := by
      have h₄₃ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := by
        have h₄₄ : (x + a / x) ^ 2 = x ^ 2 + 2 * x * (a / x) + (a / x) ^ 2 := by ring
        have h₄₅ : x * (a / x) = a := by
          field_simp [hx.ne']
          <;> ring
          <;> linarith
        have h₄₆ : 2 * x * (a / x) = 2 * a := by
          have h₄₇ : x * (a / x) = a := by
            field_simp [hx.ne']
            <;> ring
            <;> linarith
          calc
            2 * x * (a / x) = 2 * (x * (a / x)) := by ring
            _ = 2 * a := by rw [h₄₇]
            _ = 2 * a := by ring
        rw [h₄₄]
        have h₄₈ : 2 * x * (a / x) = 2 * a := h₄₆
        nlinarith
      rw [h₄₃]
      have h₄₉ : (x ^ 2 + 2 * a + (a / x) ^ 2) / 4 - a ≤ (x * x - a) / 4 := by
        have h₄₁₀ : (a / x) ^ 2 ≤ a := h₃
        have h₄₁₁ : (x ^ 2 + 2 * a + (a / x) ^ 2) / 4 - a = (x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a) / 4 := by
          ring_nf
          <;> field_simp [hx.ne']
          <;> ring_nf
        rw [h₄₁₁]
        have h₄₁₂ : (x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a) / 4 ≤ (x * x - a) / 4 := by
          have h₄₁₃ : x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a ≤ x * x - a := by
            nlinarith [h₄₁₀]
          have h₄₁₄ : (x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a) / 4 ≤ (x * x - a) / 4 := by
            linarith
          exact h₄₁₄
        linarith
      linarith
    linarith
  
  exact h₄
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
