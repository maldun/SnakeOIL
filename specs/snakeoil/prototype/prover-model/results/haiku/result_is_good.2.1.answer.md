## Proof plan

**Goal.** If `result self = some v`, then `v > 0`, `a ≤ v*v`, and `v*v ≤ a*(1+tol)`.

**Key idea.** The statement splits into two halves, and the provided lemmas handle both:

1. **Where `v` comes from.** `result self` is `forLoop good (next_guess self) (max_steps+1) first_guess`. The lemma `Iteration.returned` says any returned value is an iterate `v = seq (next_guess self) first_guess m` with `m < max_steps + 1` and `good_enough self v`.

2. **Lower bounds (`v > 0` and `a ≤ v*v`).** Since `m ≤ max_steps`, the lemma `stays_above` applies at index `m` and gives exactly `x > 0 ∧ x*x ≥ a` for `x = seq ... m`. Rewriting `v` to that sequence term finishes these two conjuncts.

3. **Upper bound (`v*v ≤ a*(1+tol)`).** Unfolding `good_enough self v` gives `v*v - a ≤ tol*a`. Rewriting `a*(1+tol) = a + tol*a` by `ring` and applying `linarith` closes it.

**Proof structure.**
- Intro `self` and `hass`. Use `dsimp only` to zeta-reduce the outer `let root := result self`.
- Intro `v hv`, then `dsimp only` to reduce the inner `let root := v`.
- `hv : result self = some v` is definitionally `Iteration.forLoop ... = some v`, so it can be passed to `returned` directly.
- Obtain `⟨m, hm, hvm, hgood⟩` from `returned`.
- Prove `v > 0 ∧ v*v ≥ a` by rewriting with `hvm` and applying `stays_above` at `m`, with `m ≤ max_steps` from `hm` by `omega`.
- Derive the upper bound from `hgood` with `linarith`.

**Risks I'm watching.**
- The decidability instance inside `result` must match the one `returned` synthesizes for `fun x => good_enough self x`. Both come from the same elaboration, so they should agree.
- `returned` and `Iteration.forLoop` are in namespace `Iteration`, so I use full names.
- `stays_above` has a `let` in its conclusion, so I state the needed fact as a `have` with an explicit type and let `exact` handle the defeq.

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
theorem stays_above : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; ((x > 0) ∧ ((x * x) ≥ (self.a))) := by sorry
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by sorry

-- to prove:
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by
  intro self hass
  dsimp only
  intro v hv
  dsimp only
  -- hv : result self = some v, which is defeq to the forLoop equation
  have hsome : Iteration.forLoop (fun x => good_enough self x) (next_guess self)
      (self.max_steps + 1) self.first_guess = some v := hv
  obtain ⟨m, hm, hvm, hgood⟩ := Iteration.returned (fun x => good_enough self x)
    (next_guess self) (self.max_steps + 1) self.first_guess v hsome
  -- lower bounds from stays_above at index m ≤ max_steps
  have hs : v > 0 ∧ v * v ≥ self.a := by
    rw [hvm]
    exact stays_above self hass m (by omega)
  obtain ⟨hpos, hlow⟩ := hs
  have hg : -(self.tol) * self.a ≤ v * v - self.a ∧ v * v - self.a ≤ self.tol * self.a := hgood
  refine ⟨hpos, hlow, ?_⟩
  have h2 : self.a * (1 + self.tol) = self.a + self.tol * self.a := by ring
  rw [h2]
  linarith [hg.2]

end NewtonRoot
```

I have no tool to compile this here, so it is unverified. The most likely failure points are the `dsimp only` steps and the `rw [hvm]` rewrite. If either fails, `show` with the explicit goal or `simp only []` should fix it.
