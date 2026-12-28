## Proof Plan

**Goal:** If `g² - a ≤ tol·a·4^N` (where `g = first_guess` and `N = max_steps`), then `result self ≠ none`.

**Key idea:** Show that the iterate at index `N` is already "good enough," then use `finds` to conclude that the loop returns something. The loop runs `N + 1` times, so index `m = N < N + 1` is reachable.

**Step 1: Choose the witness index.** Take `m = N = max_steps`. This satisfies `N < N + 1`.

**Step 2: Lower bound on the good-enough condition.** `stays_above` at `n = N` gives `x_N > 0` and `x_N² ≥ a`, so `x_N² - a ≥ 0`. Since `tol > 0` and `a > 0`, `-(tol·a) < 0 ≤ x_N² - a`. This is a `nlinarith`/`linarith` step with `mul_pos`.

**Step 3: Upper bound on the good-enough condition.** `converges` at `n = N` gives `(x_N² - a)·4^N ≤ g² - a`. Combined with the hypothesis `g² - a ≤ tol·a·4^N`, we get `(x_N² - a)·4^N ≤ tol·a·4^N`. Since `4^N > 0`, cancel it with `le_of_mul_le_mul_right` to get `x_N² - a ≤ tol·a`.

**Step 4: Assemble `good_enough`.** Steps 2 and 3 give `good_enough self x_N`.

**Step 5: Apply `finds`.** With `k = N + 1`, `m = N`, `x = first_guess`, and `step = next_guess self`, `finds` yields `forLoop good step (N+1) g ≠ none`. Unfolding `result` makes this exactly the goal.

**Lemmas used:** `stays_above`, `converges`, `Iteration.finds`, `le_of_mul_le_mul_right`, `positivity` (for `4^N > 0`), `mul_pos`, `nlinarith`/`linarith`.

**Risks:** The `let` in the statements of `stays_above` and `converges` needs a `simp only` or `intro` to unfold. The `DecidablePred` instance for `good_enough` should be inferred the same way in `result` and in `finds`. Anonymous-constructor syntax on a `@[reducible]` definition may need `unfold good_enough` first.

## Lean 4 Proof

I have no tool to compile this here, so it is unchecked.

```lean4
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self hA hbound
  obtain ⟨ha, htol, _, _, _⟩ := hA
  have hst := stays_above self ⟨ha, htol, by assumption, by assumption, by assumption⟩ self.max_steps le_rfl
  have hcv := converges self ⟨ha, htol, by assumption, by assumption, by assumption⟩ self.max_steps le_rfl
  simp only at hst hcv
  set x := Iteration.seq (next_guess self) self.first_guess self.max_steps with hx
  obtain ⟨_, hge⟩ := hst
  have h4 : (0:ℚ) < (4:ℚ) ^ self.max_steps := by positivity
  -- Upper bound: (x*x - a) * 4^N ≤ tol*a*4^N, then cancel 4^N
  have hup : x * x - self.a ≤ self.tol * self.a := by
    have h' : (x * x - self.a) * (4:ℚ) ^ self.max_steps ≤ (self.tol * self.a) * (4:ℚ) ^ self.max_steps :=
      le_trans hcv hbound
    exact le_of_mul_le_mul_right h' h4
  -- Lower bound: x*x - a ≥ 0 ≥ -(tol*a)
  have hlow : -(self.tol * self.a) ≤ x * x - self.a := by
    nlinarith [mul_pos htol ha]
  have hgood : good_enough self x := by
    unfold good_enough
    exact ⟨hlow, hup⟩
  have hfind := Iteration.finds (fun y => good_enough self y) (next_guess self)
    (self.max_steps + 1) self.max_steps self.first_guess (Nat.lt_succ_self _) hgood
  unfold result
  exact hfind
```

**Notes on the code:**
- `stays_above` and `converges` are applied with the `assumptions` conjunction rebuilt from its components, in case the anonymous-constructor form for `assumptions` needs it. The `obtain` on `hA` consumes the original, so the rebuild uses `by assumption`. If that fails, `hA` should be used directly, and the `obtain` can be moved after these two `have`s.
- `hgood` is stated with `good_enough` in its unfolded form. If `unfold` fails on a `@[reducible]` def, `show` with the explicit conjunction works as a fallback.
