import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := 
by
  have h1 : (x + a / x) / 2 > 0 := by
    have h1₁ : x + a / x > 0 := by
      have h1₂ : a / x > 0 := by
        apply div_pos ha hx
      linarith
    have h1₃ : (x + a / x) / 2 > 0 := by
      have h1₄ : (2 : ℚ) > 0 := by norm_num
      have h1₅ : (x + a / x) > 0 := h1₁
      have h1₆ : (x + a / x) / 2 > 0 := by
        have h1₇ : (x + a / x) / 2 > 0 := by
          linarith
        exact h1₇
      exact h1₆
    exact h1₃
  
  have h2 : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
    have h2₁ : (x - a / x) ^ 2 ≥ 0 := by
      nlinarith
    have h2₂ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := by
      have h2₃ : (x - a / x) ^ 2 ≥ 0 := h2₁
      have h2₄ : (x - a / x) ^ 2 = x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 := by
        ring_nf
        <;> field_simp [hx.ne']
        <;> ring_nf
      rw [h2₄] at h2₃
      have h2₅ : x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 ≥ 0 := h2₃
      have h2₆ : x * (a / x) = a := by
        field_simp [hx.ne']
        <;> ring_nf
        <;> linarith
      have h2₇ : x ^ 2 - 2 * (x * (a / x)) + (a / x) ^ 2 ≥ 0 := h2₅
      have h2₈ : x ^ 2 - 2 * a + (a / x) ^ 2 ≥ 0 := by
        rw [h2₆] at h2₇
        linarith
      linarith
    have h2₃ : (x + a / x) ^ 2 ≥ 4 * a := by
      have h2₄ : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := h2₂
      have h2₅ : (x + a / x) ^ 2 = x ^ 2 + 2 * (x * (a / x)) + (a / x) ^ 2 := by
        ring_nf
        <;> field_simp [hx.ne']
        <;> ring_nf
      rw [h2₅]
      have h2₆ : x * (a / x) = a := by
        field_simp [hx.ne']
        <;> ring_nf
        <;> linarith
      nlinarith
    have h2₄ : ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
      have h2₅ : (x + a / x) ^ 2 ≥ 4 * a := h2₃
      have h2₆ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
        ring_nf
        <;> field_simp
        <;> ring_nf
      rw [h2₆]
      have h2₇ : (x + a / x) ^ 2 / 4 ≥ a := by
        have h2₈ : (x + a / x) ^ 2 ≥ 4 * a := h2₃
        have h2₉ : (x + a / x) ^ 2 / 4 ≥ a := by
          linarith
        exact h2₉
      linarith
    exact h2₄
  
  exact ⟨h1, h2⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
