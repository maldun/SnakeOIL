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
  intro self h₀ n hn
  have h₁ : ∀ (n : ℕ), (Iteration.seq (next_guess self) (self.first_guess) n > 0) ∧ ((Iteration.seq (next_guess self) (self.first_guess) n) * (Iteration.seq (next_guess self) (self.first_guess) n) ≥ self.a) := by
    intro n
    induction n with
    | zero =>
      have h₂ : (self.first_guess : ℚ) > 0 := by
        norm_cast at h₀ ⊢
        <;>
          (try simp_all [assumptions]) <;>
          (try norm_num) <;>
          (try linarith)
        <;>
          (try simp_all [assumptions]) <;>
          (try norm_num) <;>
          (try linarith)
      have h₃ : ((self.first_guess : ℚ) * (self.first_guess : ℚ) ≥ (self.a : ℚ)) := by
        norm_cast at h₀ ⊢
        <;>
          (try simp_all [assumptions]) <;>
          (try norm_num) <;>
          (try linarith)
        <;>
          (try simp_all [assumptions]) <;>
          (try norm_num) <;>
          (try linarith)
      constructor
      · -- Prove that the 0th term is positive
        simpa using h₂
      · -- Prove that the square of the 0th term is ≥ a
        have h₄ : ((self.first_guess : ℚ) * (self.first_guess : ℚ) ≥ (self.a : ℚ)) := h₃
        norm_cast at h₄ ⊢
        <;> simp_all [mul_comm]
        <;> nlinarith
    | succ n ih =>
      have h₂ : (Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) = ((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n))) / 2 : ℚ) := by
        have h₃ : (Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) = ((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n))) / 2 : ℚ) := by
          have h₄ : (next_guess self : ℚ → ℚ) = fun x : ℚ => ((x + ((self.a : ℚ) / x)) / 2 : ℚ) := by
            funext x
            simp [next_guess]
            <;> norm_cast
            <;> ring_nf
            <;> norm_num
            <;> simp_all [div_eq_mul_inv]
            <;> norm_cast
            <;> ring_nf
            <;> norm_num
          simp only [h₄] at *
          <;> simp_all [Function.funext_iff]
          <;> norm_num
          <;> simp_all [div_eq_mul_inv]
          <;> norm_cast
          <;> ring_nf
          <;> norm_num
          <;> simp_all [mul_comm]
          <;> norm_cast
          <;> simp_all [mul_comm]
          <;> norm_num
          <;> linarith
        simpa using h₃
      have h₃ : (Iteration.seq (next_guess self) (self.first_guess) n : ℚ) > 0 := by
        exact_mod_cast ih.1
      have h₄ : ((Iteration.seq (next_guess self) (self.first_guess) n : ℚ) * ((Iteration.seq (next_guess self) (self.first_guess) n : ℚ)) ≥ (self.a : ℚ)) := by
        exact_mod_cast ih.2
      have h₅ : (self.a : ℚ) > 0 := by
        norm_cast at h₀ ⊢
        <;>
          (try simp_all [assumptions]) <;>
          (try norm_num) <;>
          (try linarith)
        <;>
          (try simp_all [assumptions]) <;>
          (try norm_num) <;>
          (try linarith)
      have h₆ : ((Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) > 0) := by
        have h₇ : ((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n)) / 2 : ℚ) > 0) := by
          have h₈ : (self.a : ℚ) > 0 := by positivity
          have h₉ : (Iteration.seq (next_guess self) (self.first_guess) n : ℚ) > 0 := by positivity
          have h₁₀ : (self.a : ℚ) / (Iteration.seq (next_guess self) (self.first_guess) n : ℚ) > 0 := by positivity
          linarith
        have h₈ : (Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) = ((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n))) / 2 : ℚ) := by
          simpa using h₂
        rw [h₈]
        <;> linarith
      have h₇ : ((Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) * ((Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ)) ≥ (self.a : ℚ)) := by
        have h₈ : (self.a : ℚ) > 0 := by positivity
        have h₉ : (Iteration.seq (next_guess self) (self.first_guess) n : ℚ) > 0 := by positivity
        have h₁₀ : ((Iteration.seq (next_guess self) (self.first_guess) n : ℚ) * ((Iteration.seq (next_guess self) (self.first_guess) n : ℚ)) ≥ (self.a : ℚ)) := by
          exact_mod_cast ih.2
        have h₁₁ : (Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) = ((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n))) / 2 : ℚ) := by
          simpa using h₂
        rw [h₁₁]
        have h₁₂ : (((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n))) / 2 : ℚ)) * (((Iteration.seq (next_guess self) (self.first_guess) n + (self.a / (Iteration.seq (next_guess self) (self.first_guess) n))) / 2 : ℚ)) ≥ (self.a : ℚ) := by
          have h₁₃ : 0 < (Iteration.seq (next_guess self) (self.first_guess) n : ℚ) := by positivity
          have h₁₄ : 0 < (self.a : ℚ) := by positivity
          have h₁₅ : 0 < (Iteration.seq (next_guess self) (self.first_guess) n : ℚ) * (self.a : ℚ) := by positivity
          field_simp [h₁₃.ne']
          rw [le_div_iff (by positivity)]
          nlinarith [sq_nonneg ((Iteration.seq (next_guess self) (self.first_guess) n : ℚ) - Real.sqrt (self.a : ℚ)), Real.sqrt_nonneg (self.a : ℚ),
            Real.sq_sqrt (show 0 ≤ (self.a : ℚ) by positivity)]
        linarith
      constructor
      · -- Prove that the (n+1)th term is positive
        simpa using h₆
      · -- Prove that the square of the (n+1)th term is ≥ a
        have h₈ : ((Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ) * ((Iteration.seq (next_guess self) (self.first_guess) (n + 1) : ℚ)) ≥ (self.a : ℚ)) := h₇
        norm_cast at h₈ ⊢
        <;> simp_all [mul_comm]
        <;> nlinarith
  have h₂ : ((Iteration.seq (next_guess self) (self.first_guess) n > 0) ∧ ((Iteration.seq (next_guess self) (self.first_guess) n) * (Iteration.seq (next_guess self) (self.first_guess) n) ≥ self.a)) := by
    have h₃ := h₁ n
    simpa using h₃
  dsimp only
  <;> simp_all
  <;> norm_num
  <;> norm_cast
  <;> simp_all
  <;> linarith
end FromModel
theorem stays_above : Claim.stays_above := FromModel.stays_above
end NewtonRoot
