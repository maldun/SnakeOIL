## Proof plan

**Goal.** If `result self = some v`, then:
1. `v > 0`
2. `self.a ≤ v * v`
3. `v * v ≤ self.a * (1 + self.tol)`

**Key idea.** The loop only returns a value that is an iterate of `next_guess` and passes the `good_enough` test. The first two claims follow from the iterate property, and the third follows from the test.

**Steps.**

1. **Unfold the statement.** Introduce `self`, the assumptions, the `let`-bound `root`, `v` and the equation. Restate the equation as a `forLoop` result.

2. **Characterise the returned value.** `Iteration.returned` gives an index `m` with:
   - `m < self.max_steps + 1`
   - `v = Iteration.seq (next_guess self) self.first_guess m`
   - `good_enough self v`

3. **Use the invariant.** Since `m < max_steps + 1`, we have `m ≤ max_steps`. So `stays_above` gives `v > 0` and `v * v ≥ self.a`.

4. **Upper bound.** The second half of `good_enough` says `v * v - a ≤ tol * a`. Rearranged, this is `v * v ≤ a * (1 + tol)`, which `linarith` can prove.

No new intermediate lemmas are needed. `shrinks` and `converges` would matter for showing that the loop returns *some* value, but this theorem does not ask for that.

## Lean 4 code

This replaces the final theorem. The rest of your file stays as it is. I had no way to run Lean here, so it has not been compiled.

```lean4
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self h root v hv
  -- Restate the goal and hypothesis without the `let` bindings
  change v > 0 ∧ self.a ≤ v * v ∧ v * v ≤ self.a * (1 + self.tol)
  change Iteration.forLoop (fun x => good_enough self x) (next_guess self)
    (self.max_steps + 1) self.first_guess = some v at hv
  -- The returned value is an iterate that passes the test
  obtain ⟨m, hm, hvm, hg⟩ := Iteration.returned _ _ _ _ _ hv
  change good_enough self v at hg
  -- Every iterate within the step budget is positive and lies above the root
  have hs : v > 0 ∧ v * v ≥ self.a := by
    rw [hvm]
    exact stays_above self h m (by omega)
  refine ⟨hs.1, hs.2, ?_⟩
  -- The upper bound comes from the stopping criterion
  have hhi : v * v - self.a ≤ self.tol * self.a := hg.2
  linarith
```

The proof relies on `returned` and `stays_above`, which your file states with `sorry` and marks as already proved. Its full soundness therefore depends on those proofs.
