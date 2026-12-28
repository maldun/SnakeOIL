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
  
  have h₂ : (a / x) > 0 := by
    have h₂₁ : a > 0 := ha
    have h₂₂ : x > 0 := hx
    have h₂₃ : a / x > 0 := by
      apply div_pos
      · linarith
      · linarith
    exact h₂₃
  
  have h₃ : (a / x) ^ 2 ≤ a := by
    have h₃₁ : a / x ≤ x := by linarith
    have h₃₂ : (a / x) > 0 := h₂
    have h₃₃ : (a / x) * (a / x) ≤ (a / x) * x := by
      nlinarith
    have h₃₄ : (a / x) * x = a := by
      field_simp [hx.ne']
      <;> ring
      <;> linarith
    nlinarith
  
  have h₄ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₄₁ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
      have h₄₂ : ((x + a / x) / 2) * ((x + a / x) / 2) - a = ((x + a / x) ^ 2) / 4 - a := by
        ring_nf
        <;> field_simp [hx.ne']
        <;> ring_nf
      rw [h₄₂]
      have h₄₃ : ((x + a / x) ^ 2) / 4 - a ≤ (x * x - a) / 4 := by
        have h₄₄ : (x + a / x) ^ 2 = x ^ 2 + 2 * a + (a / x) ^ 2 := by
          have h₄₅ : (x + a / x) ^ 2 = x ^ 2 + 2 * x * (a / x) + (a / x) ^ 2 := by ring
          have h₄₆ : x * (a / x) = a := by
            field_simp [hx.ne']
            <;> ring
            <;> linarith
          have h₄₇ : 2 * x * (a / x) = 2 * a := by
            have h₄₈ : x * (a / x) = a := by
              field_simp [hx.ne']
              <;> ring
              <;> linarith
            calc
              2 * x * (a / x) = 2 * (x * (a / x)) := by ring
              _ = 2 * a := by rw [h₄₈]
              _ = 2 * a := by ring
          rw [h₄₅, h₄₇]
          <;> ring
        rw [h₄₄]
        have h₄₅ : (x ^ 2 + 2 * a + (a / x) ^ 2) / 4 - a ≤ (x * x - a) / 4 := by
          have h₄₆ : (a / x) ^ 2 ≤ a := h₃
          have h₄₇ : (x ^ 2 + 2 * a + (a / x) ^ 2) / 4 - a = (x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a) / 4 := by
            ring_nf
            <;> field_simp [hx.ne']
            <;> ring_nf
          rw [h₄₇]
          have h₄₈ : (x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a) / 4 ≤ (x * x - a) / 4 := by
            have h₄₉ : x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a ≤ x * x - a := by
              nlinarith [h₄₆]
            have h₅₀ : (x ^ 2 + 2 * a + (a / x) ^ 2 - 4 * a) / 4 ≤ (x * x - a) / 4 := by
              linarith
            exact h₅₀
          linarith
        linarith
      linarith
    exact h₄₁
  
  exact h₄
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
