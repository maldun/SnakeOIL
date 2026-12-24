import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have h₁ : (x + a / x) * (x + a / x) = x * x + 2 * a + a * a / (x * x) := by
    have h₁₁ : x ≠ 0 := by linarith
    have h₁₂ : x * x ≠ 0 := by positivity
    have h₁₃ : a / x = a / x := rfl
    have h₁₄ : (x + a / x) * (x + a / x) = x * x + 2 * a + a * a / (x * x) := by
      calc
        (x + a / x) * (x + a / x) = x * x + x * (a / x) + (a / x) * x + (a / x) * (a / x) := by
          ring
        _ = x * x + a + a + a * a / (x * x) := by
          field_simp [h₁₁, h₁₂]
          <;> ring
          <;> field_simp [h₁₁, h₁₂]
          <;> ring
        _ = x * x + 2 * a + a * a / (x * x) := by ring
    exact h₁₄
  
  have h₂ : a * a / (x * x) ≤ a := by
    have h₂₁ : 0 < x * x := by positivity
    have h₂₂ : a * a / (x * x) ≤ a := by
      rw [div_le_iff (by positivity)]
      have h₂₃ : a * a ≤ a * (x * x) := by
        nlinarith
      nlinarith
    exact h₂₂
  
  have h₃ : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₃₁ : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) * (x + a / x) / 4 := by
      ring
    rw [h₃₁]
    have h₃₂ : (x + a / x) * (x + a / x) / 4 - a ≤ (x * x - a) / 4 := by
      have h₃₃ : (x + a / x) * (x + a / x) = x * x + 2 * a + a * a / (x * x) := h₁
      rw [h₃₃]
      have h₃₄ : (x * x + 2 * a + a * a / (x * x)) / 4 - a ≤ (x * x - a) / 4 := by
        have h₃₅ : a * a / (x * x) ≤ a := h₂
        have h₃₆ : (x * x + 2 * a + a * a / (x * x)) / 4 - a ≤ (x * x - a) / 4 := by
          nlinarith
        exact h₃₆
      exact h₃₄
    exact h₃₂
  
  exact h₃
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
