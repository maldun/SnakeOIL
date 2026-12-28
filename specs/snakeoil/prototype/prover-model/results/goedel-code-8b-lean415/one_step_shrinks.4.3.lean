import Mathlib
import Aesop
import Model
set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

lemma one_step_shrinks_step1 (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    (x + a / x) * (x + a / x) / 4 - a ≤ (x * x - a) / 4 := by
  -- The goal is an inequality in ℚ. `nlinarith` is well-suited for this.
  -- We expand the square and use the facts `a > 0`, `x > 0` and `x*x ≥ a`.
  nlinarith

lemma one_step_shrinks_step2 (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- Use the previous lemma. Note that `((x + a/x)/2)^2` is `((x + a/x)^2)/4`.
  have h1 := one_step_shrinks_step1 a x ha hx h
  -- Simplify the left-hand side to match the goal.
  -- `ring` or `nlinarith` can handle the algebraic manipulation.
  nlinarith

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  exact one_step_shrinks_step2 a x ha hx h
namespace NewtonRoot
theorem one_step_shrinks : Claim.one_step_shrinks := _root_.one_step_shrinks
end NewtonRoot
