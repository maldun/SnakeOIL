## Proof plan

**Goal.** For every `n ≤ max_steps`, the `n`-th Newton iterate `x` satisfies `x > 0` and `x * x ≥ a`.

**Key idea.** The property `P(x) := x > 0 ∧ x * x ≥ a` is a loop invariant:

- **It holds initially.** The assumptions give `first_guess > 0` and `first_guess * first_guess ≥ a`.
- **It is preserved by one step.** The lemma `above` says that if `a > 0` and `x > 0`, then `next_guess x` satisfies `P`. Only the positivity part of the induction hypothesis is needed here.

**Structure.**

1. Introduce the variables and unpack `assumptions` to get `a > 0`, `first_guess > 0` and `first_guess² ≥ a`.
2. Prove an auxiliary statement `key : ∀ k, P (seq next_guess first_guess k)` by induction on `k`. The bound `k ≤ max_steps` plays no role, so leaving it out keeps the induction hypothesis free of side conditions.
   - `zero`: `seq step first 0` reduces to `first`.
   - `succ k`: `seq step first (k+1)` reduces to `step (seq step first k)`, so `above` applies directly.
3. Apply `key n`. The `let x := …` in the goal is definitionally equal to the substituted expression.

The lemma `shrinks` is not needed.

## Lean code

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
  intro self h n _
  obtain ⟨ha, _, _, hfirst, hsq⟩ := h
  have key : ∀ k : Nat,
      Iteration.seq (next_guess self) self.first_guess k > 0 ∧
      Iteration.seq (next_guess self) self.first_guess k *
        Iteration.seq (next_guess self) self.first_guess k ≥ self.a := by
    intro k
    induction k with
    | zero => exact ⟨hfirst, hsq⟩
    | succ k ih => exact above self ha _ ih.1
  exact key n

end NewtonRoot
```

I couldn't run Lean in this session, so this code has not been compiled. The `sorry`s in `returned`, `finds`, `above` and `shrinks` are the ones you supplied as already proved. The new proof of `stays_above` adds none.
