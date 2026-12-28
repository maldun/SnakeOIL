## Proof plan

The theorem needs three facts about the value `v` returned by `result self`:

1. **Membership:** `v` is one of the iterates `seq (next_guess self) first_guess m` for some `m ≤ max_steps`.
2. **Positivity and lower bound:** every iterate satisfies `x > 0` and `x * x ≥ a`. This is `stays_above`.
3. **Upper bound:** the returned value satisfies `good_enough`, whose upper half is `x * x - a ≤ tol * a`.

**Key steps:**

- **Step 1 (unfold the loop).** `result self` is definitionally `Iteration.forLoop (fun x => good_enough self x) (next_guess self) (max_steps + 1) first_guess`. Restate the hypothesis `root = some v` in this form, which is accepted by defeq.
- **Step 2 (extract the index).** Apply the already-proved `returned` lemma with `k = max_steps + 1` and `x = first_guess`. It gives `m < max_steps + 1`, `v = seq step first_guess m`, and `good v`.
- **Step 3 (bound the index).** From `m < max_steps + 1` get `m ≤ max_steps` by `omega`, which is the hypothesis `stays_above` needs.
- **Step 4 (lower bounds).** Apply `stays_above self hs m` to get `v > 0` and `v * v ≥ a`. Its body is a `let`, so reduce it with `simp only` or `dsimp only` before destructuring.
- **Step 5 (upper bound).** From `good_enough self v` take the right conjunct `v * v - a ≤ tol * a`, then conclude `v * v ≤ a * (1 + tol)` with `nlinarith` (or `linarith` after `ring_nf`).
- **Step 6 (assemble).** The goal is a `let` followed by a conjunction, so reduce it with `show` or `dsimp only`, then combine the three bounds.

**Notes:**

- The lower bound `-(tol) * a ≤ v*v - a` is not needed.
- Assumption `hs` is only used to feed `stays_above`.
- If instance synthesis for `DecidablePred (fun x => good_enough self x)` fails, add `classical` at the start of the proof.

## Lean 4 proof

I have no tool to compile this here, so it is unchecked. The steps above are the likely points of friction, and the `show` and `have ... := hv` lines are the ones to check first.

```lean4
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self hs root v hv
  have hv' : Iteration.forLoop (fun x => good_enough self x) (next_guess self)
      (self.max_steps + 1) self.first_guess = some v := hv
  obtain ⟨m, hm, hvm, hgood⟩ :=
    Iteration.returned (fun x => good_enough self x) (next_guess self)
      (self.max_steps + 1) self.first_guess v hv'
  have hg : good_enough self v := hgood
  have hpos := stays_above self hs m (by omega)
  simp only at hpos
  obtain ⟨hpos1, hpos2⟩ := hpos
  rw [hvm]
  show Iteration.seq (next_guess self) self.first_guess m > 0 ∧
    self.a ≤ Iteration.seq (next_guess self) self.first_guess m *
      Iteration.seq (next_guess self) self.first_guess m ∧
    Iteration.seq (next_guess self) self.first_guess m *
      Iteration.seq (next_guess self) self.first_guess m ≤ self.a * (1 + self.tol)
  refine ⟨hpos1, hpos2, ?_⟩
  obtain ⟨_, hup⟩ := hg
  rw [hvm] at hup
  nlinarith [hup]
```
