## Proof plan

**Goal.** Every iterate `xₙ = seq (next_guess self) self.first_guess n` with `n ≤ max_steps` satisfies `xₙ > 0` and `xₙ² ≥ a`.

**Key idea.** This is a loop invariant, proved by induction on `n`.

1. **Unpack the assumptions.** We need only three of them: `a > 0`, `first_guess > 0` and `first_guess² ≥ a`.

2. **Drop the bound.** The invariant holds for every `n`, so `n ≤ max_steps` is not needed. We state an auxiliary claim `key` for all `m : ℕ`. This keeps the bound out of the induction hypothesis.

3. **Base case (`m = 0`).** `seq step first 0` reduces to `first`, so the claim is exactly the two assumptions on `first_guess`.

4. **Inductive step (`m + 1`).** `seq step first (m + 1)` reduces to `step (seq step first m)`. The given lemma `above`, applied to `xₘ`, yields both parts of the invariant. It only needs `a > 0` and `xₘ > 0`, the latter coming from the induction hypothesis.

5. **Conclude.** Apply `key n`. The `let x := ...` in the goal unfolds definitionally.

The lemma `shrinks` is not needed here, since it concerns the rate of convergence rather than the invariant.

## Lean 4 code

This replaces the final theorem; the rest of your file stays as it is.

```lean4
-- to prove:
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by
  intro self h n _
  obtain ⟨ha, _, _, hfirst, hsq⟩ := h
  have key : ∀ m : ℕ,
      Iteration.seq (next_guess self) self.first_guess m > 0 ∧
      Iteration.seq (next_guess self) self.first_guess m *
        Iteration.seq (next_guess self) self.first_guess m ≥ self.a := by
    intro m
    induction m with
    | zero => exact ⟨hfirst, hsq⟩
    | succ m ih => exact above self ha _ ih.1
  exact key n
```

I haven't compiled this, as I have no way to run Lean in this session. The helper lemmas `returned`, `finds`, `above` and `shrinks` are still `sorry` in your snippet. This proof therefore depends on `above` actually being proved, as your comments say it is.
