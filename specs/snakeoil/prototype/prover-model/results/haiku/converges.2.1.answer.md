## Proof plan

The claim is that the Newton iterates $x_n$ satisfy $(x_n^2 - a)\cdot 4^n \le x_0^2 - a$ for all $n \le$ `max_steps`. The proof is an induction on $n$, using the two provided lemmas as black boxes.

**Key idea.** `shrinks` gives a one-step contraction: if $x > 0$ and $x^2 \ge a$, then $y^2 - a \le (x^2 - a)/4$, where $y$ is the next iterate. Iterating this $n$ times gives a factor $4^{-n}$. Multiplying through by $4^n$ turns the bound into the stated form.

**Intermediate facts.**
1. `seq step f (k+1) = step (seq step f k)` holds by `rfl`, since `seq` is defined by structural recursion.
2. `seq step f 0 = f` holds by `rfl`.
3. For $k+1 \le$ `max_steps`, we have $k \le$ `max_steps`, so `stays_above` gives $x_k > 0$ and $x_k^2 \ge a$. The hypothesis `assumptions` supplies $a > 0$.

**Proof structure.**
- Introduce `self`, `hs : assumptions self`, and $n$, then induct on $n$, keeping the hypothesis $n \le$ `max_steps` inside the statement.
- **Base case** $n = 0$: the left side is $(f^2 - a)\cdot 1$, so the claim is an equality. `simp` closes it.
- **Inductive step** $n = k+1$:
  - The induction hypothesis (IH) gives $(x_k^2 - a)4^k \le f^2 - a$.
  - `stays_above` gives $x_k > 0$ and $x_k^2 \ge a$.
  - `shrinks` gives $x_{k+1}^2 - a \le (x_k^2 - a)/4$.
  - Multiply by $4^{k+1} > 0$. Then $(x_{k+1}^2 - a)4^{k+1} \le (x_k^2 - a)4^k \le f^2 - a$, by the IH.
- **Technical point:** the goal is a `let`. Use `dsimp only` to zeta-reduce it, and state the IH with explicit types so the `let` does not block `linarith`.

**Caveat.** I cannot run Lean in this environment, so the code below is unchecked. The most likely points of failure are the `let` handling and the `rw [hseq]` step.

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
  intro self hs n
  induction n with
  | zero =>
    intro _
    dsimp only
    simp [Iteration.seq]
  | succ k ih =>
    intro hk
    dsimp only
    have ih' : (Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k ≤ self.first_guess * self.first_guess - self.a := by
      have := ih (by omega)
      dsimp only at this
      exact this
    have hA : Iteration.seq (next_guess self) (self.first_guess) k > 0 ∧
        Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a := by
      have := stays_above self hs k (by omega)
      dsimp only at this
      exact this
    have hS := shrinks self hs.1 _ hA.1 hA.2
    have hseq : Iteration.seq (next_guess self) (self.first_guess) (k + 1)
        = next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) := rfl
    rw [hseq]
    have h1 : (next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) *
        next_guess self (Iteration.seq (next_guess self) (self.first_guess) k) - self.a) * 4 ^ (k + 1)
        ≤ ((Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k - self.a) / 4) * 4 ^ (k + 1) :=
      mul_le_mul_of_nonneg_right hS (by positivity)
    have h2 : ((Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k - self.a) / 4) * 4 ^ (k + 1)
        = (Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k - self.a) * 4 ^ k := by
      ring
    linarith

end NewtonRoot
```
