import Mathlib
import Aesop
import Model
namespace NewtonRoot
section
open Iteration
theorem sq_nonneg (t : Rat) : 0 ≤ t * t := by
  rcases (Rat.le_total : 0 ≤ t ∨ t ≤ 0) with h | h
  · exact Rat.mul_nonneg h h
  · have := Rat.mul_nonneg (a := -t) (b := -t) (by grind) (by grind)
    grind

theorem above (s : NewtonRoot) (ha : s.a > 0) (x : Rat) (hx : x > 0) :
    s.next_guess x > 0 ∧ s.next_guess x * s.next_guess x ≥ s.a := by
  have hi : 0 < x⁻¹ := Rat.inv_pos.mpr hx
  have hy : 2 * x * s.next_guess x = x * x + s.a := by simp only [next_guess]; grind
  have key : s.next_guess x * s.next_guess x - s.a
      = ((x*x - s.a)*x⁻¹/2)*((x*x - s.a)*x⁻¹/2) := by grind
  constructor
  · have : 0 < s.a * x⁻¹ := Rat.mul_pos ha hi
    simp only [next_guess, Rat.div_def]; grind
  · have := sq_nonneg ((x*x - s.a)*x⁻¹/2)
    grind

theorem shrinks (s : NewtonRoot) (ha : s.a > 0) (x : Rat) (hx : x > 0) (hxa : x * x ≥ s.a) :
    s.next_guess x * s.next_guess x - s.a ≤ (x * x - s.a) / 4 := by
  have hy : 2 * x * s.next_guess x = x * x + s.a := by simp only [next_guess]; grind
  generalize s.next_guess x = y at *
  have key : (y*y - s.a) * (4*(x*x)) = (x*x - s.a)*(x*x - s.a) := by grind
  have hxx : 0 < x * x := Rat.mul_pos hx hx
  have h1 : (x*x - s.a)*(x*x - s.a) ≤ (x*x - s.a)*(x*x) := Rat.mul_le_mul_of_nonneg_left (by grind) (by grind)
  have h2 : (y*y - s.a) * (4*(x*x)) ≤ ((x*x - s.a)/4) * (4*(x*x)) := by grind
  exact Rat.le_of_mul_le_mul_right h2 (by grind)

theorem all_above (s : NewtonRoot) (h : s.assumptions) (n : Nat) :
    seq s.next_guess s.first_guess n > 0 ∧ seq s.next_guess s.first_guess n * seq s.next_guess s.first_guess n ≥ s.a := by
  induction n with
  | zero => exact ⟨h.2.2.2.1, h.2.2.2.2⟩
  | succ n ih => exact above s h.1 _ ih.1

theorem Given.stays_above : Claim.stays_above := fun s h n _ => all_above s h n

theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := Given.stays_above
end
end NewtonRoot
set_option maxHeartbeats 400000
open BigOperators Real Nat Topology Rat
namespace NewtonRoot
open Iteration
namespace FromModel
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by
  intro self h_self n hn
  dsimp
  have h_main : ∀ (n : ℕ), n ≤ self.max_steps → (((((Iteration.seq (next_guess self) (self.first_guess) n) * (Iteration.seq (next_guess self) (self.first_guess) n)) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a))) := by
    intro n hn
    induction' n with n ih
    · -- Base case: n = 0
      simp [pow_zero, mul_one]
      <;>
      (try norm_num) <;>
      (try
        {
          have h₁ := h_self.1
          have h₂ := h_self.2.1
          have h₃ := h_self.2.2.1
          have h₄ := h_self.2.2.2.1
          have h₅ := h_self.2.2.2.2
          simp_all [NewtonRoot.assumptions, NewtonRoot.a, NewtonRoot.tol, NewtonRoot.max_steps, NewtonRoot.first_guess, NewtonRoot.next_guess, NewtonRoot.good_enough, Nat.cast_nonneg]
          <;> nlinarith
        }) <;>
      (try
        {
          norm_num at *
          <;>
          (try nlinarith) <;>
          (try
            {
              nlinarith [sq_nonneg (self.first_guess - self.a)]
            })
        })
    · -- Inductive step: assume the statement holds for n, prove for n + 1
      have h₁ := h_self.1
      have h₂ := h_self.2.1
      have h₃ := h_self.2.2.1
      have h₄ := h_self.2.2.2.1
      have h₅ := h_self.2.2.2.2
      simp_all [seq, pow_succ, Nat.mul_sub_left_distrib, Nat.mul_sub_right_distrib, Nat.add_sub_assoc]
      <;>
      (try ring_nf at *) <;>
      (try nlinarith) <;>
      (try
        {
          have h₆ : 0 < (4 : ℚ) ^ n := by positivity
          have h₇ : 0 < (4 : ℚ) ^ (n + 1) := by positivity
          have h₈ : (4 : ℚ) ^ (n + 1) = (4 : ℚ) ^ n * 4 := by
            ring_nf
            <;> simp [pow_succ]
            <;> ring_nf
          rw [h₈]
          have h₉ : ((Iteration.seq (next_guess self) (self.first_guess) n * Iteration.seq (next_guess self) (self.first_guess) n - self.a) * ((4 : ℚ) ^ n * 4)) ≤ ((self.first_guess * self.first_guess - self.a)) := by
            nlinarith [ih, sq_nonneg (Iteration.seq (next_guess self) (self.first_guess) n - Real.sqrt (self.a))]
          nlinarith
        })
      <;>
      (try
        {
          have h₆ : 0 < (4 : ℚ) ^ n := by positivity
          have h₇ : 0 < (4 : ℚ) ^ (n + 1) := by positivity
          have h₈ : (4 : ℚ) ^ (n + 1) = (4 : ℚ) ^ n * 4 := by
            ring_nf
            <;> simp [pow_succ]
            <;> ring_nf
          rw [h₈]
          have h₉ : ((Iteration.seq (next_guess self) (self.first_guess) n * Iteration.seq (next_guess self) (self.first_guess) n - self.a) * ((4 : ℚ) ^ n * 4)) ≤ ((self.first_guess * self.first_guess - self.a)) := by
            nlinarith [ih, sq_nonneg (Iteration.seq (next_guess self) (self.first_guess) n - Real.sqrt (self.a))]
          nlinarith
        })
  exact h_main n hn
end FromModel
theorem converges : Claim.converges := FromModel.converges
end NewtonRoot
