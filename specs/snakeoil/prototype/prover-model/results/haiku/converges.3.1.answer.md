## Proof plan

**Goal.** For every `n ≤ max_steps`, with `x_n = seq (next_guess self) first_guess n`, show `(x_n² − a)·4ⁿ ≤ first_guess² − a`.

**Key idea.** Each Newton step shrinks the error `x² − a` by a factor of at least 4, using `shrinks`. Iterating gives the factor `4ⁿ`. The hypothesis `stays_above` ensures `shrinks` applies at every step.

**Structure.**

1. **Induction on `n`.** Generalize over `n` with the hypothesis `n ≤ max_steps` in the statement. Introduce `self` and `hself` first, since they stay fixed.

2. **Base case `n = 0`.** `seq ... 0 = first_guess` and `4⁰ = 1`, so the inequality is `(x₀² − a)·1 ≤ x₀² − a`. This closes by `simp`.

3. **Inductive step `n = k + 1`.**
   - From `k + 1 ≤ max_steps` get `k ≤ max_steps`, so the induction hypothesis (IH) applies.
   - From `stays_above` at `k`, get `x_k > 0` and `x_k² ≥ a`.
   - From `shrinks` at `x_k`, get `x_{k+1}² − a ≤ (x_k² − a)/4`. Here `x_{k+1} = next_guess x_k` holds by `rfl`, since `seq` recurses on the left.
   - Multiply by 4 to get `4(x_{k+1}² − a) ≤ x_k² − a`.
   - Multiply by `4ᵏ ≥ 0` (`mul_le_mul_of_nonneg_left`).
   - Rewrite `4^(k+1) = 4ᵏ·4` and chain with the IH: `(x_{k+1}² − a)·4^(k+1) ≤ (x_k² − a)·4ᵏ ≤ x₀² − a`. The last step is `nlinarith`/`linarith` over the polynomial atoms.

4. **Technical points.**
   - The conclusions of `stays_above` and `converges` are `let`-expressions. Use `dsimp only` after `intro` to reduce them, and use type ascriptions to pass the IH and the invariant across.
   - `hself.1` extracts `a > 0` from `assumptions` (a reducible conjunction). If that projection fails to elaborate, use `obtain`/`unfold assumptions at hself` instead.

## Lean 4 proof

I could not compile this in the current environment (no build tools are available here), so please run it through Lean before relying on it.

```lean4
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by
  intro self hself n
  have ha : self.a > 0 := hself.1
  induction n with
  | zero =>
    intro _
    simp [Iteration.seq]
  | succ k ih =>
    intro hk
    have hk' : k ≤ self.max_steps := Nat.le_of_succ_le hk
    have IH : (Iteration.seq (next_guess self) self.first_guess k * Iteration.seq (next_guess self) self.first_guess k - self.a) * (4 ^ k)
        ≤ self.first_guess * self.first_guess - self.a := ih hk'
    have hab : Iteration.seq (next_guess self) self.first_guess k > 0 ∧
        Iteration.seq (next_guess self) self.first_guess k * Iteration.seq (next_guess self) self.first_guess k ≥ self.a :=
      stays_above self hself k hk'
    obtain ⟨hpos, hsq⟩ := hab
    have hs := shrinks self ha _ hpos hsq
    have hstep : Iteration.seq (next_guess self) self.first_guess (k + 1)
        = next_guess self (Iteration.seq (next_guess self) self.first_guess k) := rfl
    have h4 : 4 * (next_guess self (Iteration.seq (next_guess self) self.first_guess k)
          * next_guess self (Iteration.seq (next_guess self) self.first_guess k) - self.a)
        ≤ Iteration.seq (next_guess self) self.first_guess k * Iteration.seq (next_guess self) self.first_guess k - self.a := by
      linarith
    have hpow : (0 : ℚ) ≤ 4 ^ k := by positivity
    have key := mul_le_mul_of_nonneg_left h4 hpow
    dsimp only
    rw [hstep, pow_succ]
    nlinarith [key, IH]
```

**Choices I made:** I used `nlinarith` rather than a hand-written `calc` for the final step, since it avoids needing exact normal forms for the powers of 4. If it fails, replacing the last line with an explicit `calc` using `ring` for the rearrangements is the fallback.
