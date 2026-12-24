import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma sq_avg (a x : ℚ) (hx : x ≠ 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) = (x * x + 2 * a + a * (a / x) / x) / 4 := by
  field_simp [hx]
  ring

lemma one_step_shrinks_core (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  simp [sq_avg a x hx0]
  have : (x * x + 2 * a + a * (a / x) / x) - 4 * a ≤ x * x - a := by
    have h1 : a / x ≤ x := by
      have : a ≤ x * x := h
      simpa [div_le_iff (show x > 0 from hx), mul_assoc] using this
    have h2 : a * (a / x) ≤ a * x := mul_le_mul_of_nonneg_left h1 (le_of_lt ha)
    have h3 : a * (a / x) / x ≤ a := by
      -- (a * (a / x)) / x = a * (a / x) * x⁻¹ = a * (a / x / x) = a * (a / x^2)
      -- Use the fact that a * x ≤ a * x * x = a * x^2 since x ≥ 1 is NOT known.
      -- Instead, use h2 directly:
      -- a * (a / x) / x ≤ a * x / x = a
      simpa [div_eq_mul_inv, mul_assoc] using (mul_le_mul_of_nonneg_left h2 (le_of_lt hx))
    linarith
  -- Convert the scaled inequality back
  -- (x*x + 2*a + a*(a/x)/x)/4 - a ≤ (x*x - a)/4
  -- is equivalent to: (x*x + 2*a + a*(a/x)/x) - 4*a ≤ x*x - a
  -- Multiply by 4 and simplify
  have h4 : 4 * ((x * x + 2 * a + a * (a / x) / x) / 4 - a) ≤ 4 * ((x * x - a) / 4) := by
    exact mul_le_mul_of_nonneg_left this (by norm_num : (0:ℚ) ≤ 4)
  -- Now simplify both sides of h4
  simpa [mul_add, mul_assoc, div_eq_mul_inv] using h4

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  exact one_step_shrinks_core a x ha hx h
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
