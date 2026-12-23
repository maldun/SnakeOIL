## Proof plan

**Goal.** Write xₙ for the n-th Newton iterate and eₙ = xₙ² − a for its error. We need eₙ · 4ⁿ ≤ e₀ for every n ≤ `max_steps`.

**Strategy: induction on `n`.** The bound `n ≤ max_steps` stays inside the induction statement, so the induction hypothesis can be applied to the smaller index.

1. **Base case (`n = 0`).** Here x₀ = `first_guess` and 4⁰ = 1, so both sides are equal. Unfolding `Iteration.seq` with `simp` closes the goal.

2. **Inductive step (`k → k+1`).**
   - From `k + 1 ≤ max_steps` we get `k ≤ max_steps`.
   - `stays_above` gives x_k > 0 and x_k² ≥ a.
   - These are exactly the hypotheses of `shrinks`, which gives e_{k+1} ≤ e_k / 4. This uses `a > 0`, the first component of `assumptions`.
   - The induction hypothesis gives e_k · 4ᵏ ≤ e₀.

3. **Combine with a `calc` chain.**

   e_{k+1} · 4^{k+1} ≤ (e_k / 4) · 4^{k+1} = e_k · 4ᵏ ≤ e₀

   The first step multiplies the `shrinks` inequality by the nonnegative number 4^{k+1}. The equality follows from `pow_succ` and `ring`.

**Technical point.** `Iteration.seq step first (k+1)` is definitionally `step (Iteration.seq step first k)`. A `show` can therefore rewrite the goal into the form that `shrinks` needs. The `let x := …` bindings are handled by stating the types of the intermediate facts explicitly.

## Lean 4 code

This replaces the final theorem; everything above it stays unchanged. I couldn't run Lean here, so it has not been compiled.

```lean4
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by
  intro self hass n
  induction n with
  | zero =>
    intro _
    simp [Iteration.seq]
  | succ k ih =>
    intro hk
    have hk' : k ≤ self.max_steps := by omega
    have ha : self.a > 0 := hass.1
    -- facts about the k-th iterate
    have hx : Iteration.seq (next_guess self) self.first_guess k > 0 ∧
        Iteration.seq (next_guess self) self.first_guess k *
          Iteration.seq (next_guess self) self.first_guess k ≥ self.a :=
      stays_above self hass k hk'
    have hprev :
        (Iteration.seq (next_guess self) self.first_guess k *
          Iteration.seq (next_guess self) self.first_guess k - self.a) * 4 ^ k
          ≤ self.first_guess * self.first_guess - self.a :=
      ih hk'
    -- abbreviate the k-th iterate
    generalize hy : Iteration.seq (next_guess self) self.first_guess k = y at hx hprev
    have hs := shrinks self ha y hx.1 hx.2
    have hstep : Iteration.seq (next_guess self) self.first_guess (k + 1)
        = self.next_guess y := by
      rw [← hy]
      rfl
    show (Iteration.seq (next_guess self) self.first_guess (k + 1) *
        Iteration.seq (next_guess self) self.first_guess (k + 1) - self.a) * 4 ^ (k + 1)
        ≤ self.first_guess * self.first_guess - self.a
    rw [hstep]
    calc (self.next_guess y * self.next_guess y - self.a) * 4 ^ (k + 1)
        ≤ ((y * y - self.a) / 4) * 4 ^ (k + 1) :=
          mul_le_mul_of_nonneg_right hs (by positivity)
      _ = (y * y - self.a) * 4 ^ k := by
          rw [pow_succ]
          ring
      _ ≤ self.first_guess * self.first_guess - self.a := hprev
```
