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

end
end NewtonRoot
set_option maxHeartbeats 400000
open BigOperators Real Nat Topology Rat
namespace NewtonRoot
open Iteration
namespace FromModel
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by
  intro self h_self n hn
  have h_main : (Iteration.seq (next_guess self) (self.first_guess) n > 0) ∧ (Iteration.seq (next_guess self) (self.first_guess) n * Iteration.seq (next_guess self) (self.first_guess) n ≥ self.a) := by
    have h₁ : ∀ (n : ℕ), n ≤ self.max_steps → (Iteration.seq (next_guess self) (self.first_guess) n > 0) ∧ (Iteration.seq (next_guess self) (self.first_guess) n * Iteration.seq (next_guess self) (self.first_guess) n ≥ self.a) := by
      intro n hn
      have h₂ : ∀ (k : ℕ), k ≤ self.max_steps → (Iteration.seq (next_guess self) (self.first_guess) k > 0) ∧ (Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a) := by
        intro k hk
        induction' k using Nat.strong_induction_on with k ih
        · match k with
          | 0 =>
            -- Base case: k = 0
            have h₃ : Iteration.seq (next_guess self) (self.first_guess) 0 = self.first_guess := by
              simp [Iteration.seq]
            rw [h₃]
            constructor
            · -- Prove self.first_guess > 0
              exact h_self.2.2.2.1
            · -- Prove self.first_guess * self.first_guess ≥ self.a
              have h₄ : self.first_guess * self.first_guess ≥ self.a := by
                have h₅ : self.first_guess * self.first_guess ≥ self.a := h_self.2.2.2.2
                exact h₅
              exact h₄
          | k + 1 =>
            -- Inductive step: assume the statement holds for all m < k + 1, prove for k + 1
            have h₃ : k + 1 ≤ self.max_steps := hk
            have h₄ : k < k + 1 := by linarith
            have h₅ : Iteration.seq (next_guess self) (self.first_guess) (k + 1) = next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) := by
              simp [Iteration.seq]
            rw [h₅]
            have h₆ : (Iteration.seq (next_guess self) (self.first_guess) k > 0) ∧ (Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a) := by
              have h₇ : k ≤ self.max_steps := by linarith
              have h₈ : (Iteration.seq (next_guess self) (self.first_guess) k > 0) ∧ (Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a) := ih k (by omega) h₇
              exact h₈
            have h₇ : Iteration.seq (next_guess self) (self.first_guess) k > 0 := h₆.1
            have h₈ : Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a := h₆.2
            have h₉ : next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) > 0 := by
              have h₁₀ : next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) = ( (Iteration.seq (next_guess self) (self.first_guess) k) + (self.a) / (Iteration.seq (next_guess self) (self.first_guess) k) ) / 2 := by
                simp [next_guess]
              rw [h₁₀]
              have h₁₁ : (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) > 0 := by exact_mod_cast h₇
              have h₁₂ : (self.a : ℚ) > 0 := by exact_mod_cast h_self.1
              have h₁₃ : ( (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) + (self.a : ℚ) / (Iteration.seq (next_guess self) (self.first_guess) k) ) / 2 > 0 := by
                have h₁₄ : ( (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) + (self.a : ℚ) / (Iteration.seq (next_guess self) (self.first_guess) k) ) > 0 := by
                  have h₁₅ : (self.a : ℚ) / (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) > 0 := by
                    exact div_pos h₁₂ h₁₁
                  linarith
                linarith
              exact_mod_cast h₁₃
            have h₁₀ : next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) * next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) ≥ self.a := by
              have h₁₁ : next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) = ( (Iteration.seq (next_guess self) (self.first_guess) k) + (self.a) / (Iteration.seq (next_guess self) (self.first_guess) k) ) / 2 := by
                simp [next_guess]
              rw [h₁₁]
              have h₁₂ : (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) > 0 := by exact_mod_cast h₇
              have h₁₃ : (self.a : ℚ) > 0 := by exact_mod_cast h_self.1
              have h₁₄ : ( (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) * ( (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) ) ≥ self.a ) := by
                exact_mod_cast h₈
              have h₁₅ : ( ( (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) + (self.a : ℚ) / (Iteration.seq (next_guess self) (self.first_guess) k) ) / 2 : ℚ) * ( ( (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) + (self.a : ℚ) / (Iteration.seq (next_guess self) (self.first_guess) k) ) / 2 : ℚ) ≥ self.a := by
                have h₁₆ : 0 < (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) := by positivity
                have h₁₇ : 0 < (self.a : ℚ) := by positivity
                have h₁₈ : 0 < (Iteration.seq (next_guess self) (self.first_guess) k : ℚ) * (self.a : ℚ) := by positivity
                field_simp [h₁₆.ne']
                rw [le_div_iff (by positivity)]
                nlinarith [sq_nonneg ((Iteration.seq (next_guess self) (self.first_guess) k : ℚ) - (self.a : ℚ)),
                  mul_self_nonneg ((Iteration.seq (next_guess self) (self.first_guess) k : ℚ) - (self.a : ℚ)),
                  mul_self_nonneg ((Iteration.seq (next_guess self) (self.first_guess) k : ℚ) + (self.a : ℚ))]
              exact_mod_cast h₁₅
            exact ⟨h₉, h₁₀⟩
      exact h₂ n hn
    exact h₁ n hn
  exact h_main
end FromModel
theorem stays_above : Claim.stays_above := FromModel.stays_above
end NewtonRoot
