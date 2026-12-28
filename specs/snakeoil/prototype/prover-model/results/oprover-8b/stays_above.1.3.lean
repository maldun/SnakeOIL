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
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a : ℚ))) := by
  intro self h₀ n hn
  have h₁ : ∀ (n : ℕ), (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n > 0) ∧ ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n)) ≥ (self.a : ℚ)) := by
    intro n
    have h₂ : (self.a : ℚ) > 0 := by
      norm_cast at h₀ ⊢
      <;>
        (try simp_all [assumptions]) <;>
        (try norm_num) <;>
        (try linarith)
      <;>
        (try simp_all [assumptions]) <;>
        (try norm_num) <;>
        (try linarith)
    have h₃ : (self.first_guess : ℚ) > 0 := by
      norm_cast at h₀ ⊢
      <;>
        (try simp_all [assumptions]) <;>
        (try norm_num) <;>
        (try linarith)
      <;>
        (try simp_all [assumptions]) <;>
        (try norm_num) <;>
        (try linarith)
    have h₄ : ((self.first_guess : ℚ) * (self.first_guess : ℚ) ≥ (self.a : ℚ)) := by
      norm_cast at h₀ ⊢
      <;>
        (try simp_all [assumptions]) <;>
        (try norm_num) <;>
        (try linarith)
      <;>
        (try simp_all [assumptions]) <;>
        (try norm_num) <;>
        (try linarith)
    have h₅ : ∀ (n : ℕ), (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n > 0) ∧ ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n)) ≥ (self.a : ℚ)) := by
      intro n
      induction n with
      | zero =>
        have h₆ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) 0 = (self.first_guess : ℚ) := by
          simp [seq]
          <;> norm_num
          <;> simp_all [next_guess]
          <;> ring_nf
          <;> norm_num
          <;> simp_all [div_eq_mul_inv]
          <;> norm_cast
          <;> ring_nf
          <;> norm_num
        constructor
        · -- Prove that the 0th term is positive
          have h₇ : (self.first_guess : ℚ) > 0 := by assumption_mod_cast
          have h₈ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) 0 > 0 := by
            rw [h₆]
            exact h₇
          simpa using h₈
        · -- Prove that the square of the 0th term is ≥ a
          have h₇ : ((self.first_guess : ℚ) * (self.first_guess : ℚ) ≥ (self.a : ℚ)) := by assumption_mod_cast
          have h₈ : ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) 0 * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) 0)) ≥ (self.a : ℚ)) := by
            rw [h₆]
            <;>
              (try norm_cast at * <;> simp_all [mul_comm]) <;>
              (try linarith)
          simpa using h₈
      | succ n ih =>
        have h₆ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) (n + 1) : ℚ) = (( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ) := by
          have h₇ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) (n + 1) : ℚ) = (( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ) := by
            have h₈ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) (n + 1) : ℚ) = (( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + ( ( (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) )) / 2 : ℚ) := by
              simp [seq]
              <;> norm_num
              <;> simp_all [next_guess]
              <;> ring_nf
              <;> norm_num
              <;> simp_all [div_eq_mul_inv]
              <;> norm_cast
              <;> ring_nf
              <;> norm_num
            have h₉ : ( ( (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) ) = (( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ) := by
              have h₁₀ : ( ( (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) ) = (( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) + (self.a / ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ))) / 2 : ℚ) := by
                simp
                <;> ring_nf
                <;> field_simp
                <;> ring_nf
              rw [h₁₀]
              <;> ring_nf
            rw [h₈, h₉]
            <;> ring_nf
          rw [h₇]
        have h₇ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) > 0 := by
          exact_mod_cast ih.1
        have h₈ : ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ≥ (self.a : ℚ)) := by
          exact_mod_cast ih.2
        have h₉ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) (n + 1) : ℚ) > 0 := by
          rw [h₆]
          have h₁₀ : (self.a : ℚ) > 0 := by assumption_mod_cast
          have h₁₁ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) > 0 := by assumption_mod_cast
          have h₁₂ : (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) > 0 := by positivity
          have h₁₃ : (( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ) > 0 := by
            have h₁₄ : ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) > 0 := by linarith
            linarith
          linarith
        have h₁₀ : ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) (n + 1) : ℚ) * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) (n + 1) : ℚ)) ≥ (self.a : ℚ)) := by
          rw [h₆]
          have h₁₁ : (self.a : ℚ) > 0 := by assumption_mod_cast
          have h₁₂ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) > 0 := by assumption_mod_cast
          have h₁₃ : ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ≥ (self.a : ℚ) := by assumption_mod_cast
          have h₁₄ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ)) * ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ)) ≥ (self.a : ℚ) := by
            have h₁₅ : 0 < ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) := by positivity
            have h₁₆ : 0 < (self.a : ℚ) := by positivity
            have h₁₇ : 0 < ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) ^ 2 := by positivity
            have h₁₈ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) - (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ^ 2 ≥ 0 := by positivity
            have h₁₉ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) + (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ^ 2 ≥ 4 * ( ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) * ( (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ) := by
              nlinarith [sq_nonneg ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) - (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ))))]
            have h₂₀ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ)) ^ 2 ≥ (self.a : ℚ) := by
              have h₂₁ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ)) ^ 2 = ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ^ 2) / 4 := by ring
              rw [h₂₁]
              have h₂₂ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ^ 2) ≥ 4 * ( ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) * ( (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ) := by
                linarith
              have h₂₃ : (4 * ( ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) * ( (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ) / 4 = ( ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) * ( (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ) := by ring
              have h₂₄ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ^ 2) / 4 ≥ ( ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) * ( (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ) := by
                linarith
              have h₂₅ : ( ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) * ( (self.a : ℚ) / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) ) = (self.a : ℚ) := by
                have h₂₆ : ( ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) ) > 0 := by positivity
                field_simp [h₂₆.ne']
                <;> ring_nf
                <;> norm_cast
                <;> field_simp [h₂₆.ne']
                <;> ring_nf
                <;> norm_cast
                <;> simp_all [div_eq_mul_inv]
                <;> norm_num
                <;> linarith
              nlinarith
            have h₂₁ : ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ)) * ((( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ) + (self.a / ( (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n : ℚ)) ) / 2 : ℚ)) ≥ (self.a : ℚ) := by
              nlinarith [h₂₀]
            simpa [mul_assoc] using h₂₁
          simpa [mul_assoc] using h₁₄
        exact ⟨h₉, h₁₀⟩
    exact h₅ n
  dsimp only at *
  have h₂ : n ≤ self.max_steps := hn
  have h₃ : (Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n > 0) ∧ ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n * ((Iteration.seq (fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ)) (self.first_guess) n)) ≥ (self.a : ℚ)) := h₁ n
  exact ⟨h₃.1, by simpa [mul_comm] using h₃.2⟩
  
  <;> simp_all
  <;> norm_num
  <;> linarith
end FromModel
theorem stays_above : Claim.stays_above := FromModel.stays_above
end NewtonRoot
