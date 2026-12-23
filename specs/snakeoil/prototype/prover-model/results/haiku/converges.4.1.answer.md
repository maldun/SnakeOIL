## Proof plan

**Mathematical idea.** Write $x_n$ for `seq (next_guess self) first_guess n` and $a$ for `self.a`. The claim is $(x_n^2 - a)\cdot 4^n \le x_0^2 - a$, which says the error $e_n = x_n^2 - a$ shrinks by a factor of at least 4 per step. This follows from the given lemma `shrinks` by induction.

**Key steps.**

1. **Induction on $n$, with the bound carried along.** The statement is `n ≤ max_steps → ...`. We induct on $n$ and keep the hypothesis $n \le$ `max_steps` in the inductive step, since `stays_above` needs it to guarantee $x_n > 0$ and $x_n^2 \ge a$.

2. **Base case $n = 0$.** `seq _ _ 0` reduces to `first_guess`, and $(x_0^2 - a)\cdot 4^0 = x_0^2 - a$, so the inequality holds with equality.

3. **Inductive step $n = k+1$.**
   - From $k+1 \le$ `max_steps`, get $k \le$ `max_steps`, so the induction hypothesis applies.
   - Apply `stays_above` to get $y := x_k > 0$ and $y^2 \ge a$.
   - Apply `shrinks` to get $\text{next\_guess}(y)^2 - a \le (y^2 - a)/4$.
   - Unfold `seq` at $k+1$ so the goal is in terms of $\text{next\_guess}(y)$.
   - Use $4^{k+1} = 4^k \cdot 4$. Multiply the `shrinks` inequality by $4\cdot 4^k \ge 0$ to get $(\text{next\_guess}(y)^2 - a)\cdot 4^{k+1} \le (y^2 - a)\cdot 4^k$.
   - Combine with the induction hypothesis $(y^2-a)\cdot 4^k \le x_0^2 - a$ and finish with `linarith`.

4. **Lean mechanics.**
   - `intro` the `self`, the assumptions, and `n` first, then induct on `n`.
   - Use `dsimp only` (or `intro` followed by unfolding) to eliminate the `let`.
   - Destructure `assumptions` with `obtain`, which gives `a > 0` for `shrinks`.
   - State intermediate `have` types explicitly so the `let`-wrapped results from `stays_above` and `shrinks` are used cleanly.
   - Provide the product inequality with `mul_le_mul_of_nonneg_right` and close the identity $(y^2-a)/4 \cdot 4^k\cdot 4 = (y^2-a)\cdot 4^k$ with `ring`.

## Lean code

I have no tool to compile this here, so it is unverified. The most likely failure points are the `let` unfolding and the final `linarith` step, which may need `nlinarith` instead.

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
  intro self hA n
  obtain ⟨ha, _htol, _hms, _hf, _hfa⟩ := hA
  induction n with
  | zero =>
    intro _
    simp [Iteration.seq]
  | succ k ih =>
    intro hk
    have hkle : k ≤ self.max_steps := by omega
    have IH := ih hkle
    have hpos : Iteration.seq (next_guess self) (self.first_guess) k > 0 ∧
        Iteration.seq (next_guess self) (self.first_guess) k * Iteration.seq (next_guess self) (self.first_guess) k ≥ self.a :=
      stays_above self ⟨ha, _htol, _hms, _hf, _hfa⟩ k hkle
    dsimp only
    rw [Iteration.seq]
    set y := Iteration.seq (next_guess self) (self.first_guess) k with hy
    have hyp : y > 0 := hpos.1
    have hya : y * y ≥ self.a := hpos.2
    have shrink := shrinks self ha y hyp hya
    have hP : (0 : ℚ) ≤ 4 ^ k := by positivity
    have h1 : (next_guess self y * next_guess self y - self.a) * (4 ^ k * 4)
        ≤ (y * y - self.a) / 4 * (4 ^ k * 4) :=
      mul_le_mul_of_nonneg_right shrink (by positivity)
    have h2 : (y * y - self.a) / 4 * (4 ^ k * 4) = (y * y - self.a) * 4 ^ k := by ring
    rw [pow_succ]
    linarith [h1, h2, IH]

end NewtonRoot
```
