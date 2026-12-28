import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_avg_pos (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 := by
  have h : x + a / x > 0 := by
    have hx_inv : (0 : ℚ) < 1 / x := by
      simpa [div_eq_mul_inv] using (inv_pos.mpr hx)
    have ha_div : (0 : ℚ) < a / x := by
      simpa [div_eq_mul_inv] using (mul_pos ha hx_inv)
    exact add_pos hx ha_div
  simpa [div_eq_mul_inv] using (mul_pos h (by decide : (0 : ℚ) < 2))


lemma one_step_avg_sq_ge (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx_inv : (0 : ℚ) < 1 / x := by
    simpa [div_eq_mul_inv] using (inv_pos.mpr hx)
  have ha_div : (0 : ℚ) < a / x := by
    simpa [div_eq_mul_inv] using (mul_pos ha hx_inv)

  -- Use the inequality (x + a/x)^2 / 4 >= a, equivalent to x^2 + 2a + a^2/x^2 >= 4a
  have h1 : (x + a / x) ^ 2 ≥ 4 * a := by
    have : (x + a / x) ^ 2 = x ^ 2 + 2 * x * (a / x) + (a / x) ^ 2 := by
      ring
    -- Simplify the middle term: x * (a/x) = a
    have hmid : 2 * x * (a / x) = 2 * a := by
      simp [mul_assoc, mul_left_comm, mul_comm]
    -- Now show x^2 + 2a + a^2/x^2 >= 4a
    -- i.e. x^2 + a^2/x^2 >= 2a, which is (x - a/x)^2 >= 0
    have h2 : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := by
      have : (x - a / x) ^ 2 ≥ 0 := by
        have : (0 : ℚ) ≤ (x - a / x) ^ 2 := by
          exact sq_nonneg (x - a / x)
        simpa using this
      -- (x - a/x)^2 = x^2 - 2a + a^2/x^2
      have : (x - a / x) ^ 2 = x ^ 2 - 2 * a + (a / x) ^ 2 := by
        ring
      -- Rearrange
      have : x ^ 2 + (a / x) ^ 2 - 2 * a ≥ 0 := by
        simpa [this] using this
      linarith
    -- Combine
    calc
      (x + a / x) ^ 2
          = x ^ 2 + 2 * x * (a / x) + (a / x) ^ 2 := by simp [this]
      _   = x ^ 2 + (2 * a) + (a / x) ^ 2 := by simp [hmid]
      _   ≥ (2 * a) + (2 * a) := by
            gcongr
            exact h2
      _   = 4 * a := by ring

  -- Divide by 4 (which is positive) on both sides
  -- (x + a/x)^2 / 4 >= a  <-> ((x + a/x)/2)^2 >= a
  have hpos : (0 : ℚ) < 4 := by decide
  have := (div_le_div_of_nonneg_right h1 (le_of_lt hpos))
  -- Simplify (x + a/x)^2 / 4
  have : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
    ring_nf
    field_simp [show (2 : ℚ) ≠ 0 by decide]
  -- Note: `pow_two` and `div_eq_mul_inv` are used by `ring_nf`/`field_simp`
  -- The result is exactly what we want
  simpa [pow_two, this, div_eq_mul_inv] using this

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  refine ⟨one_step_avg_pos a x ha hx, one_step_avg_sq_ge a x ha hx⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
