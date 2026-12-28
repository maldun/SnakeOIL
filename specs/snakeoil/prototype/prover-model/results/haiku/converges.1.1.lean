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
  intro self h n
  induction n with
  | zero =>
    intro _
    simp [Iteration.seq]
  | succ k ih =>
    intro hk
    have ha : self.a > 0 := by
      unfold assumptions at h
      exact h.1
    have hp : Iteration.seq (next_guess self) (self.first_guess) k > 0 ∧
        Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a :=
      stays_above self h k (by omega)
    have ih' : (Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k ≤
        self.first_guess * self.first_guess - self.a :=
      ih (by omega)
    have hsucc : Iteration.seq (next_guess self) (self.first_guess) (k + 1) =
        next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) := rfl
    dsimp only
    rw [hsucc]
    obtain ⟨hy_pos, hy_sq⟩ := hp
    have hs := shrinks self ha _ hy_pos hy_sq
    have h4 : (0 : ℚ) < 4 ^ (k + 1) := by positivity
    have step1 := mul_le_mul_of_nonneg_right hs h4.le
    have step2 : ((Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k - self.a) / 4) * 4 ^ (k + 1) =
        (Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k := by
      rw [pow_succ]
      ring
    calc (next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) *
            next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) - self.a) * 4 ^ (k + 1)
        ≤ ((Iteration.seq (next_guess self) (self.first_guess) k *
            Iteration.seq (next_guess self) (self.first_guess) k - self.a) / 4) * 4 ^ (k + 1) := step1
      _ = (Iteration.seq (next_guess self) (self.first_guess) k *
            Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k := step2
      _ ≤ self.first_guess * self.first_guess - self.a := ih'

end FromModel
theorem converges : Claim.converges := FromModel.converges
end NewtonRoot
