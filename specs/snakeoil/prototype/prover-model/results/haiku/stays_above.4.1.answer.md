## Proof plan

**Key observation:** The hypothesis `n ≤ self.max_steps` is not needed. The invariant holds for every iterate, so the proof can establish it for all `k` and specialize at `n`.

**Invariant:** For every `k : ℕ`, let `x_k = Iteration.seq (next_guess self) self.first_guess k`. Then `x_k > 0` and `x_k * x_k ≥ self.a`.

**Strategy: induction on `k`.**

1. **Unpack the assumptions.** From `assumptions self`, extract `self.a > 0`, `self.first_guess > 0`, and `self.first_guess * self.first_guess ≥ self.a`. The `tol` and `max_steps` components are unused.

2. **Base case (`k = 0`).** `Iteration.seq step first 0` reduces definitionally to `first`, so the goal is exactly the first-guess facts from step 1.

3. **Inductive step (`k → k+1`).**
   - `Iteration.seq step first (k+1)` reduces definitionally to `step (seq step first k)`.
   - The induction hypothesis gives `x_k > 0`.
   - The already-proved lemma `above self ha x_k hx` gives `next_guess x_k > 0 ∧ next_guess x_k * next_guess x_k ≥ self.a`.
   - This is the goal after unfolding, so `exact` closes it.

4. **Handle the `let`.** After `intro self hself n _`, the goal is `let x := ...; x > 0 ∧ x * x ≥ self.a`. Lean's `let` is definitional, so `exact key n` should close it without an explicit `intro x`.

**Lemmas used:** `above` (already proved) provides the entire inductive step. `shrinks` is not needed for this claim; it is relevant to convergence, not to positivity or the lower bound.

**Risks:** The reductions of `Iteration.seq` and the `let` rely on definitional unfolding. If `exact` fails, `simp only [Iteration.seq]` or `show` with the explicit form are the fallbacks.

---

## Lean 4 code

```lean4
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by
  intro self hself n _hn
  obtain ⟨ha, _, _, hfirst, hfa⟩ := hself
  have key : ∀ k : Nat,
      Iteration.seq (next_guess self) (self.first_guess) k > 0 ∧
      Iteration.seq (next_guess self) (self.first_guess) k *
        Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a := by
    intro k
    induction k with
    | zero => exact ⟨hfirst, hfa⟩
    | succ k ih =>
      have hx : Iteration.seq (next_guess self) (self.first_guess) k > 0 := ih.1
      exact above self ha _ hx
  exact key n
```

I have not compiled this, since I have no tool to run Lean here. The proof plan above is the part I'm most confident in. If `exact above self ha _ hx` fails on the unfolding of `seq`, replacing it with `simpa only [Iteration.seq] using above self ha _ hx` is the next thing to try.
