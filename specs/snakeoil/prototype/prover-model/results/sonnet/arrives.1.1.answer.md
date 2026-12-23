## Proof plan

**Goal.** Assume the hypotheses and the bound `g₀² − a ≤ tol · a · 4^max_steps`, where `g₀` is `first_guess`. We must show `result self ≠ none`.

**Key idea.** `result` runs `forLoop` with `max_steps + 1` iterations. By the lemma `Iteration.finds`, it suffices to find one index `m < max_steps + 1` whose iterate passes `good_enough`. The natural choice is the last one, `m = max_steps`, because the error bound is strongest there.

Let `x = seq (next_guess self) first_guess max_steps`.

1. **Stays above the root.** `stays_above` at `n = max_steps` gives `x * x ≥ a`.
2. **Lower bound of `good_enough`.** Since `tol > 0` and `a > 0`, we have `-tol * a ≤ 0 ≤ x*x − a`.
3. **Upper bound of `good_enough`.** `converges` at `n = max_steps` gives `(x*x − a) * 4^max_steps ≤ g₀² − a`. Chaining this with the hypothesis gives `(x*x − a) * 4^max_steps ≤ (tol * a) * 4^max_steps`. Since `4^max_steps > 0`, we can cancel it.
4. **Conclude.** Apply `finds` with `m = max_steps`, using `Nat.lt_succ_self` for `m < max_steps + 1`.

No new intermediate lemmas are needed.

## Lean 4 code

The helper lemmas stated as "already proved" keep their `sorry` placeholders, as in your input. Only `arrives` is proved here. I had no way to run Lean in this session, so this has not been compiled.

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
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by sorry

-- to prove:
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self hass hbound
  have ha : self.a > 0 := hass.1
  have htol : self.tol > 0 := hass.2.1
  -- facts about the last iterate
  have hx : Iteration.seq (next_guess self) self.first_guess self.max_steps > 0 ∧
      Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps ≥ self.a :=
    stays_above self hass self.max_steps le_rfl
  have hc : (Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps - self.a) *
        4 ^ self.max_steps ≤ self.first_guess * self.first_guess - self.a :=
    converges self hass self.max_steps le_rfl
  have hpow : (0 : ℚ) < 4 ^ self.max_steps := by positivity
  -- the last iterate is good enough
  have hg : good_enough self
      (Iteration.seq (next_guess self) self.first_guess self.max_steps) := by
    refine ⟨?_, ?_⟩
    · nlinarith [mul_pos htol ha, hx.2]
    · exact le_of_mul_le_mul_right (le_trans hc hbound) hpow
  -- so the loop returns something
  unfold result
  exact Iteration.finds (fun x => good_enough self x) (next_guess self)
    (self.max_steps + 1) self.max_steps self.first_guess (Nat.lt_succ_self _) hg

end NewtonRoot
```
