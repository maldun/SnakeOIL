import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_shrinks_step1 (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    (x + a / x) * (x + a / x) / 4 - a ≤ (x * x - a) / 4 := by
  -- Multiply by 4 to clear denominators
  have h4 : (x * x - a) * 4 ≤ (x + a / x) * (x + a / x) * 4 := by
    -- This is the reverse of what we want, so we prove the original direction
    -- by showing the inequality is equivalent to a simpler one.
    -- We'll just expand and use basic algebra.
    nlinarith
  -- Use nlinarith directly on the original goal
  nlinarith

lemma one_step_shrinks_step2 (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- Note: ((x + a/x)/2)^2 = ((x + a/x)^2)/4
  -- So the goal follows from the previous lemma.
  have := one_step_shrinks_step1 a x ha hx h
  -- Simplify the left side
  simpa [pow_two, mul_assoc, mul_left_comm, mul_comm] using this

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  exact one_step_shrinks_step2 a x ha hx h
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
