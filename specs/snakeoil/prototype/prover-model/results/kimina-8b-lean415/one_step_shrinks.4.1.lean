import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx2_pos : x ^ 2 > 0 := by nlinarith [hx]
  have h1 : ((x + a / x) / 2) * ((x + a / x) / 2) - a = ((x ^ 2 - a) / (2 * x)) ^ 2 := by
    field_simp
    <;> ring_nf <;> field_simp
    <;> nlinarith [h]
  rw [h1]
  have h2 : ((x ^ 2 - a) / (2 * x)) ^ 2 ≤ (x * x - a) / 4 := by
    have h3 : 0 < (2 * x) ^ 2 := by
      nlinarith [hx2_pos]
    have h4 : (x ^ 2 - a) ^ 2 ≤ x ^ 2 * (x ^ 2 - a) := by
      nlinarith [sq_nonneg (x ^ 2 - a), h, mul_pos ha hx2_pos]
    have h5 : ((x ^ 2 - a) / (2 * x)) ^ 2 ≤ (x * x - a) / 4 := by
      have pos1 : (0 : ℚ) < 4 := by norm_num
      have pos2 : (0 : ℚ) < (2 * x) ^ 2 := by nlinarith [hx2_pos]
      have h6 : ((x ^ 2 - a) / (2 * x)) ^ 2 = ((x ^ 2 - a) ^ 2) / ((2 * x) ^ 2) := by
        field_simp
        <;> ring_nf <;> field_simp
      rw [h6]
      apply (div_le_div_iff (by positivity) (by positivity)).mpr
      nlinarith [h4, mul_pos ha hx2_pos, sq_nonneg (x ^ 2 - a)]
    linarith [h5]
  linarith [h2]
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
