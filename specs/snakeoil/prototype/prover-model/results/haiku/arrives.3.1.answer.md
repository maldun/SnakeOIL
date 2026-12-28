## Proof plan

**Goal:** If `first_guess² - a ≤ tol · a · 4^max_steps`, then `result self ≠ none`.

**Key idea:** `result` is `forLoop` run for `max_steps + 1` iterations, so `finds` with `m = max_steps` reduces the goal to showing that the iterate `x_N = seq (next_guess self) first_guess N` (with `N = max_steps`) satisfies `good_enough`. Both bounds of `good_enough` follow from facts already proved.

**Steps:**

1. **Unpack the assumptions.** Extract `a > 0`, `tol > 0`, and `first_guess > 0` from `assumptions self`.

2. **Lower bound on the iterate.** `stays_above` at `n = N` gives `x_N > 0` and `x_N² ≥ a`. So `x_N² - a ≥ 0`, and since `tol · a ≥ 0`, we get `-(tol · a) ≤ x_N² - a`.

3. **Upper bound on the iterate.** `converges` at `n = N` gives `(x_N² - a) · 4^N ≤ first_guess² - a`. Combined with the hypothesis, `(x_N² - a) · 4^N ≤ tol · a · 4^N`. Since `4^N > 0`, cancel with `le_of_mul_le_mul_right` to get `x_N² - a ≤ tol · a`.

4. **Package `good_enough`.** Combine steps 2 and 3 into `good_enough self x_N`.

5. **Apply `finds`.** Use `finds` with `k = max_steps + 1`, `m = max_steps`, and `m < k` from `Nat.lt_succ_self`. Unfold `result` so the goal matches the `forLoop` form.

**Intermediate facts:**
- `4^N > 0` (`positivity`)
- `tol · a ≥ 0` (`mul_nonneg`)
- `-tol · a ≤ 0` (`neg_mul` plus `linarith`)

**Risks:** The `let` in the lemma statements needs to be unfolded by defeq, so I state the intermediate facts with explicit types. The `DecidablePred` instance for `good_enough` should resolve through the reducible definition, matching the instance used in `result`.

## Lean 4 proof

I have no tool access in this session, so I have not compiled this. Treat it as a careful draft and check it with `lake build` or the Lean server.

```lean4
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self hs hbound
  have ha : self.a > 0 := hs.1
  have htol : self.tol > 0 := hs.2.1
  have hstay : (Iteration.seq (next_guess self) self.first_guess self.max_steps > 0) ∧
      (Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps ≥ self.a) :=
    stays_above self hs self.max_steps le_rfl
  have hconv : (Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps - self.a) *
        (4 : ℚ) ^ self.max_steps ≤
      self.first_guess * self.first_guess - self.a :=
    converges self hs self.max_steps le_rfl
  set x := Iteration.seq (next_guess self) self.first_guess self.max_steps with hx
  have h4 : (0 : ℚ) < (4 : ℚ) ^ self.max_steps := by positivity
  have hup : x * x - self.a ≤ self.tol * self.a :=
    le_of_mul_le_mul_right (le_trans hconv hbound) h4
  have hnn : 0 ≤ x * x - self.a := by linarith [hstay.2]
  have hpos : 0 ≤ self.tol * self.a := mul_nonneg htol.le ha.le
  have hneg : -(self.tol) * self.a ≤ 0 := by
    have := mul_nonneg htol.le ha.le
    linarith [neg_mul self.tol self.a]
  have hlow : -(self.tol) * self.a ≤ x * x - self.a := by linarith
  have hg : good_enough self x := ⟨hlow, hup⟩
  unfold result
  exact finds (fun y => good_enough self y) (next_guess self) (self.max_steps + 1)
    self.max_steps self.first_guess (Nat.lt_succ_self _) hg
```

**Choices I made:**
- I used `set x := ...` rather than `generalize`, because `finds` needs the hypothesis stated in terms of `seq`, and `set` keeps that definitional link.
- I wrote `le_of_mul_le_mul_right` for the cancellation. If Mathlib has renamed or deprecated it in your version, `nlinarith` or `(mul_le_mul_right h4).mp` are the fallbacks.
