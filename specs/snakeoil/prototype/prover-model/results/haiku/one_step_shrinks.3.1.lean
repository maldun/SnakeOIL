import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  obtain ⟨t, ht_def⟩ : ∃ t, t = a / x := ⟨_, rfl⟩
  have htx : t * x = a := by
    rw [ht_def]
    field_simp
  have htpos : 0 < t := by
    rw [ht_def]
    exact div_pos ha hx
  have htle : t ≤ x := by
    rw [ht_def, div_le_iff₀ hx]
    nlinarith
  rw [← ht_def]
  nlinarith [mul_nonneg htpos.le (sub_nonneg.mpr htle)]
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
