## Proof plan

**Key observation:** the invariant holds for every `n`, so the bound `n ≤ self.max_steps` is never needed. The proof is a single induction on `n`, strengthened to hold for all `n`.

**Strengthened claim:** for all `k : ℕ`, with `x_k = seq (next_guess self) first_guess k`, we have `x_k > 0 ∧ x_k * x_k ≥ a`.

**Step 1: Unpack the hypotheses.** From `assumptions self`, extract `a > 0`, `first_guess > 0`, and `first_guess * first_guess ≥ a`. The `tol` and `max_steps` conditions are unused.

**Step 2: Base case (`k = 0`).** `seq _ first 0` reduces definitionally to `first_guess`, so the base case is exactly the hypotheses `first_guess > 0` and `first_guess² ≥ a`.

**Step 3: Inductive step (`k → k+1`).** Unfold `seq` at `k+1` to get `next_guess self (x_k)`. The induction hypothesis gives `x_k > 0`, which is the only premise `above` needs. The lemma `above` then gives `next_guess x_k > 0 ∧ next_guess x_k * next_guess x_k ≥ a`, which is exactly the goal. Note that `above` does not require `x_k² ≥ a` as an input, so the invariant re-establishes itself through `above` alone.

**Step 4: Conclude.** Specialize the strengthened claim to `k = n`. The `let x := ...` in the goal is definitionally the same term, so `exact` closes it.

**Lean-specific risks:**
- `assumptions` is `@[reducible]`, so `unfold` or direct destructuring should work. I'll `unfold` first to be safe.
- Unfolding `seq` at a successor should use the equation lemma (`rw [Iteration.seq]`) or definitional unfolding through `exact`.
- The unused `n ≤ max_steps` hypothesis will produce a linter warning, which is harmless.

## Lean 4 code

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
  intro self hA n _hn
  unfold assumptions at hA
  obtain ⟨ha, _htol, _hms, hf, hfa⟩ := hA
  have key : ∀ k : ℕ,
      Iteration.seq (next_guess self) self.first_guess k > 0 ∧
      Iteration.seq (next_guess self) self.first_guess k * Iteration.seq (next_guess self) self.first_guess k ≥ self.a := by
    intro k
    induction k with
    | zero => exact ⟨hf, hfa⟩
    | succ k ih =>
      rw [Iteration.seq]
      exact above self ha _ ih.1
  exact key n

end NewtonRoot
```

**Caveat:** I have no tools in this session, so I could not compile this or check it against Mathlib. The plan is verified by reasoning only. If Lean reports an error, the most likely spots are the `rw [Iteration.seq]` step (replace with `simp only [Iteration.seq]` or `show`) and the `exact key n` step against the `let` goal (add `intro x` first if needed).
