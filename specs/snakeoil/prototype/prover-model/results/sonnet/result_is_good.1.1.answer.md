## Proof plan

**Goal.** Whenever `result self = some v`, show three things:

1. `v > 0`
2. `self.a ≤ v * v`
3. `v * v ≤ self.a * (1 + self.tol)`

**Key idea.** `result` is a `forLoop` that returns the first iterate passing `good_enough`. A returned value therefore has two properties:

- It passed the test, which gives the upper bound (3).
- It is some iterate `seq next_guess first_guess m` with `m ≤ max_steps`. The invariant `stays_above` then gives (1) and (2).

**Steps.**

1. **Unfold the result.** Introduce the variables and restate the hypothesis `root = some v` as an equation about `Iteration.forLoop`. The two are definitionally equal.
2. **Invert the loop.** Apply `Iteration.returned` to get `m` such that:
   - `m < self.max_steps + 1`
   - `v = Iteration.seq self.next_guess self.first_guess m`
   - `good_enough self v`
3. **Apply the invariant.** From `m < max_steps + 1` we get `m ≤ max_steps`. So `stays_above` gives positivity and `v * v ≥ a` for the `m`-th iterate, which is `v`.
4. **Get the upper bound.** The second half of `good_enough` is `v * v - a ≤ tol * a`. Rearranged, this is `v * v ≤ a * (1 + tol)`, which `linarith` can close.

No new intermediate lemmas are needed. `converges` and `shrinks` would only matter for showing that the loop returns *some* value, which this theorem does not claim.

## Lean 4 code

This replaces the final theorem:

```lean4
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self hself root v hv
  change v > 0 ∧ self.a ≤ v * v ∧ v * v ≤ self.a * (1 + self.tol)
  -- Step 1: restate the hypothesis in terms of the loop
  have hloop : Iteration.forLoop (fun x => self.good_enough x) self.next_guess
      (self.max_steps + 1) self.first_guess = some v := hv
  -- Step 2: the returned value is a good iterate
  obtain ⟨m, hm, hvm, hgood⟩ := Iteration.returned _ _ _ _ _ hloop
  -- Step 3: invariant for the m-th iterate
  have hm' : m ≤ self.max_steps := by omega
  have hinv : Iteration.seq self.next_guess self.first_guess m > 0 ∧
      Iteration.seq self.next_guess self.first_guess m *
        Iteration.seq self.next_guess self.first_guess m ≥ self.a :=
    stays_above self hself m hm'
  rw [← hvm] at hinv
  -- Step 4: the upper bound comes from the stopping criterion
  obtain ⟨_, hupper⟩ := hgood
  refine ⟨hinv.1, hinv.2, ?_⟩
  linarith
```

I couldn't compile this because I have no way to run code in this session. The proof also relies on `returned` and `stays_above`, which are stated with `sorry` in your snippet. I used them as already proved, as your comment indicates.
