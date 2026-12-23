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

theorem Given.converges : Claim.converges := by
  intro s h n _
  induction n with
  | zero => simp only [seq]; grind
  | succ n h3 =>
    have h3 := h3 (by omega)
    have ih := all_above s h n
    have st := shrinks s h.1 _ ih.1 ih.2
    have h4 : (0:Rat) ≤ 4^n := Rat.le_of_lt (Rat.pow_pos (by decide))
    have m := Rat.mul_le_mul_of_nonneg_right st h4
    simp only [seq] at *
    rw [Rat.pow_succ]
    generalize s.next_guess (seq s.next_guess s.first_guess n) = y at *
    generalize seq s.next_guess s.first_guess n = z at *
    generalize (4:Rat)^n = q at *
    have e1 : (y*y - s.a) * (q*4) = 4 * ((y*y - s.a) * q) := by grind
    have e2 : 4 * ((z*z - s.a)/4 * q) = (z*z - s.a) * q := by grind
    rw [e1]
    have m4 := Rat.mul_le_mul_of_nonneg_left m (show (0:Rat) ≤ 4 by decide)
    rw [e2] at m4
    exact Rat.le_trans m4 h3

theorem Given.result_is_good : Claim.result_is_good := by
  intro s h root v hv
  simp only [root, result, while_is_for] at hv
  obtain ⟨m, _, rfl, hg⟩ := returned _ _ _ _ _ hv
  have p := all_above s h m
  simp only [good_enough] at hg
  refine ⟨p.1, p.2, ?_⟩
  grind

theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := Given.stays_above
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := Given.converges
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := Given.result_is_good
end
end NewtonRoot
set_option maxHeartbeats 400000
open BigOperators Real Nat Topology Rat
namespace NewtonRoot
open Iteration
namespace FromModel
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self hA hinit
  have ha : (0 : ℚ) < self.a := hA.1
  have htol : (0 : ℚ) < self.tol := hA.2.1
  have hstay : Iteration.seq (next_guess self) self.first_guess self.max_steps > 0 ∧
      Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps ≥ self.a :=
    stays_above self hA self.max_steps le_rfl
  have hconv : (Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps - self.a) *
        4 ^ self.max_steps ≤ self.first_guess * self.first_guess - self.a :=
    converges self hA self.max_steps le_rfl
  have hsq := hstay.2
  set x := Iteration.seq (next_guess self) self.first_guess self.max_steps with hx
  have h4 : (0 : ℚ) < 4 ^ self.max_steps := by positivity
  have hkey : (x * x - self.a) * 4 ^ self.max_steps ≤ (self.tol * self.a) * 4 ^ self.max_steps := by
    linarith
  have hup : x * x - self.a ≤ self.tol * self.a := by
    by_contra h
    push_neg at h
    have := mul_lt_mul_of_pos_right h h4
    linarith
  have hpos : (0 : ℚ) < self.tol * self.a := mul_pos htol ha
  have hlow : -(self.tol) * self.a ≤ x * x - self.a := by
    have hneg : -(self.tol) * self.a = -(self.tol * self.a) := by ring
    rw [hneg]
    linarith
  have hgood : good_enough self x := by
    unfold good_enough
    exact ⟨hlow, hup⟩
  have hfind := Iteration.finds (fun y => good_enough self y) (next_guess self)
    (self.max_steps + 1) self.max_steps self.first_guess (Nat.lt_succ_self _) hgood
  unfold result
  exact hfind

end FromModel
theorem arrives : Claim.arrives := FromModel.arrives
end NewtonRoot
