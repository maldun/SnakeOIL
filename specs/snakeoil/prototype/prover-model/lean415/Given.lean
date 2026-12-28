theorem above (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) :
    s.next_guess x > 0 ∧ s.next_guess x * s.next_guess x ≥ s.a := by
  unfold next_guess
  have h1 : 0 < s.a / x := by positivity
  refine ⟨by positivity, ?_⟩
  have e : ((x + s.a / x) / 2) * ((x + s.a / x) / 2) - s.a = ((x - s.a / x) / 2) ^ 2 := by field_simp; ring
  nlinarith [sq_nonneg ((x - s.a / x) / 2)]
theorem shrinks (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) (hxa : x * x ≥ s.a) :
    s.next_guess x * s.next_guess x - s.a ≤ (x * x - s.a) / 4 := by
  unfold next_guess
  have e : ((x + s.a / x) / 2) * ((x + s.a / x) / 2) - s.a = (x * x - s.a) / 4 * (1 - s.a / (x * x)) := by field_simp; ring
  have p : 0 < s.a / (x * x) := by positivity
  rw [e]; nlinarith
theorem all_above (s : NewtonRoot) (h : s.assumptions) (n : ℕ) :
    seq s.next_guess s.first_guess n > 0 ∧ seq s.next_guess s.first_guess n * seq s.next_guess s.first_guess n ≥ s.a := by
  induction n with
  | zero => exact ⟨h.2.2.2.1, h.2.2.2.2⟩
  | succ n ih => exact above s h.1 _ ih.1
theorem stays_above : Claim.stays_above := fun s h n _ => all_above s h n
theorem converges : Claim.converges := by
  intro s h n hn
  induction n with
  | zero => simp [seq]
  | succ n ih =>
    have p := all_above s h n
    have q := shrinks s h.1 _ p.1 p.2
    have r := ih (by omega)
    simp only [seq] at *
    have f : (0:ℚ) < 4 ^ n := by positivity
    rw [pow_succ]; nlinarith
theorem result_is_good : Claim.result_is_good := by
  intro s h root v hv
  simp only [root, result, while_is_for] at hv
  obtain ⟨m, _, rfl, hg⟩ := returned _ _ _ _ _ hv
  have p := all_above s h m
  exact ⟨p.1, p.2, by have := hg.2; simp only at this ⊢; linarith⟩
theorem arrives : Claim.arrives := by
  intro s h hs
  simp only [result, while_is_for]
  refine finds _ _ _ s.max_steps _ (by omega) ?_
  have p := all_above s h s.max_steps
  have c := converges s h s.max_steps le_rfl
  have f : (0:ℚ) < 4 ^ s.max_steps := by positivity
  have t : 0 < s.tol * s.a := mul_pos h.2.1 h.1
  exact ⟨by linarith [p.2], le_of_mul_le_mul_right (le_trans c hs) f⟩
