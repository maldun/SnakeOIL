import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by 
  constructor 
  · -- Show that (x + a / x) / 2 > 0
    have h1 : a / x > 0 := by 
      apply div_pos 
      exact ha 
      exact hx 
    have h2 : x + a / x > 0 := by 
      linarith [show x > 0 by linarith, h1] 
    linarith 
  · -- Show that ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a 
    have h4 : ((x + a / x) / 2) * ((x + a / x) / 2) = (x + a / x) ^ 2 / 4 := by 
      ring_nf 
    have h5 : (x + a / x) ^ 2 = x^2 + 2 * a + a^2 / x^2 := by 
      field_simp 
      <;> ring 
    have h6 : (x^2 + 2 * a + a^2 / x^2) / 4 ≥ a := by 
      have h7 : x^2 + 2 * a + a^2 / x^2 ≥ 4 * a := by 
        have h8 : x^2 + 2 * a + a^2 / x^2 - 4 * a ≥ 0 := by 
          have h9 : x^2 + 2 * a + a^2 / x^2 - 4 * a = (x - a / x) ^ 2 := by 
            field_simp 
            <;> ring 
          rw [h9] 
          positivity 
        linarith 
      linarith 
    rw [h4, h5] 
    linarith [h6]
namespace NewtonRoot
theorem one_step_above : Claim.one_step_above := _root_.one_step_above
end NewtonRoot
