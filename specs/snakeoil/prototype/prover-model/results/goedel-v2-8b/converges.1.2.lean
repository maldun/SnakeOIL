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
    have h₁ : ∀ k : ℕ, k ≤ self.max_steps → (((((Iteration.seq (next_guess self) (self.first_guess) k) * (Iteration.seq (next_guess self) (self.first_guess) k)) - (self.a)) * (4 ^ k)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a))) := by
      intro k hk
      have h₂ : ∀ m : ℕ, m ≤ k → (((((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m)) - (self.a)) * (4 ^ m)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a))) := by
        intro m hm
        induction' m with m ih
        · -- Base case: m = 0
          simp [pow_zero, mul_one]
        · -- Inductive step: assume the statement holds for m, prove for m + 1
          have h₃ : m + 1 ≤ k := by linarith
          have h₄ : m ≤ self.max_steps := by linarith
          have h₅ : (((((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m)) - (self.a)) * (4 ^ m)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a))) := ih (by linarith)
          have h₆ : (Iteration.seq (next_guess self) (self.first_guess) (m + 1)) = next_guess self (Iteration.seq (next_guess self) (self.first_guess) m) := by
            simp [seq]
          rw [h₆]
          have h₇ : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) > 0 := by
            apply above
            <;> (try cases self <;> simp_all [NewtonRoot.assumptions, NewtonRoot.a, NewtonRoot.tol, NewtonRoot.max_steps, NewtonRoot.first_guess, NewtonRoot.next_guess, NewtonRoot.good_enough, Nat.cast_nonneg]) <;>
              (try norm_num) <;>
                (try linarith) <;>
                  (try ring_nf at * <;> nlinarith)
          have h₈ : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) ≥ self.a := by
            apply above
            <;> (try cases self <;> simp_all [NewtonRoot.assumptions, NewtonRoot.a, NewtonRoot.tol, NewtonRoot.max_steps, NewtonRoot.first_guess, NewtonRoot.next_guess, NewtonRoot.good_enough, Nat.cast_nonneg]) <;>
              (try norm_num) <;>
                (try linarith) <;>
                  (try ring_nf at * <;> nlinarith)
          have h₉ : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) - self.a ≤ ((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m) - self.a) / 4 := by
            have h₁₀ : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) - self.a ≤ ((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m) - self.a) / 4 := by
              have h₁₁ : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) - self.a ≤ ((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m) - self.a) / 4 := by
                have h₁₂ : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) = ((Iteration.seq (next_guess self) (self.first_guess) m) + (self.a / (Iteration.seq (next_guess self) (self.first_guess) m))) / 2 := by
                  simp [NewtonRoot.next_guess]
                  <;> ring_nf
                  <;> field_simp
                  <;> ring_nf
                rw [h₁₂]
                have h₁₃ : 0 < (Iteration.seq (next_guess self) (self.first_guess) m) := by
                  have h₁₄ : ∀ n : ℕ, n ≤ self.max_steps → (Iteration.seq (next_guess self) (self.first_guess) n) > 0 := by
                    intro n hn
                    exact (stays_above self h_self n hn).1
                  exact h₁₄ m (by linarith)
                have h₁₄ : 0 < (Iteration.seq (next_guess self) (self.first_guess) m) := by
                  have h₁₅ : ∀ n : ℕ, n ≤ self.max_steps → (Iteration.seq (next_guess self) (self.first_guess) n) > 0 := by
                    intro n hn
                    exact (stays_above self h_self n hn).1
                  exact h₁₅ m (by linarith)
                have h₁₅ : 0 < (Iteration.seq (next_guess self) (self.first_guess) m) := by
                  have h₁₆ : ∀ n : ℕ, n ≤ self.max_steps → (Iteration.seq (next_guess self) (self.first_guess) n) > 0 := by
                    intro n hn
                    exact (stays_above self h_self n hn).1
                  exact h₁₆ m (by linarith)
                have h₁₆ : 0 < (Iteration.seq (next_guess self) (self.first_guess) m) := by
                  have h₁₇ : ∀ n : ℕ, n ≤ self.max_steps → (Iteration.seq (next_guess self) (self.first_guess) n) > 0 := by
                    intro n hn
                    exact (stays_above self h_self n hn).1
                  exact h₁₇ m (by linarith)
                field_simp [h₁₃.ne']
                rw [div_le_div_iff (by positivity) (by positivity)]
                nlinarith [sq_nonneg ((Iteration.seq (next_guess self) (self.first_guess) m) - (self.a / (Iteration.seq (next_guess self) (self.first_guess) m)))]
              exact h₁₁
            exact h₁₀
          have h₁₀ : (((((next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m))) - (self.a)) * (4 ^ (m + 1))) ≤ (((self.first_guess) * (self.first_guess)) - (self.a))) := by
            calc
              (((((next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m))) - (self.a)) * (4 ^ (m + 1))) = (((((next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m))) - (self.a)) * (4 ^ m * 4)) := by
                simp [pow_succ, mul_assoc]
                <;> ring_nf
              _ = ((((next_guess self (Iteration.seq (next_guess self) (self.first_guess) m)) * (next_guess self (Iteration.seq (next_guess self) (self.first_guess) m))) - (self.a)) * (4 ^ m)) * 4 := by
                ring_nf
              _ ≤ ((((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m)) - (self.a)) * (4 ^ m)) * 4 := by
                gcongr
                <;> nlinarith
              _ = (((((Iteration.seq (next_guess self) (self.first_guess) m) * (Iteration.seq (next_guess self) (self.first_guess) m)) - (self.a)) * (4 ^ m)) * 4) := by ring
              _ ≤ (((((self.first_guess) * (self.first_guess)) - (self.a)) * (4 ^ m)) * 4) := by
                gcongr
                <;> nlinarith
              _ = ((((self.first_guess) * (self.first_guess)) - (self.a)) * (4 ^ (m + 1))) := by
                simp [pow_succ, mul_assoc]
                <;> ring_nf
          exact h₁₀
      exact h₂ k hk
    exact h₁ n hn
  exact h_main n hn
end FromModel
theorem converges : Claim.converges := FromModel.converges
end NewtonRoot
