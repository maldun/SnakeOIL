import Model
namespace NewtonRoot

theorem sq_nonneg (t : Rat) : 0 ≤ t * t := by
  rcases (Rat.le_total : 0 ≤ t ∨ t ≤ 0) with h | h
  · exact Rat.mul_nonneg h h
  · have := Rat.mul_nonneg (a := -t) (b := -t) (by grind) (by grind)
    grind

theorem step_above (s : NewtonRoot) (ha : s.a > 0) (x : Rat) (hx : x > 0) :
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

theorem step_shrinks (s : NewtonRoot) (ha : s.a > 0) (x : Rat) (hx : x > 0) (hxa : x * x ≥ s.a) :
    s.next_guess x * s.next_guess x - s.a ≤ (x * x - s.a) / 4 := by
  have hy : 2 * x * s.next_guess x = x * x + s.a := by simp only [next_guess]; grind
  generalize s.next_guess x = y at *
  have key : (y*y - s.a) * (4*(x*x)) = (x*x - s.a)*(x*x - s.a) := by grind
  have hxx : 0 < x * x := Rat.mul_pos hx hx
  have h1 : (x*x - s.a)*(x*x - s.a) ≤ (x*x - s.a)*(x*x) := Rat.mul_le_mul_of_nonneg_left (by grind) (by grind)
  have h2 : (y*y - s.a) * (4*(x*x)) ≤ ((x*x - s.a)/4) * (4*(x*x)) := by grind
  exact Rat.le_of_mul_le_mul_right h2 (by grind)

theorem stays_above : Claim.stays_above := by
  intro s h n
  induction n with
  | zero => exact ⟨h.2.2.2.1, h.2.2.2.2⟩
  | succ n ih => exact step_above s h.1 _ ih.1

theorem converges : Claim.converges := by
  intro s h n
  induction n with
  | zero => simp only [guesses]; grind
  | succ n h3 =>
    have ih := stays_above s h n
    have st := step_shrinks s h.1 _ ih.1 ih.2
    have h4 : (0:Rat) ≤ 4^n := Rat.le_of_lt (Rat.pow_pos (by decide))
    have m := Rat.mul_le_mul_of_nonneg_right st h4
    simp only [guesses] at *
    rw [Rat.pow_succ]
    generalize s.next_guess (guesses s n) = y at *
    generalize guesses s n = z at *
    generalize (4:Rat)^n = q at *
    have e1 : (y*y - s.a) * (q*4) = 4 * ((y*y - s.a) * q) := by grind
    have e2 : 4 * ((z*z - s.a)/4 * q) = (z*z - s.a) * q := by grind
    rw [e1]
    have m4 := Rat.mul_le_mul_of_nonneg_left m (show (0:Rat) ≤ 4 by decide)
    rw [e2] at m4
    exact Rat.le_trans m4 h3

/-- What the search returns is a guess, and it is good enough. -/
theorem search_some (s : NewtonRoot) (k n : Nat) (v : Rat) (h : result.search s k n = some v) :
    ∃ m, v = s.guesses m ∧ s.good_enough v := by
  induction k generalizing n with
  | zero => simp [result.search] at h
  | succ k ih =>
    simp only [result.search] at h
    split at h
    · next hg => cases h; exact ⟨n, rfl, hg⟩
    · exact ih _ h

/-- If one of the guesses looked at is good enough, the search returns something. -/
theorem search_finds (s : NewtonRoot) (k n m : Nat) (h1 : n ≤ m) (h2 : m < n + k)
    (hg : s.good_enough (s.guesses m)) : (result.search s k n).isSome = true := by
  induction k generalizing n with
  | zero => omega
  | succ k ih =>
    simp only [result.search]
    split
    · rfl
    · next hn =>
      have : n ≠ m := by intro e; subst e; exact hn hg
      exact ih (n + 1) (by omega) (by omega)

theorem result_is_good : Claim.result_is_good := by
  intro s h root v hv
  obtain ⟨m, rfl, hg⟩ := search_some s _ _ _ hv
  have p := stays_above s h m
  simp only [good_enough] at hg
  refine ⟨p.1, p.2, ?_⟩
  grind

theorem arrives : Claim.arrives := by
  intro s h hs
  refine search_finds s _ 0 s.max_steps (by omega) (by omega) ?_
  have c := converges s h s.max_steps
  have h4 : (0:Rat) < 4^s.max_steps := Rat.pow_pos (by decide)
  simp only [good_enough]
  exact Rat.le_of_mul_le_mul_right (Rat.le_trans c hs) h4

/- Variant B: the author writes the loop with variables of its own:
     x = self.start; steps = 0
     while not self.good_enough(x) and steps < self.max_steps:
         x = (x + self.a / x) / 2; steps += 1
     return x if self.good_enough(x) else None
   Generated: one recursion on the steps left (the loop ends because of the bound). -/
def loop (s : NewtonRoot) : (left : Nat) → (x : Rat) → Option Rat
  | 0, x => if s.good_enough x then some x else none
  | left + 1, x => if s.good_enough x then some x else loop s left ((x + s.a / x) / 2)

/-- What has to be proved in addition: the loop does the same as the sequence. -/
theorem loop_is_search (s : NewtonRoot) (k n : Nat) :
    loop s k (s.guesses n) = result.search s (k + 1) n := by
  induction k generalizing n with
  | zero => simp [loop, result.search]
  | succ k ih =>
    have := ih (n + 1)
    simp only [guesses, next_guess] at this
    rw [loop, result.search, this]
theorem same (s : NewtonRoot) : loop s s.max_steps s.first_guess = s.result := loop_is_search s s.max_steps 0
#print axioms same
end NewtonRoot
