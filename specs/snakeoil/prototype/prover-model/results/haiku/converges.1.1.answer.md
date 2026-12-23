## Proof plan

**Goal:** For every admissible `self` and every `n ≤ max_steps`, with `x_n = seq (next_guess self) first_guess n`, show `(x_n² − a)·4ⁿ ≤ first_guess² − a`.

**Key idea:** Induction on `n`. Each Newton step shrinks the error `x² − a` by a factor of at least 4 (`shrinks`), so the scaled error `(x² − a)·4ⁿ` is non-increasing. The invariant `x_n > 0` and `x_n² ≥ a` (`stays_above`) supplies the hypotheses `shrinks` needs at every step.

**Structure:**

1. **Generalize the induction.** Prove `∀ n, n ≤ max_steps → P n` by `induction n`, carrying the bound `n ≤ max_steps` in the motive. Intro `self` and the assumptions first, since they are fixed throughout.

2. **Base case `n = 0`.** `seq _ _ 0` reduces to `first_guess` by definition, and `4⁰ = 1`, so the inequality is reflexive. `simp [Iteration.seq]` should close it.

3. **Inductive step `n = k+1`.**
   - *Unfold:* `seq step first (k+1) = step (seq step first k)` holds by `rfl`, so the goal becomes a statement about `next_guess self y`, where `y = x_k`.
   - *Side conditions:* `stays_above` gives `y > 0` and `y² ≥ a` because `k ≤ max_steps`. `assumptions` gives `a > 0`.
   - *Contraction:* `shrinks` gives `(next y)² − a ≤ (y² − a)/4`.
   - *Scale:* multiply both sides by `4^(k+1) > 0` using `mul_le_mul_of_nonneg_right`.
   - *Rewrite:* `((y² − a)/4)·4^(k+1) = (y² − a)·4^k`, by `pow_succ` and `ring`.
   - *Close:* the induction hypothesis gives `(y² − a)·4^k ≤ first² − a`. Chain the three inequalities with `calc`.

4. **Technical points.**
   - `let` in the statements: `dsimp only` or `simp` zeta-reduces them. Type ascriptions on `have` also work by definitional unfolding.
   - `assumptions` is a `def`, so extract `a > 0` with `unfold assumptions at h` before `.1`.
   - Use `omega` for the `k ≤ max_steps` side goals from `k+1 ≤ max_steps`.

**Intermediate lemmas:** none beyond the provided `shrinks` and `stays_above`. The rest is arithmetic.

**Caveat:** I have no tool access here, so I have not compiled this. Treat it as a careful draft and check it with `lake build` or the Lean server.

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

-- to prove:
theorem converges : ∀ self : NewtonRoot, assumptions self → ∀ n : Nat, n ≤ self.max_steps → let x := Iteration.seq (next_guess self) (self.first_guess) n; (((((x * x) - (self.a)) * (4 ^ n)) ≤ (((self.first_guess) * (self.first_guess)) - (self.a)))) := by
  intro self h n
  induction n with
  | zero =>
    intro _
    simp [Iteration.seq]
  | succ k ih =>
    intro hk
    have ha : self.a > 0 := by
      unfold assumptions at h
      exact h.1
    have hp : Iteration.seq (next_guess self) (self.first_guess) k > 0 ∧
        Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a :=
      stays_above self h k (by omega)
    have ih' : (Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k ≤
        self.first_guess * self.first_guess - self.a :=
      ih (by omega)
    have hsucc : Iteration.seq (next_guess self) (self.first_guess) (k + 1) =
        next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) := rfl
    dsimp only
    rw [hsucc]
    obtain ⟨hy_pos, hy_sq⟩ := hp
    have hs := shrinks self ha _ hy_pos hy_sq
    have h4 : (0 : ℚ) < 4 ^ (k + 1) := by positivity
    have step1 := mul_le_mul_of_nonneg_right hs h4.le
    have step2 : ((Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k - self.a) / 4) * 4 ^ (k + 1) =
        (Iteration.seq (next_guess self) (self.first_guess) k *
          Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k := by
      rw [pow_succ]
      ring
    calc (next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) *
            next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) - self.a) * 4 ^ (k + 1)
        ≤ ((Iteration.seq (next_guess self) (self.first_guess) k *
            Iteration.seq (next_guess self) (self.first_guess) k - self.a) / 4) * 4 ^ (k + 1) := step1
      _ = (Iteration.seq (next_guess self) (self.first_guess) k *
            Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k := step2
      _ ≤ self.first_guess * self.first_guess - self.a := ih'

end NewtonRoot
```

I haven't compiled this, so there may be small elaboration issues (most likely in the `dsimp only` / `rw [hsucc]` step or the `calc` term matching). If it fails, the first place to look is whether the goal after `dsimp only` still displays `seq … (k+1)` in the form `hsucc` expects.
