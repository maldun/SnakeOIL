## Proof plan

**What has to be shown.** If `result self = some v`, then:

1. `v > 0`
2. `self.a ≤ v * v`
3. `v * v ≤ self.a * (1 + self.tol)`

This is a statement about partial correctness: it concerns only the case where a value is returned. We therefore don't need to show that the loop finds one, so `finds`, `converges` and `shrinks` are not needed.

**Step 1: Unpack the loop result.** `result self` is by definition a `forLoop` with `max_steps + 1` iterations. Applying `Iteration.returned` gives an index `m` such that:
- `m < self.max_steps + 1`
- `v = Iteration.seq (next_guess self) self.first_guess m`
- `good_enough self v`

**Step 2: Use the invariant.** From `m < max_steps + 1` we get `m ≤ max_steps`. Then `stays_above` shows that the `m`-th iterate is positive and its square is at least `a`. Rewriting with the equation for `v` gives goals 1 and 2.

**Step 3: Get the upper bound.** The second half of `good_enough self v` is `v * v - a ≤ tol * a`. Rearranging gives `v * v ≤ a * (1 + tol)`. The product `a * tol` is treated as a single monomial, so `linarith` can close this.

**Technical points.**
- The goal and the invariant contain `let` bindings. Restating them with `show` or a typed `have` removes these.
- The predicate returned by the loop has the form `(fun x => good_enough self x) v`. A typed `have` beta-reduces it.

## Lean 4 code

Only the final theorem changes; everything above it stays as you gave it.

```lean4
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self h root v hv
  show v > 0 ∧ self.a ≤ v * v ∧ v * v ≤ self.a * (1 + self.tol)
  -- Step 1: unpack the loop result
  have hloop : Iteration.forLoop (fun x => self.good_enough x) self.next_guess
      (self.max_steps + 1) self.first_guess = some v := hv
  obtain ⟨m, hm, hvm, hgood⟩ := Iteration.returned _ _ _ _ _ hloop
  have hg : self.good_enough v := hgood
  -- Step 2: apply the invariant to the m-th iterate
  have hmle : m ≤ self.max_steps := by omega
  have hinv : Iteration.seq self.next_guess self.first_guess m > 0 ∧
      Iteration.seq self.next_guess self.first_guess m *
        Iteration.seq self.next_guess self.first_guess m ≥ self.a :=
    stays_above self h m hmle
  rw [← hvm] at hinv
  refine ⟨hinv.1, hinv.2, ?_⟩
  -- Step 3: upper bound from the stopping criterion
  have hupper : v * v - self.a ≤ self.tol * self.a := hg.2
  linarith
```

I had no way to run Lean here, so this code has not been compiled. Also, `returned` and `stays_above` are still `sorry` in your file. You described them as already proved, but as written, Lean will report that `result_is_good` depends on `sorryAx` until their proofs are filled in.
