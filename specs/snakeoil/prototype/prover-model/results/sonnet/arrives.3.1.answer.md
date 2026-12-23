## Proof plan

**Key idea.** The loop runs `max_steps + 1` times, so it examines the iterates with indices `0, …, max_steps`. It is enough to show that the last one, `x = seq next_guess first_guess max_steps`, passes `good_enough`. The lemma `Iteration.finds` then shows that the loop does not return `none`.

**Step 1: facts about the last iterate.** Apply the given lemmas at `n = max_steps`:
- `stays_above` gives `a ≤ x * x`.
- `converges` gives `(x * x - a) * 4 ^ max_steps ≤ first_guess² - a`.

**Step 2: upper bound.** Chain `converges` with the hypothesis of the theorem:

`(x * x - a) * 4 ^ max_steps ≤ first_guess² - a ≤ (tol * a) * 4 ^ max_steps`

Since `4 ^ max_steps > 0`, we can cancel it to get `x * x - a ≤ tol * a`.

**Step 3: lower bound.** Since `tol > 0` and `a > 0`, we have `-(tol * a) < 0 ≤ x * x - a`.

**Step 4: conclude.** Unfold `result` and apply `Iteration.finds` with `k = max_steps + 1` and `m = max_steps`, using `max_steps < max_steps + 1` and the two bounds.

No new intermediate lemmas are needed.

## Lean 4 proof

This replaces the final theorem. I couldn't run Lean here, so it has not been compiled.

```lean4
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self h hsmall
  have ha : self.a > 0 := h.1
  have htol : self.tol > 0 := h.2.1
  -- the last iterate examined by the loop
  set x := Iteration.seq (next_guess self) self.first_guess self.max_steps with hx
  have hab : x > 0 ∧ x * x ≥ self.a :=
    stays_above self h self.max_steps le_rfl
  have hconv : (x * x - self.a) * 4 ^ self.max_steps
      ≤ self.first_guess * self.first_guess - self.a :=
    converges self h self.max_steps le_rfl
  -- upper bound: cancel the positive factor 4 ^ max_steps
  have h4 : (0 : ℚ) < 4 ^ self.max_steps := by positivity
  have hup : x * x - self.a ≤ self.tol * self.a :=
    le_of_mul_le_mul_right (le_trans hconv hsmall) h4
  -- lower bound: the left side is negative, the middle is nonnegative
  have hlow : (-self.tol) * self.a ≤ x * x - self.a := by
    have hpos : 0 < self.tol * self.a := mul_pos htol ha
    rw [neg_mul]
    linarith [hab.2]
  have hgood : good_enough self x := ⟨hlow, hup⟩
  unfold result
  exact Iteration.finds (fun y => good_enough self y) (next_guess self)
    (self.max_steps + 1) self.max_steps self.first_guess
    (Nat.lt_succ_self _) hgood
```
