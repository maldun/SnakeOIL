## Proof plan

**Goal.** Let `x_n = seq (next_guess self) self.first_guess n`. For every `n ≤ max_steps`, show

$$(x_n^2 - a)\cdot 4^n \le x_0^2 - a.$$

**Key idea.** Each Newton step divides the error `x² − a` by at least 4 (lemma `shrinks`). Multiplying by `4^n` therefore gives a quantity that never increases, so induction on `n` works.

**Base case (`n = 0`).** `x_0 = first_guess` and `4^0 = 1`, so both sides are equal. `simp [Iteration.seq]` closes the goal.

**Inductive step (`n → n+1`).**
1. From `n + 1 ≤ max_steps` we get `n ≤ max_steps`, so the induction hypothesis applies.
2. `stays_above` gives `x_n > 0` and `x_n² ≥ a`.
3. By the definition of `seq`, `x_{n+1} = next_guess x_n`.
4. `shrinks` gives `x_{n+1}² − a ≤ (x_n² − a)/4`.
5. Chain the inequalities:

$$(x_{n+1}^2 - a)\,4^{n+1} \le \frac{x_n^2 - a}{4}\,4^{n+1} = (x_n^2 - a)\,4^n \le x_0^2 - a.$$

The first step multiplies by the nonnegative number `4^(n+1)`. The equality follows from `pow_succ` and `ring`.

**Lean details.**
- `n` must not be introduced together with its bound before the induction, so that the hypothesis keeps the form `n ≤ max_steps → …`.
- The goal contains `let` bindings, so the facts are stated with explicit types, and `change` rewrites the goal into the `next_guess` form.

## Lean 4 code

This replaces the final theorem; the rest of your file stays unchanged. I couldn't run Lean here, so it has not been compiled.

```lean4
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by
  intro self h n
  induction n with
  | zero =>
    intro _
    simp [Iteration.seq]
  | succ n ih =>
    intro hn
    have hn' : n ≤ self.max_steps := by omega
    have ha : self.a > 0 := h.1
    -- Name the n-th iterate.
    set x := Iteration.seq (next_guess self) self.first_guess n with hxdef
    -- Invariant: the iterate is positive and lies above the root.
    have hab : x > 0 ∧ x * x ≥ self.a := stays_above self h n hn'
    -- Induction hypothesis.
    have hih : (x * x - self.a) * 4 ^ n
        ≤ self.first_guess * self.first_guess - self.a := ih hn'
    -- One Newton step shrinks the error by a factor of 4.
    have hs : self.next_guess x * self.next_guess x - self.a ≤ (x * x - self.a) / 4 :=
      shrinks self ha x hab.1 hab.2
    -- Unfold one step of the iteration in the goal.
    change (self.next_guess x * self.next_guess x - self.a) * 4 ^ (n + 1)
        ≤ self.first_guess * self.first_guess - self.a
    calc (self.next_guess x * self.next_guess x - self.a) * 4 ^ (n + 1)
        ≤ ((x * x - self.a) / 4) * 4 ^ (n + 1) :=
          mul_le_mul_of_nonneg_right hs (by positivity)
      _ = (x * x - self.a) * 4 ^ n := by
          rw [pow_succ]; ring
      _ ≤ self.first_guess * self.first_guess - self.a := hih
```
