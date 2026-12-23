## Proof plan

**Goal.** Every iterate `xₙ = Iteration.seq (next_guess self) self.first_guess n`, for `n ≤ max_steps`, is positive and satisfies `xₙ² ≥ a`.

**Key idea.** This is a loop invariant, `P(x) := x > 0 ∧ x * x ≥ a`, proved by induction on `n`.

1. **Unpack the assumptions.** We only need `a > 0`, `first_guess > 0` and `first_guess² ≥ a`. The tolerance and step-count conditions play no role.

2. **Strengthen the statement.** The bound `n ≤ max_steps` is not needed, so we prove `P(xₖ)` for all `k : ℕ`. This keeps the bound out of the induction hypothesis.

3. **Base case (`k = 0`).** `x₀` reduces to `first_guess`, so `P(x₀)` is exactly the assumptions.

4. **Inductive step (`k → k+1`).** `xₖ₊₁` reduces by definition to `next_guess self xₖ`. The given lemma `above` needs only `a > 0` and `xₖ > 0`, and returns both `next_guess self xₖ > 0` and `(next_guess self xₖ)² ≥ a`. That is exactly `P(xₖ₊₁)`. The lemma `shrinks` is not needed.

5. **Conclude** by applying the general claim at `k = n`.

## Lean proof

This replaces the final theorem. The rest of your file stays unchanged.

```lean4
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by
  intro self h n _
  obtain ⟨ha, _, _, hfirst, hsq⟩ := h
  -- The invariant holds for every iterate, regardless of the step bound.
  have key : ∀ k : ℕ,
      Iteration.seq (next_guess self) self.first_guess k > 0 ∧
      Iteration.seq (next_guess self) self.first_guess k *
        Iteration.seq (next_guess self) self.first_guess k ≥ self.a := by
    intro k
    induction k with
    | zero => exact ⟨hfirst, hsq⟩
    | succ k ih => exact above self ha _ ih.1
  exact key n
```

I haven't compiled this, since I have no way to run Lean here. The proof also relies on `above`, which is still marked `sorry` in your snippet (you described it as already proved).
