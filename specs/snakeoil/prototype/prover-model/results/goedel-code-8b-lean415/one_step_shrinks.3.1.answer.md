```lean
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

-- Helper lemma 1: Expand the square of the average.
lemma sq_avg_expand (a x : ℚ) :
    ((x + a / x) / 2) * ((x + a / x) / 2) =
      (x^2 / 4) + (a / 2) + (a^2 / (4 * x^2)) := by
  ring

-- Helper lemma 2: Rewrite the target inequality into a form more suited for `nlinarith`.
lemma one_step_shrinks_rewrite (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    (((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4) =
    (x * x / 4 + a / 2 + a^2 / (4 * x^2) - a ≤ x * x / 4) := by
  simp [sq_avg_expand]
  ring

theorem one_step_shrinks (a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :
    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4 := by
  -- Rewrite to a simpler inequality.
  have := congrArg id (one_step_shrinks_rewrite a x ha hx h)
  -- Use the rewrite to reduce the goal.
  rw [one_step_shrinks_rewrite a x ha hx h]
  -- Now it's a standard algebraic inequality.
  nlinarith
```
