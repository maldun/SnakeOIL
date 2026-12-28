## Proof Plan

**Key observation:** The bound `n ≤ self.max_steps` is never used. The invariant holds for every `n`, so the proof is a plain induction on `n`.

**Invariant:** For `x_n = seq (next_guess self) first_guess n`, prove `x_n > 0 ∧ x_n * x_n ≥ a`.

**Steps:**

1. **Unpack the assumptions.** `assumptions self` is a conjunction. Extract `a > 0`, `first_guess > 0`, and `first_guess * first_guess ≥ a`. The `tol` and `max_steps` conjuncts are unused.

2. **Clean up the goal.** The statement begins with `let x := ...`. `dsimp only` zeta-reduces it. Clear the unused hypothesis `n ≤ max_steps` before inducting so the induction hypothesis is stated for all `k`.

3. **Base case (`n = 0`).** `seq _ first 0` reduces definitionally to `first_guess`, so the goal is exactly the first two assumptions.

4. **Inductive step (`n = k + 1`).**
   - The induction hypothesis gives `x_k > 0` and `x_k² ≥ a`.
   - `seq f first (k+1)` unfolds to `next_guess self x_k`.
   - The already-proved lemma `above` applied to `x_k > 0` gives exactly `next_guess self x_k > 0 ∧ (next_guess self x_k)² ≥ a`.

5. **Lemmas used.** Only `above` is needed. `shrinks` is not required for this invariant; it would matter for convergence.

**Risks:** `obtain` on the `@[reducible]` predicate `assumptions` may need an explicit `unfold`. The `seq` reductions rely on definitional unfolding, which `simp only [Iteration.seq]` makes explicit.

## Lean 4 Code

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

namespace Iteration
/-- The n-th value of an iteration. -/
def seq {α : Type} (step : α → α) (first : α) : ℕ → α
  | 0 => first
  | n + 1 => step (seq step first n)
/-- `for x in it: if good(x): return x`, then `return None`. -/
def forLoop {α : Type} (good : α → Prop) [DecidablePred good] (step : α → α) : ℕ → α → Option α
  | 0, _ => none
  | left + 1, x => if good x then some x else forLoop good step left (step x)
-- already proved, may be used:
theorem returned {α : Type} (good : α → Prop) [DecidablePred good] (step : α → α) (k : ℕ) (x v : α)
    (h : forLoop good step k x = some v) : ∃ m, m < k ∧ v = seq step x m ∧ good v := by sorry
theorem finds {α : Type} (good : α → Prop) [DecidablePred good] (step : α → α) (k m : ℕ) (x : α)
    (hm : m < k) (hg : good (seq step x m)) : forLoop good step k x ≠ none := by sorry
end Iteration
structure NewtonRoot where
  a : Rat
  first_guess : Rat
  tol : Rat
  max_steps : Nat

namespace NewtonRoot

@[reducible]
def assumptions (self : NewtonRoot) : Prop := (((self.a) > 0) ∧ ((self.tol) > 0) ∧ ((self.max_steps) ≥ 0) ∧ ((self.first_guess) > 0) ∧ (((self.first_guess) * (self.first_guess)) ≥ (self.a)))

def next_guess (self : NewtonRoot) (x : Rat) : Rat := ((x + ((self.a) / x)) / 2)

@[reducible]
def good_enough (self : NewtonRoot) (x : Rat) : Prop := (((-(self.tol)) * (self.a)) ≤ ((x * x) - (self.a)) ∧ ((x * x) - (self.a)) ≤ ((self.tol) * (self.a)))

def result (self : NewtonRoot) : Option Rat := Iteration.forLoop (fun x => (good_enough self x)) (next_guess self) (self.max_steps + 1) (self.first_guess)

open Iteration

-- already proved, may be used:
theorem above (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) :
    s.next_guess x > 0 ∧ s.next_guess x * s.next_guess x ≥ s.a := by sorry
theorem shrinks (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) (hxa : x * x ≥ s.a) :
    s.next_guess x * s.next_guess x - s.a ≤ (x * x - s.a) / 4 := by sorry

-- to prove:
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by
  intro self hself n _hn
  clear _hn
  unfold assumptions at hself
  obtain ⟨ha, _, _, hfg, hfa⟩ := hself
  dsimp only
  induction n with
  | zero =>
    simp only [Iteration.seq]
    exact ⟨hfg, hfa⟩
  | succ k ih =>
    obtain ⟨hpos, _⟩ := ih
    simp only [Iteration.seq]
    exact above self ha _ hpos

end NewtonRoot
```

**Note:** I have not compiled this. I had no way to run Lean here, so please check it in your environment. If `simp only [Iteration.seq]` does not unfold as expected, `show` with the explicit expression or `rfl`-based rewriting will work as a fallback.
