import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := 
by
  have h₁ : a * x * x ≥ a * a := by
    have h₁₁ : x * x ≥ a := h
    have h₁₂ : a * (x * x) ≥ a * a := by
      nlinarith
    have h₁₃ : a * x * x = a * (x * x) := by ring
    linarith
  
  have h₂ : (a / x) * (a / x) ≤ a := by
    have h₂₁ : 0 < x := hx
    have h₂₂ : 0 < x * x := by positivity
    have h₂₃ : 0 < a := ha
    have h₂₄ : 0 < a * x * x := by positivity
    have h₂₅ : (a / x) * (a / x) = (a * a) / (x * x) := by
      field_simp [h₂₁.ne']
      <;> ring_nf
      <;> field_simp [h₂₁.ne']
      <;> ring_nf
    rw [h₂₅]
    have h₂₆ : (a * a : ℚ) / (x * x) ≤ a := by
      have h₂₇ : (a * a : ℚ) ≤ a * (x * x) := by
        nlinarith
      have h₂₈ : 0 < (x * x : ℚ) := by positivity
      have h₂₉ : (a * a : ℚ) / (x * x) ≤ a := by
        have h₃₀ : (a * a : ℚ) / (x * x) ≤ a := by
          calc
            (a * a : ℚ) / (x * x) ≤ (a * (x * x)) / (x * x) := by
              gcongr <;> nlinarith
            _ = a := by
              have h₃₁ : (x * x : ℚ) ≠ 0 := by positivity
              field_simp [h₃₁]
              <;> ring_nf
              <;> field_simp [h₃₁]
              <;> linarith
        exact h₃₀
      exact h₂₉
    exact h₂₆
  
  have h₃ : (x + a / x) * (x + a / x) ≤ x * x + 3 * a := by
    have h₃₁ : (x + a / x) * (x + a / x) = x * x + 2 * a + (a / x) * (a / x) := by
      have h₃₂ : x ≠ 0 := by linarith
      field_simp [h₃₂]
      <;> ring_nf
      <;> field_simp [h₃₂]
      <;> ring_nf
      <;> linarith
    rw [h₃₁]
    nlinarith [h₂]
  
  have h₄ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₄₁ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) * (x + a / x) / 4 := by
      ring_nf
      <;>
      (try norm_num) <;>
      (try linarith)
    rw [h₄₁]
    have h₄₂ : (x + a / x) * (x + a / x) / 4 - a ≤ (x * x - a) / 4 := by
      have h₄₃ : (x + a / x) * (x + a / x) ≤ x * x + 3 * a := h₃
      have h₄₄ : (x + a / x) * (x + a / x) / 4 ≤ (x * x + 3 * a) / 4 := by
        linarith
      have h₄₅ : (x * x + 3 * a) / 4 - a = (x * x - a) / 4 := by
        ring_nf
        <;>
        (try norm_num) <;>
        (try linarith)
      linarith
    linarith
  
  exact h₄
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
