## Proof plan

**Goal.** Under `assumptions self` and the budget condition

$$g^2 - a \le \text{tol}\cdot a\cdot 4^{N}$$

where g = `first_guess` and N = `max_steps`, show that `result self ≠ none`.

**Key idea.** `result` runs the loop with `max_steps + 1` iterations, so it checks the iterates 0 through N. It is enough to show that the N-th iterate x_N is good enough. `Iteration.finds` with `m = max_steps` then gives the result.

**Steps.**

1. **Lower bound.** `stays_above` at n = N gives x_N² ≥ a. Since tol·a > 0, this implies −tol·a ≤ 0 ≤ x_N² − a.
2. **Upper bound.** `converges` at n = N gives (x_N² − a)·4^N ≤ g² − a. Chaining this with the budget hypothesis gives (x_N² − a)·4^N ≤ (tol·a)·4^N.
3. **Cancel the power.** Since 4^N > 0, `le_of_mul_le_mul_right` yields x_N² − a ≤ tol·a.
4. **Conclude.** Steps 1 and 3 together are exactly `good_enough self x_N`. Apply `Iteration.finds`, using N < N + 1.

No new intermediate lemmas are needed. The `let x := ...` bindings in the given theorems are handled by stating the expected types explicitly in `have`, which match by definitional unfolding.

## Lean 4 code

This replaces the final theorem; the rest of the file stays as given. I couldn't run Lean in this session, so it has not been compiled.

```lean4
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self h hbound
  -- the last iterate examined by the loop stays above the root
  have hstay : Iteration.seq (next_guess self) self.first_guess self.max_steps > 0 ∧
      Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps ≥ self.a :=
    stays_above self h self.max_steps le_rfl
  -- and its error has shrunk by a factor of at least 4 ^ max_steps
  have hconv : (Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps - self.a) *
          4 ^ self.max_steps ≤ self.first_guess * self.first_guess - self.a :=
    converges self h self.max_steps le_rfl
  have hpow : (0 : ℚ) < 4 ^ self.max_steps := by positivity
  have hupper : Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps - self.a
          ≤ self.tol * self.a :=
    le_of_mul_le_mul_right (le_trans hconv hbound) hpow
  have htol : 0 < self.tol * self.a := mul_pos h.2.1 h.1
  have hgood : good_enough self
      (Iteration.seq (next_guess self) self.first_guess self.max_steps) := by
    refine ⟨?_, hupper⟩
    rw [neg_mul]
    linarith [hstay.2]
  unfold result
  exact Iteration.finds (fun x => good_enough self x) (next_guess self)
    (self.max_steps + 1) self.max_steps self.first_guess (Nat.lt_succ_self _) hgood
```
