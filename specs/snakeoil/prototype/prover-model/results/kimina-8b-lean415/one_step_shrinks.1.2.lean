import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx2_pos : x ^ 2 > 0 := by
    nlinarith [sq_pos_of_pos hx]
  have h1 : ((x + a / x) / 2) * ((x + a / x) / 2) - a = (x^2 - 2 * a + a^2 / (x^2)) / 4 := by
    field_simp
    <;> ring
    all_goals nlinarith [hx2_pos]
  have h2 : (x^2 - 2 * a + a^2 / (x^2)) / 4 ≤ (x * x - a) / 4 := by
    have h3 : x^2 - 2 * a + a^2 / (x^2) ≤ x^2 - a := by
      have h4 : a ^ 2 / (x ^ 2) - a ≤ 0 := by
        have h5 : a ^ 2 / (x ^ 2) - a = (a ^ 2 - a * x^2) / (x ^ 2) := by
          field_simp
          <;> ring
          all_goals nlinarith
        rw [h5]
        apply div_nonpos_of_nonpos_of_nonneg
        · -- Show that the numerator is non-positive
          nlinarith [sq_nonneg (x^2 - a), sq_nonneg (x * x - a), sq_nonneg (x * a), 
            mul_pos ha hx, sq_nonneg (x^2), sq_nonneg (a^2)]
        · -- Show that the denominator is non-negative
          nlinarith [sq_nonneg x]
      linarith
    linarith
  linarith [h1, h2]
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
