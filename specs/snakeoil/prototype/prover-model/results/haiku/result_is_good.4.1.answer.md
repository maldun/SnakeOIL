## Proof Plan

**Goal:** If `result self = some v`, then `v > 0`, `a ≤ v*v`, and `v*v ≤ a(1+tol)`.

**Key observations**

1. `result self` is `forLoop (good_enough self) (next_guess self) (max_steps + 1) first_guess`. So the hypothesis is a `forLoop` returning `some v`.
2. The `returned` lemma turns this into a witness: there is an `m < max_steps + 1` with `v = seq (next_guess self) first_guess m` and `good_enough self v`.
3. Since `m ≤ max_steps`, `stays_above` gives `v > 0` and `v*v ≥ a`. This supplies the lower bound `a ≤ v*v`.
4. The upper bound comes from `good_enough`. Its right conjunct says `v*v - a ≤ tol*a`, so `v*v ≤ a + tol*a = a(1+tol)`.
5. The left conjunct of `good_enough` only gives `v*v ≥ a(1-tol)`, which is weaker than what `stays_above` provides, so it is not needed.
6. `shrinks`, `converges`, and `above` are not needed. The hypothesis `tol > 0` is not needed either.

**Proof structure**

- Introduce `self`, the assumptions, the `let root`, `v`, and `h : root = some v`.
- Unfold `root` and `result` to obtain `forLoop ... = some v`. This should be definitional, so a `have ... := h` ascription should suffice.
- Destructure `assumptions` to get the positivity facts.
- Apply `returned` to get `m`, `m < max_steps + 1`, `v = seq ... m`, and `good_enough self v`.
- Derive `m ≤ max_steps` by `omega`, then apply `stays_above` at `m`.
- Substitute `v`, then close the three goals with `linarith` or `nlinarith`. Products like `a*tol` and `tol*a` are identified by linarith's normalization.

**Caveats**

- I cannot compile or run Lean in this environment, so the code below is unverified. The most likely failure points are the `let` introductions and the definitional unfolding of `result` in `h`. If either fails, `simp only [result] at h` or `show` with the explicit expression should fix it.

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
  have h : Iteration.forLoop (fun x => good_enough self x) (next_guess self)
      (self.max_steps + 1) self.first_guess = some v := hv
  obtain ⟨m, hm, hvm, hgood⟩ :=
    Iteration.returned (fun x => good_enough self x) (next_guess self)
      (self.max_steps + 1) self.first_guess v h
  have hle : m ≤ self.max_steps := by omega
  have hstay : (Iteration.seq (next_guess self) self.first_guess m > 0) ∧
      (Iteration.seq (next_guess self) self.first_guess m * Iteration.seq (next_guess self) self.first_guess m ≥ self.a) :=
    stays_above self hA m hle
  obtain ⟨_, hupper⟩ := hgood
  subst hvm
  refine ⟨hstay.1, ?_, ?_⟩
  · nlinarith [hstay.2]
  · nlinarith [hupper]

end NewtonRoot
```
