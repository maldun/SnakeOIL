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

  have h2 : x ^ 2 + (a / x) ^ 2 ≥ 2 * a := by
    have hsq : (x - a / x) ^ 2 ≥ 0 := by
      have : (0 : ℚ) ≤ (x - a / x) ^ 2 := by
        exact sq_nonneg (x - a / x)
      simpa using this
    have hsq_exp : (x - a / x) ^ 2 = x ^ 2 - 2 * a + (a / x) ^ 2 := by
      ring
    linarith

  have h1 : (x + a / x) ^ 2 ≥ 4 * a := by
    calc
      (x + a / x) ^ 2
          = x ^ 2 + 2 * x * (a / x) + (a / x) ^ 2 := by ring
      _   = x ^ 2 + (2 * a) + (a / x) ^ 2 := by ring
      _   ≥ (2 * a) + (2 * a) := by
            gcongr
            exact h2
      _   = 4 * a := by ring

  have hpos : (0 : ℚ) < 4 := by decide
  have h_div := (div_le_div_of_nonneg_right h1 (le_of_lt hpos))
  have h_sq : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by
    ring_nf
    field_simp [show (2 : ℚ) ≠ 0 by decide]
  -- h_div : (x + a / x) ^ 2 / 4 ≥ a
  -- h_sq : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4
  -- Goal: ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a
  simpa [h_sq] using h_div

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  exact ⟨one_step_avg_pos a x ha hx, one_step_avg_sq_ge a x ha hx⟩
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
