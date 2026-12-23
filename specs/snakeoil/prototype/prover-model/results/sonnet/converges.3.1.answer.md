## Proof plan

**Goal.** Write x_n for the n-th Newton iterate and eₙ = x_n² − a for its squared error. We need to show that eₙ · 4ⁿ ≤ e₀ for all n ≤ `max_steps`.

**Key idea.** The lemma `shrinks` says each Newton step divides the error by at least 4, so eₙ · 4ⁿ never increases. This follows by induction on `n`.

**Base case (n = 0).** x₀ is `first_guess` and 4⁰ = 1, so both sides are equal.

**Inductive step (n = k + 1).**
1. From k + 1 ≤ `max_steps` we get k ≤ `max_steps`, so the induction hypothesis applies: e_k · 4ᵏ ≤ e₀.
2. `stays_above` at index k gives x_k > 0 and x_k² ≥ a. These are the preconditions of `shrinks`.
3. `shrinks` then gives e_{k+1} ≤ e_k / 4.
4. By definition, `seq step first (k+1) = step (seq step first k)`, so x_{k+1} = `next_guess x_k`.
5. Chain the inequalities:

   e_{k+1} · 4^{k+1} ≤ (e_k / 4) · 4^{k+1} = e_k · 4ᵏ ≤ e₀

   The first step multiplies by the nonnegative number 4^{k+1}. The equality follows from `pow_succ` and `ring`.

No further intermediate lemmas are needed.

## Lean 4 code

This replaces the final theorem; the rest of your file stays unchanged. I haven't compiled it, since I can't run Lean in this session.

```lean4
-- to prove:
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by
  intro self hass n hn
  have ha : self.a > 0 := hass.1
  dsimp only
  induction n with
  | zero =>
    simp [Iteration.seq]
  | succ k ih =>
    have hk : k ≤ self.max_steps := Nat.le_of_succ_le hn
    -- the invariant at step k
    have hinv := stays_above self hass k hk
    dsimp only at hinv
    -- the induction hypothesis at step k
    have ih' := ih hk
    -- name the k-th iterate
    set x := Iteration.seq (next_guess self) self.first_guess k with hx
    -- unfold one step of the iteration
    change (self.next_guess x * self.next_guess x - self.a) * 4 ^ (k + 1)
      ≤ self.first_guess * self.first_guess - self.a
    have hstep := shrinks self ha x hinv.1 hinv.2
    calc (self.next_guess x * self.next_guess x - self.a) * 4 ^ (k + 1)
        ≤ ((x * x - self.a) / 4) * 4 ^ (k + 1) :=
          mul_le_mul_of_nonneg_right hstep (by positivity)
      _ = (x * x - self.a) * 4 ^ k := by
          rw [pow_succ]
          ring
      _ ≤ self.first_guess * self.first_guess - self.a := ih'
```
