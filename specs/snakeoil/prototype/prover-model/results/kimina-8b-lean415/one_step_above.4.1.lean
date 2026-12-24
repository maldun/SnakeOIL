import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  constructor
  · -- Prove that (x + a / x) / 2 > 0
    have h1 : x + a / x > 0 := by
      have h2 : a / x > 0 := by
        apply div_pos
        linarith
        linarith
      linarith
    linarith
  · -- Prove that ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a
    have h3 : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
      ring_nf
    rw [h3]
    have h4 : (x + a / x) ^ 2 ≥ 4 * a := by
      have h5 : (x + a / x) ^ 2 = x^2 + 2 * a + (a / x) ^ 2 := by
        field_simp
        <;> ring
      have h6 : x^2 + 2 * a + (a / x) ^ 2 ≥ 4 * a := by
        have h7 : x^2 + 2 * a + (a / x) ^ 2 - 4 * a ≥ 0 := by
          have h8 : x^2 + 2 * a + (a / x) ^ 2 - 4 * a = (x - a / x) ^ 2 := by
            field_simp
            <;> ring
          rw [h8]
          positivity
        linarith
      linarith [h5, h6]
    have h7 : (x + a / x) ^ 2 / 4 ≥ a := by
      have h8 : (x + a / x) ^ 2 ≥ 4 * a := h4
      have h9 : (x + a / x) ^ 2 / 4 ≥ a := by
        have h10 : (x + a / x) ^ 2 ≥ 4 * a := h4
        have h11 : (x + a / x) ^ 2 / 4 ≥ (4 * a) / 4 := by
          apply (div_le_div_right (by norm_num)).mpr
          linarith
        have h12 : (4 * a) / 4 = a := by
          ring_nf
        linarith [h11, h12]
      linarith
    linarith
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
