import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma sq_avg_expand (a x : ℚ) :
    ((x + a / x) / 2) * ((x + a / x) / 2) =
      (x^2 / 4) + (a / 2) + (a^2 / (4 * x^2)) := by
  ring

lemma one_step_shrinks_rewrite (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    (((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4) =
    (x * x / 4 + a / 2 + a^2 / (4 * x^2) - a ≤ x * x / 4) := by
  simp [sq_avg_expand]
  ring

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  rw [one_step_shrinks_rewrite a x ha hx h]
  -- Goal: x^2/4 + a/2 + a^2/(4*x^2) - a ≤ x^2/4
  -- Simplify: a/2 + a^2/(4*x^2) ≤ a
  -- Multiply by 4*x^2 (positive since x ≠ 0):
  -- 2*a*x^2 + a^2 ≤ 4*a*x^2
  -- a^2 ≤ 2*a*x^2
  -- a ≤ 2*x^2
  -- x^2 ≥ a/2
  -- Since x^2 ≥ a (from h), this holds.
  have hx0 : x ≠ 0 := ne_of_gt hx
  have hx2_pos : 0 < x^2 := by
    have : (x : ℚ) ≠ 0 := hx0
    simpa [pow_two] using (sq_pos.mpr this)
  -- Use monotonicity of multiplication in ℚ
  have h1 : (a / 2 : ℚ) + (a^2 : ℚ) / (4 * x^2) ≤ (a : ℚ) := by
    -- a/2 + a^2/(4*x^2) = (2*a*x^2 + a^2) / (4*x^2)
    -- and 2*a*x^2 + a^2 ≤ 4*a*x^2  <->  a^2 ≤ 2*a*x^2  <->  a ≤ 2*x^2
    -- which follows from h : x^2 ≥ a.
    have h_le : a ≤ 2 * x^2 := by
      have : x^2 ≥ a := h
      -- a ≤ x^2 ≤ 2*x^2
      calc
        a ≤ x^2 := by linarith
        _ ≤ 2 * x^2 := by linarith
    -- Now show a/2 + a^2/(4*x^2) ≤ a
    -- Use positivity of x^2 to clear denominators
    have : (a / 2 : ℚ) + (a^2 : ℚ) / (4 * x^2) ≤ (a : ℚ) ↔
        4 * x^2 * ((a / 2) + (a^2 / (4 * x^2))) ≤ 4 * x^2 * a := by
      apply mul_le_mul_of_nonneg_left
      · exact hx2_pos
      · exact le_of_lt hx2_pos
    -- Simplify the LHS
    have lhs_simp : 4 * x^2 * ((a / 2) + (a^2 / (4 * x^2))) = 2 * a * x^2 + a^2 := by
      ring
    have rhs_simp : 4 * x^2 * (a : ℚ) = 4 * a * x^2 := by ring
    -- Now use h_le
    have : 2 * a * x^2 + a^2 ≤ 4 * a * x^2 := by
      -- a^2 + 2*a*x^2 ≤ 4*a*x^2  <->  a^2 ≤ 2*a*x^2
      -- a^2 ≤ 2*a*x^2 <-> a ≤ 2*x^2 (since a>0)
      have : a^2 ≤ 2 * a * x^2 := by
        nlinarith [h_le]
      linarith [this]
    -- Put it all together
    exact (this_1).2 (by simpa [lhs_simp, rhs_simp] using this)

  -- Finish the original goal
  linarith
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
