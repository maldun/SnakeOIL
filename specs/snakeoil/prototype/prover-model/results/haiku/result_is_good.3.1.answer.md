## Proof Plan

**Key observation:** The goal splits into three claims about any output `v` of the loop: `v > 0`, `a ≤ v*v`, and `v*v ≤ a*(1+tol)`. The upper bound comes directly from the stopping condition `good_enough`. The lower bound `a ≤ v*v` cannot come from `good_enough`, which only gives `a*(1-tol) ≤ v*v`. It must come from the invariant `stays_above`, so the proof needs both.

**Step 1: Extract the witness index.** From `result self = some v` (the `let root` is definitionally `result self`), apply the already-proved `returned` with `good := good_enough self`, `step := next_guess self`, `k := self.max_steps + 1`, `x := self.first_guess`. This yields `m` with `m < max_steps + 1`, `v = seq (next_guess self) first_guess m`, and `good_enough self v`.

**Step 2: Bound the index.** From `m < max_steps + 1` get `m ≤ self.max_steps` by `omega`. This is needed to invoke `stays_above`, which only holds up to `max_steps`.

**Step 3: Positivity and lower bound.** Apply `stays_above self assumptions m` to get `seq … m > 0 ∧ seq … m * seq … m ≥ a`. Since `v = seq … m`, this gives `v > 0` and `a ≤ v*v`.

**Step 4: Upper bound.** Unfold `good_enough` (it is `@[reducible]`, so destructuring works directly) to get `-tol*a ≤ v*v - a ∧ v*v - a ≤ tol*a`. The right conjunct gives `v*v ≤ a + tol*a = a*(1+tol)`, which is linear in the monomial `a*tol`, so `nlinarith` or `linarith` closes it.

**Step 5: Assemble.** Substitute `v` using `subst`, unfold the `let` with `show`, and combine the three facts with `⟨_, _, _⟩`.

**Pitfalls to watch:**
- `stays_above` and `converges` are stated with `let x := …`. Use a type ascription (`have h : … := stays_above …`) rather than relying on `obtain` to see through the `let`.
- The `DecidablePred` instance in `returned` must match the one in `result`. Both are synthesized from `good_enough`, so they should agree. If unification fails, write the `forLoop` term explicitly with `fun x => good_enough self x`.
- `shrinks` and `converges` are not needed for this theorem.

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
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by sorry
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by sorry

-- to prove:
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self hA root v hv
  have hv' : Iteration.forLoop (fun x => good_enough self x) (next_guess self)
      (self.max_steps + 1) self.first_guess = some v := hv
  obtain ⟨m, hm, hvm, hgood⟩ := Iteration.returned (fun x => good_enough self x)
    (next_guess self) (self.max_steps + 1) self.first_guess v hv'
  have hmle : m ≤ self.max_steps := by omega
  have hstay : Iteration.seq (next_guess self) self.first_guess m > 0 ∧
      Iteration.seq (next_guess self) self.first_guess m * Iteration.seq (next_guess self) self.first_guess m ≥ self.a :=
    stays_above self hA m hmle
  obtain ⟨hpos, hsq⟩ := hstay
  obtain ⟨_, hup⟩ := hgood
  subst hvm
  show Iteration.seq (next_guess self) self.first_guess m > 0 ∧
    self.a ≤ Iteration.seq (next_guess self) self.first_guess m * Iteration.seq (next_guess self) self.first_guess m ∧
    Iteration.seq (next_guess self) self.first_guess m * Iteration.seq (next_guess self) self.first_guess m ≤ self.a * (1 + self.tol)
  refine ⟨hpos, hsq, ?_⟩
  nlinarith [hup]

end NewtonRoot
```

I have not compiled this, since I have no tool to run Lean here. The most likely failure points are the `have hv' := hv` defeq step and the `show` line, which depend on how Lean unfolds the `let` and `result`. If a step fails, the error will point to it, and the plan above describes the fallback for each.
