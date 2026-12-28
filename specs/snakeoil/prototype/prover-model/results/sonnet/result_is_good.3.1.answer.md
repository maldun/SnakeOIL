## Proof plan

The theorem is a **partial correctness** statement: *if* `result` returns `some v`, then `v` is a good approximation of √a. We don't need to show that the loop terminates with a value, so `finds`, `shrinks` and `converges` are not needed.

**Step 1: Locate the returned value.** `result self` is a `forLoop` with fuel `max_steps + 1`. Applying `Iteration.returned` to `result self = some v` gives an index `m` such that:
- `m < max_steps + 1`,
- `v = Iteration.seq (next_guess self) first_guess m`,
- `good_enough self v`.

**Step 2: Apply the invariant.** Since `m ≤ max_steps`, `stays_above` shows that the `m`-th iterate, which is `v`, satisfies:
- `v > 0`,
- `v * v ≥ a`.

These are the first two goals.

**Step 3: Get the upper bound.** The second half of `good_enough` says `v * v - a ≤ tol * a`. Rearranging gives `v * v ≤ a * (1 + tol)`, which `linarith` can prove.

**Lean details**
- The goal and `stays_above` contain `let` bindings. I handle them with `intro`, `change`, `dsimp only` and explicit type ascriptions.
- `hg` may appear as an unreduced lambda application, so I restate it in its unfolded form.

## Lean 4 code

This replaces the final theorem. The rest of the file stays as given.

```lean4
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self h root v hv
  -- expose the loop behind `result`
  change result self = some v at hv
  unfold result at hv
  -- Step 1: the returned value is some iterate that passed the test
  obtain ⟨m, hm, hv', hg⟩ := Iteration.returned _ _ _ _ _ hv
  have hm' : m ≤ self.max_steps := by omega
  -- Step 2: invariant for that iterate
  have hs : Iteration.seq (next_guess self) self.first_guess m > 0 ∧
      Iteration.seq (next_guess self) self.first_guess m *
        Iteration.seq (next_guess self) self.first_guess m ≥ self.a :=
    stays_above self h m hm'
  rw [← hv'] at hs
  -- Step 3: unfold the stopping criterion
  have hg' : (-(self.tol)) * self.a ≤ v * v - self.a ∧
      v * v - self.a ≤ self.tol * self.a := hg
  dsimp only
  refine ⟨hs.1, hs.2, ?_⟩
  linarith [hg'.2]
```

I couldn't compile this because I have no tool for running Lean here. The result also depends on the lemmas you supplied, which are still stated with `sorry`.
