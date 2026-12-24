import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by

  have h1 : x ≠ 0 := by linarith
  have h2 : x * x - a ≥ 0 := by linarith

  have h3 : ((x + a / x) / 2) * ((x + a / x) / 2) - a = ((x - a / x) ^ 2) / 4 := by
    field_simp [h1]
    <;> ring

  rw [h3]

  have h4 : (x - a / x) ^ 2 ≤ x * x - a := by
    have h5 : (x - a / x) ^ 2 = x * x - 2 * a + a ^ 2 / (x * x) := by
      field_simp [h1]
      <;> ring

    rw [h5]

    have h6 : a ^ 2 ≤ a * (x * x) := by
      nlinarith [h, mul_pos ha (show (0 : ℚ) < x by linarith)]

    have h7 : a ^ 2 / (x * x) ≤ a := by
      apply (div_le_iff₀ (by positivity)).mpr
      nlinarith [h, mul_pos ha (show (0 : ℚ) < x by linarith)]

    have h8 : x * x - 2 * a + a ^ 2 / (x * x) ≤ x * x - a := by
      have h9 : a ^ 2 / (x * x) ≤ a := h7
      linarith

    linarith

  have h4' : ((x - a / x) ^ 2) / 4 ≤ (x * x - a) / 4 := by
    apply (div_le_div_right (by positivity)).mpr
    nlinarith [h4]

  linarith [h4']
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
