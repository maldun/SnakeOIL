import Mathlib
import Model
namespace NewtonRoot
open Iteration

theorem assumptions__a_positive (s : NewtonRoot) (h : s.assumptions) : s.a > 0 := by
  unfold assumptions at h; tauto
theorem assumptions__tol_positive (s : NewtonRoot) (h : s.assumptions) : s.tol > 0 := by
  unfold assumptions at h; tauto
theorem assumptions__first_positive (s : NewtonRoot) (h : s.assumptions) : s.first_guess > 0 := by
  unfold assumptions at h; tauto
theorem assumptions__first_above_root (s : NewtonRoot) (h : s.assumptions) : s.first_guess * s.first_guess ≥ s.a := by
  unfold assumptions at h; tauto
theorem next_guess__stays_above (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) :
    s.next_guess x > 0 ∧ s.next_guess x * s.next_guess x ≥ s.a := by
  unfold next_guess
  have h1 : 0 < s.a / x := by positivity
  refine ⟨by positivity, ?_⟩
  have e : ((x + s.a / x) / 2) * ((x + s.a / x) / 2) - s.a = ((x - s.a / x) / 2) ^ 2 := by field_simp; ring
  nlinarith [sq_nonneg ((x - s.a / x) / 2)]
theorem next_guess__shrinks (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) (hxa : x * x ≥ s.a) :
    s.next_guess x * s.next_guess x - s.a ≤ (x * x - s.a) / 4 := by
  unfold next_guess
  have e : ((x + s.a / x) / 2) * ((x + s.a / x) / 2) - s.a = (x * x - s.a) / 4 * (1 - s.a / (x * x)) := by field_simp; ring
  have p : 0 < s.a / (x * x) := by positivity
  rw [e]; nlinarith
theorem guesses__all_above (s : NewtonRoot) (h : s.assumptions) (n : ℕ) :
    seq s.next_guess s.first_guess n > 0 ∧ seq s.next_guess s.first_guess n * seq s.next_guess s.first_guess n ≥ s.a := by
  induction n with
  | zero => exact ⟨(assumptions__first_positive s h), (assumptions__first_above_root s h)⟩
  | succ n ih => exact next_guess__stays_above s (assumptions__a_positive s h) _ ih.1
theorem stays_above : Claim.stays_above := fun s h n _ => guesses__all_above s h n
theorem guesses__error_bound : ∀ s : NewtonRoot, s.assumptions → ∀ n : ℕ,
    (seq s.next_guess s.first_guess n * seq s.next_guess s.first_guess n - s.a) * 4 ^ n
      ≤ s.first_guess * s.first_guess - s.a := by
  intro s h n
  induction n with
  | zero => simp [seq]
  | succ n ih =>
    have p := guesses__all_above s h n
    have q := next_guess__shrinks s (assumptions__a_positive s h) _ p.1 p.2
    have r := ih
    simp only [seq] at *
    have f : (0:ℚ) < 4 ^ n := by positivity
    rw [pow_succ]; nlinarith
theorem converges : Claim.converges := by
  intro s h n _
  have p := guesses__all_above s h n
  have start : (0:ℚ) ≤ s.first_guess * s.first_guess - s.a := by linarith [(assumptions__first_above_root s h)]
  have now : (0:ℚ) ≤ (seq s.next_guess s.first_guess n * seq s.next_guess s.first_guess n - s.a) * 4 ^ n :=
    mul_nonneg (by linarith [p.2]) (by positivity)
  exact ⟨by linarith, guesses__error_bound s h n⟩
theorem good_enough__bounds_root (s : NewtonRoot) (x : ℚ) (hg : s.good_enough x) : x * x ≤ s.a * (1 + s.tol) := by
  have := hg.2
  linarith
theorem good_enough__accepts_small_error (s : NewtonRoot) (x : ℚ) (ha : s.a > 0) (ht : s.tol > 0)
    (below : s.a ≤ x * x) (small : x * x - s.a ≤ s.tol * s.a) : s.good_enough x := by
  have t : 0 < s.tol * s.a := mul_pos ht ha
  exact ⟨by linarith, by linarith⟩
theorem root__returns_a_guess (s : NewtonRoot) (v : ℚ) (hv : s.root = some v) :
    ∃ m, v = seq s.next_guess s.first_guess m ∧ s.good_enough v := by
  simp only [root, while_is_for] at hv
  obtain ⟨m, _, e, hg⟩ := returned _ _ _ _ _ hv
  exact ⟨m, e, hg⟩
theorem root__finds (s : NewtonRoot) (hg : s.good_enough (seq s.next_guess s.first_guess s.max_steps)) :
    s.root ≠ none := by
  simp only [root, while_is_for]
  exact finds _ _ _ s.max_steps _ (by omega) hg

theorem result_is_good : Claim.result_is_good := by
  intro s h value v hv
  obtain ⟨m, e, hg⟩ := root__returns_a_guess s v hv
  have p := guesses__all_above s h m
  rw [← e] at p
  exact ⟨p.1, p.2, good_enough__bounds_root s v hg⟩
theorem arrives : Claim.arrives := by
  intro s h hs
  have p := guesses__all_above s h s.max_steps
  have c := guesses__error_bound s h s.max_steps
  have f : (0:ℚ) < 4 ^ s.max_steps := by positivity
  exact root__finds s (good_enough__accepts_small_error s _ (assumptions__a_positive s h) (assumptions__tol_positive s h) p.2
    (le_of_mul_le_mul_right (le_trans c hs) f))

end NewtonRoot
