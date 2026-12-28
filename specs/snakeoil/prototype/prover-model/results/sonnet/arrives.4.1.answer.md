## Proof plan

**Goal.** If `first_guess² - a ≤ tol · a · 4^max_steps`, then `result self ≠ none`.

**Key idea.** `result self` runs `forLoop` for `max_steps + 1` iterations. By `Iteration.finds`, it is enough to find one index `m < max_steps + 1` whose iterate is good enough. The natural choice is `m = max_steps`, the last iterate.

**Steps.** Let `x = seq (next_guess self) first_guess max_steps`.

1. **Upper bound.** `converges` at `n = max_steps` gives
   `(x² - a) · 4^max_steps ≤ first_guess² - a`.
   Chaining this with the hypothesis gives
   `(x² - a) · 4^max_steps ≤ (tol · a) · 4^max_steps`.
   Since `4^max_steps > 0`, we can cancel it to get `x² - a ≤ tol · a`.

2. **Lower bound.** `stays_above` gives `x² ≥ a`, so `x² - a ≥ 0`. Since `tol > 0` and `a > 0`, we have `-tol · a ≤ 0 ≤ x² - a`.

3. **Conclude.** Steps 1 and 2 show `good_enough self x`. Apply `Iteration.finds` with `m = max_steps`, using `max_steps < max_steps + 1`.

No new intermediate lemmas are needed.

## Lean 4 code

This replaces the final theorem. I haven't compiled it, as I have no way to run Lean here.

```lean4
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self h hbound
  have ha : self.a > 0 := h.1
  have htol : self.tol > 0 := h.2.1
  -- the last iterate
  set x := Iteration.seq (next_guess self) (self.first_guess) self.max_steps with hx
  have hconv : ((x * x) - self.a) * (4 ^ self.max_steps)
      ≤ (self.first_guess * self.first_guess) - self.a :=
    converges self h self.max_steps le_rfl
  have habove : x > 0 ∧ x * x ≥ self.a :=
    stays_above self h self.max_steps le_rfl
  have h4 : (0 : ℚ) < 4 ^ self.max_steps := by positivity
  -- the last iterate is good enough
  have hupper : x * x - self.a ≤ self.tol * self.a :=
    le_of_mul_le_mul_right (le_trans hconv hbound) h4
  have hlower : (-self.tol) * self.a ≤ x * x - self.a := by
    have hpos : 0 < self.tol * self.a := mul_pos htol ha
    have hsq : x * x ≥ self.a := habove.2
    linarith
  have hgood : good_enough self x := ⟨hlower, hupper⟩
  -- so the loop finds a value
  unfold result
  exact Iteration.finds _ _ _ self.max_steps _ (Nat.lt_succ_self _) hgood
```
