def next_guess (a x : Rat) : Rat := ((x + (a / x)) / 2)

theorem error_shrinks : ∀ a x : Rat, let y := (next_guess a x); (a > 0 ∧ x > 0 ∧ (x * x) ≥ a) → ((y * y) - a) ≤ (((x * x) - a) / 4) := by
  intro a x y ⟨ha, hx, hxa⟩
  have hy : 2 * x * y = x * x + a := by simp only [y, next_guess]; grind
  have key : (y*y - a) * (4*(x*x)) = (x*x - a)*(x*x - a) := by grind
  have hxx : 0 < x * x := Rat.mul_pos hx hx
  have h1 : (x*x - a)*(x*x - a) ≤ (x*x - a)*(x*x) := Rat.mul_le_mul_of_nonneg_left (by grind) (by grind)
  have h2 : (y*y - a) * (4*(x*x)) ≤ ((x*x - a)/4) * (4*(x*x)) := by grind
  exact Rat.le_of_mul_le_mul_right h2 (by grind)
#print axioms error_shrinks

theorem stays_above : ∀ a x : Rat, let y := (next_guess a x); (a > 0 ∧ x > 0) → (y > 0 ∧ (y * y) ≥ a) := by
  intro a x y ⟨ha, hx⟩
  have hy : 2 * x * y = x * x + a := by simp only [y, next_guess]; grind
  have hxx : 0 < x * x := Rat.mul_pos hx hx
  have hi : 0 < x⁻¹ := Rat.inv_pos.mpr hx
  have key : y*y - a = ((x*x - a)*x⁻¹/2)*((x*x - a)*x⁻¹/2) := by grind
  constructor
  · have : 0 < a * x⁻¹ := Rat.mul_pos ha hi
    simp only [y, next_guess, Rat.div_def]; grind
  · have sq : ∀ t : Rat, 0 ≤ t * t := by
      intro t
      rcases (Rat.le_total : 0 ≤ t ∨ t ≤ 0) with h | h
      · exact Rat.mul_nonneg h h
      · have := Rat.mul_nonneg (a := -t) (b := -t) (by grind) (by grind)
        grind
    have := sq ((x*x - a)*x⁻¹/2)
    grind
#print axioms stays_above

def after_steps (a x : Rat) : Nat → Rat
  | 0 => x
  | n+1 => next_guess a (after_steps a x n)

theorem converges (a x : Rat) (ha : a > 0) (hx : x > 0) (hxa : x*x ≥ a) (n : Nat) :
    after_steps a x n > 0 ∧ after_steps a x n * after_steps a x n ≥ a ∧
    (after_steps a x n * after_steps a x n - a) * 4^n ≤ x*x - a := by
  induction n with
  | zero => simp only [after_steps]; grind
  | succ n ih =>
    obtain ⟨h1, h2, h3⟩ := ih
    have s := error_shrinks a (after_steps a x n) ⟨ha, h1, h2⟩
    have p := stays_above a (after_steps a x n) ⟨ha, h1⟩
    simp only [after_steps] at *
    refine ⟨p.1, p.2, ?_⟩
    have h4 : (0:Rat) ≤ 4^n := Rat.le_of_lt (Rat.pow_pos (by decide))
    have m := Rat.mul_le_mul_of_nonneg_right s h4
    rw [Rat.pow_succ]
    generalize next_guess a (after_steps a x n) = y at *
    generalize after_steps a x n = z at *
    generalize (4:Rat)^n = q at *
    have e1 : (y*y - a) * (q*4) = 4 * ((y*y - a) * q) := by grind
    have e2 : 4 * ((z*z - a)/4 * q) = (z*z - a) * q := by grind
    rw [e1]
    have m4 := Rat.mul_le_mul_of_nonneg_left m (show (0:Rat) ≤ 4 by decide)
    rw [e2] at m4
    exact Rat.le_trans m4 h3
#print axioms converges
