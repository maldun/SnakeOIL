import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · -- Prove (x + a / x) / 2 > 0
    have h1 : x + a / x > 0 := by
      have h2 : a / x > 0 := by
        apply div_pos
        exact ha
        exact hx
      have h3 : x > 0 := hx
      linarith
    linarith
  · -- Prove ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a
    have h1 : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring_nf
    rw [h1]
    have h2 : (x + a / x) ^ 2 ≥ 4 * a := by
      have h3 : (x + a / x) ^ 2 = x^2 + 2 * a + (a / x) ^ 2 := by
        field_simp
        <;> ring
      rw [h3]
      have h4 : (x - a / x) ^ 2 ≥ 0 := by
        apply sq_nonneg
      have h5 : x^2 + 2 * a + (a / x) ^ 2 - 4 * a ≥ 0 := by
        have h6 : x^2 + 2 * a + (a / x) ^ 2 - 4 * a = (x - a / x) ^ 2 := by
          field_simp
          <;> ring
        rw [h6]
        linarith [h4]
      linarith
    have h3 : (x + a / x) ^ 2 / 4 ≥ a := by
      linarith
    linarith
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
