## Proof plan

**Goal.** Writing `xₙ` for the `n`-th Newton iterate and `g` for `first_guess`, show that for every `n ≤ max_steps`:

$$(x_n^2 - a)\cdot 4^n \le g^2 - a$$

**Key idea.** Each Newton step shrinks the error `x² − a` by at least a factor of 4, and the factor `4ⁿ` exactly compensates for this. So the quantity `(xₙ² − a)·4ⁿ` never increases, and we can use induction on `n`.

**Lemmas used** (given as already proved):
- `stays_above`: for `n ≤ max_steps`, `xₙ > 0` and `xₙ² ≥ a`.
- `shrinks`: if `x > 0` and `x² ≥ a`, then `next(x)² − a ≤ (x² − a)/4`.

**Structure.**
1. **Base case `n = 0`.** `x₀ = g` and `4⁰ = 1`, so both sides are equal.
2. **Inductive step `n → n+1`.**
   - From `n + 1 ≤ max_steps` we get `n ≤ max_steps`. This lets us apply both the induction hypothesis and `stays_above` at `n`.
   - `shrinks` then gives `xₙ₊₁² − a ≤ (xₙ² − a)/4`.
   - Chain the inequalities:

     (xₙ₊₁² − a)·4ⁿ⁺¹ ≤ ((xₙ² − a)/4)·4ⁿ⁺¹ = (xₙ² − a)·4ⁿ ≤ g² − a

**Lean details.**
- `n` must stay quantified together with its bound `n ≤ max_steps` during induction, so the bound is introduced inside each case.
- `seq step first (n+1)` is definitionally `step (seq step first n)`, so `show` can rewrite the goal into that form.
- Stating the type of `hs` and `ih'` explicitly removes the `let` binding.

## Lean code

This goes in place of the final theorem. I couldn't run Lean here, so it has not been compiled.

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
    -- invariant at step n
    have hs : Iteration.seq (next_guess self) self.first_guess n > 0 ∧
        Iteration.seq (next_guess self) self.first_guess n *
          Iteration.seq (next_guess self) self.first_guess n ≥ self.a :=
      stays_above self h n hn'
    -- induction hypothesis without the `let`
    have ih' : (Iteration.seq (next_guess self) self.first_guess n *
          Iteration.seq (next_guess self) self.first_guess n - self.a) * 4 ^ n
        ≤ self.first_guess * self.first_guess - self.a :=
      ih hn'
    -- unfold one step of the iteration in the goal
    show (self.next_guess (Iteration.seq (next_guess self) self.first_guess n) *
          self.next_guess (Iteration.seq (next_guess self) self.first_guess n) - self.a) * 4 ^ (n + 1)
        ≤ self.first_guess * self.first_guess - self.a
    -- abbreviate the n-th iterate
    generalize Iteration.seq (next_guess self) self.first_guess n = y at hs ih' ⊢
    have hstep := shrinks self ha y hs.1 hs.2
    calc (self.next_guess y * self.next_guess y - self.a) * 4 ^ (n + 1)
        ≤ ((y * y - self.a) / 4) * 4 ^ (n + 1) :=
          mul_le_mul_of_nonneg_right hstep (by positivity)
      _ = (y * y - self.a) * 4 ^ n := by
          rw [pow_succ]
          ring
      _ ≤ self.first_guess * self.first_guess - self.a := ih'
```
