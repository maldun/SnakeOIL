import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have h_main : ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
    have h₁ : 0 < x * x := by nlinarith
    have h₂ : 0 < x := by linarith
    have h₃ : 0 < a := by linarith
    have h₄ : 0 < x * x := by nlinarith
    have h₅ : 0 < x * x * x := by positivity
    -- Simplify the expression using field operations and ring operations
    have h₆ : ((x + a / x) / 2) * ((x + a / x) / 2) - a = (x * x + 2 * a + a ^ 2 / x ^ 2) / 4 - a := by
      field_simp [h₂.ne', h₄.ne']
      <;> ring_nf
      <;> field_simp [h₂.ne', h₄.ne']
      <;> ring_nf
      <;> nlinarith
    rw [h₆]
    -- Use the division inequality to compare the two sides
    have h₇ : (x * x + 2 * a + a ^ 2 / x ^ 2) / 4 - a ≤ (x * x - a) / 4 := by
      have h₇₁ : 0 < x ^ 2 := by positivity
      have h₇₂ : 0 < a ^ 2 := by positivity
      have h₇₃ : 0 < x ^ 2 * a := by positivity
      field_simp [h₂.ne', h₄.ne']
      rw [div_le_div_iff (by positivity) (by positivity)]
      -- Use nlinarith to prove the inequality
      nlinarith [sq_nonneg (x ^ 2 - a), sq_nonneg (x ^ 2 - 2 * a),
        sq_nonneg (a - x ^ 2), mul_nonneg ha.le (sq_nonneg (x - 1)),
        mul_nonneg ha.le (sq_nonneg (x * x - a)),
        mul_nonneg ha.le (sq_nonneg (x * x - 2 * a)),
        mul_nonneg (sq_nonneg x) ha.le,
        mul_nonneg (sq_nonneg (x - 1)) ha.le,
        mul_nonneg (sq_nonneg (x * x - a)) ha.le,
        mul_nonneg (sq_nonneg (x * x - 2 * a)) ha.le]
    linarith
  exact h_main
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
