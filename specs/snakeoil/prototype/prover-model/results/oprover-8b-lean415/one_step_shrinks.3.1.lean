import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := 
by
  have h₁ : a * x * x ≥ a * a := by
    have h₂ : x * x ≥ a := h
    have h₃ : a * (x * x) ≥ a * a := by
      have h₄ : 0 < a := ha
      nlinarith
    have h₅ : a * x * x = a * (x * x) := by ring
    linarith
  
  have h₂ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₃ : 0 < x := hx
    have h₄ : 0 < x * x := by positivity
    have h₅ : 0 < x ^ 2 := by positivity
    have h₆ : 0 < 4 * x ^ 2 := by positivity
    have h₇ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
      have h₈ : 4 * x ^ 2 * (((x + a / x) / 2) * ((x + a / x) / 2) - a) ≤ 4 * x ^ 2 * ((x * x - a) / 4) := by
        have h₉ : 4 * x ^ 2 * (((x + a / x) / 2) * ((x + a / x) / 2) - a) = (x ^ 2 + 2 * a + a ^ 2 / x ^ 2) * x ^ 2 - 4 * a * x ^ 2 := by
          field_simp [h₃.ne', pow_ne_zero]
          <;> ring_nf
          <;> field_simp [h₃.ne', pow_ne_zero]
          <;> ring_nf
          <;> nlinarith
        have h₁₀ : 4 * x ^ 2 * ((x * x - a) / 4) = x ^ 2 * (x * x - a) := by
          ring_nf
          <;> field_simp [h₃.ne', pow_ne_zero]
          <;> ring_nf
          <;> nlinarith
        rw [h₉, h₁₀]
        have h₁₁ : (x ^ 2 + 2 * a + a ^ 2 / x ^ 2) * x ^ 2 - 4 * a * x ^ 2 ≤ x ^ 2 * (x * x - a) := by
          have h₁₂ : (x ^ 2 + 2 * a + a ^ 2 / x ^ 2) * x ^ 2 = x ^ 4 + 2 * a * x ^ 2 + a ^ 2 := by
            field_simp [h₃.ne', pow_ne_zero]
            <;> ring_nf
            <;> field_simp [h₃.ne', pow_ne_zero]
            <;> nlinarith
          rw [h₁₂]
          have h₁₃ : x ^ 4 + 2 * a * x ^ 2 + a ^ 2 - 4 * a * x ^ 2 ≤ x ^ 2 * (x * x - a) := by
            have h₁₄ : x ^ 2 * (x * x - a) = x ^ 4 - a * x ^ 2 := by ring
            rw [h₁₄]
            nlinarith [h₁]
          linarith
        linarith
      have h₉ : 4 * x ^ 2 > 0 := by positivity
      have h₁₀ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
        have h₁₁ : 4 * x ^ 2 * (((x + a / x) / 2) * ((x + a / x) / 2) - a) ≤ 4 * x ^ 2 * ((x * x - a) / 4) := h₈
        have h₁₂ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
          have h₁₃ : 4 * x ^ 2 > 0 := by positivity
          nlinarith
        exact h₁₂
      exact h₁₀
    exact h₇
  
  exact h₂
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
