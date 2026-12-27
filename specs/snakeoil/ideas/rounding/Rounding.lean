import Mathlib

/- Throwaway (2026-12-27): what proofs about rounded numbers need. Nothing here knows about Newton.
   See ../rounding-notes.md. -/
namespace Rounding

/-- Every rounding has a relative error of at most `u`, for numbers of either sign.
No overflow and no underflow. Only this definition has to match the computer. -/
def Rounds (u : ℚ) (rnd : ℚ → ℚ) : Prop := ∀ z, |rnd z - z| ≤ u * |z|

variable {u : ℚ} {rnd : ℚ → ℚ}

theorem lower (h : Rounds u rnd) {z : ℚ} (hz : 0 ≤ z) : z * (1 - u) ≤ rnd z := by
  have := (abs_le.mp (h z)).1; rw [abs_of_nonneg hz] at this; linarith

theorem upper (h : Rounds u rnd) {z : ℚ} (hz : 0 ≤ z) : rnd z ≤ z * (1 + u) := by
  have := (abs_le.mp (h z)).2; rw [abs_of_nonneg hz] at this; linarith

theorem upper_neg (h : Rounds u rnd) {z : ℚ} (hz : z ≤ 0) : rnd z ≤ z * (1 - u) := by
  have := (abs_le.mp (h z)).2; rw [abs_of_nonpos hz] at this; linarith

theorem size (h : Rounds u rnd) (z : ℚ) : |rnd z| ≤ |z| * (1 + u) := by
  have := abs_sub_abs_le_abs_sub (rnd z) z
  have := h z
  linarith

/-- An error that shrinks by `q` in each step, up to a disturbance `c`, ends below a floor `F`. -/
theorem floor (e : ℕ → ℚ) (q c F : ℚ) (hq : 0 ≤ q) (hF : c ≤ F * (1 - q)) (hF0 : 0 ≤ F)
    (step : ∀ n, e (n + 1) ≤ q * e n + c) (start : 0 ≤ e 0) (n : ℕ) : e n ≤ q ^ n * e 0 + F := by
  induction n with
  | zero => simpa using hF0
  | succ n ih =>
    have := mul_le_mul_of_nonneg_left ih hq
    have := step n
    rw [pow_succ]; nlinarith

end Rounding
