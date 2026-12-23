## Proof plan

**Setting.** Write $e_n = x_n^2 - a$ for the error of the $n$-th Newton iterate $x_n$ (where $x_0$ is `first_guess`, $x_{n+1}$ = `next_guess x_n`, and $a$ = `self.a`). The target says that if $e_0 \le \text{tol}\cdot a\cdot 4^N$ with $N$ = `max_steps`, then `result self ≠ none`.

**Key identity.** Since $x_{n+1} = (x_n + a/x_n)/2$,
$$e_{n+1} = x_{n+1}^2 - a = \frac{(x_n^2 - a)^2}{4x_n^2} = \frac{e_n^2}{4x_n^2}.$$

**Main steps.**

1. **Use the given lemmas.**
   - `stays_above` at $n = N$ gives $x_N > 0$ and $x_N^2 \ge a$, so $e_N \ge 0$.
   - `converges` at $n = N$ gives $e_N \cdot 4^N \le e_0$.
   - `assumptions` is destructured to obtain $a > 0$ and $\text{tol} > 0$.

2. **Upper bound on the error at step $N$.** From $e_N \cdot 4^N \le e_0 \le \text{tol}\cdot a\cdot 4^N$, divide by $4^N > 0$ to get $e_N \le \text{tol}\cdot a$. The division uses `le_of_mul_le_mul_right` with `positivity` for $4^N > 0$.

3. **Lower bound.** Since $e_N \ge 0$ and $\text{tol}\cdot a > 0$, we have $-(\text{tol}\cdot a) \le e_N$.

4. **Good-enough at step $N$.** Steps 2 and 3 give `good_enough self x_N`, which is exactly the two-sided inequality in its definition.

5. **Search finds a root.** Apply the given lemma `finds` with $k = N+1$, $m = N$ (so $m < k$ holds by `Nat.lt_succ_self`), $x = $ `first_guess`, and the good-enough fact from step 4. This yields `forLoop … (N+1) first_guess ≠ none`.

6. **Unfold `result`.** `result self` is definitionally `forLoop (good_enough self) (next_guess self) (N+1) first_guess`, so the goal closes.

**Design choices.**
- Use `set x := Iteration.seq … N` so the goal and hypotheses share one name.
- Use `linarith` for the algebraic rearrangements. Products such as $(x^2-a)\cdot 4^N$ are treated as polynomial atoms, which is enough here.
- The `arrives` statement uses `4 ^ self.max_steps` in `ℚ`, so `positivity` handles $4^N > 0$ directly.

**Caveats.** I have no Lean toolchain in this session, so the code below is unverified. The lemma name `le_of_mul_le_mul_right` has been renamed or deprecated in some Mathlib versions. If it fails, use `le_of_mul_le_mul_of_pos_right` or `nlinarith`.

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
theorem result_is_good : ∀ self : NewtonRoot, assumptions self → let root := (result self); ((∀ v : Rat, root = some v → let root := v ; ((root > 0) ∧ ((self.a) ≤ (root * root)) ∧ ((root * root) ≤ ((self.a) * (1 + (self.tol))))))) := by sorry

-- to prove:
theorem arrives : ∀ self : NewtonRoot, assumptions self → ((((((self.first_guess) * (self.first_guess)) - (self.a)) ≤ (((self.tol) * (self.a)) * (4 ^ (self.max_steps)))) → ((result self) ≠ none))) := by
  intro self hA hinit
  obtain ⟨ha, htol, _, _, _⟩ := hA
  have hstay : Iteration.seq (next_guess self) self.first_guess self.max_steps > 0 ∧
      Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps ≥ self.a :=
    stays_above self hA self.max_steps le_rfl
  have hconv : (Iteration.seq (next_guess self) self.first_guess self.max_steps *
        Iteration.seq (next_guess self) self.first_guess self.max_steps - self.a) *
        4 ^ self.max_steps ≤ self.first_guess * self.first_guess - self.a :=
    converges self hA self.max_steps le_rfl
  obtain ⟨_, hsq⟩ := hstay
  set x := Iteration.seq (next_guess self) self.first_guess self.max_steps with hx
  have h4 : (0 : ℚ) < 4 ^ self.max_steps := by positivity
  have hkey : (x * x - self.a) * 4 ^ self.max_steps ≤ (self.tol * self.a) * 4 ^ self.max_steps := by
    linarith
  have hup : x * x - self.a ≤ self.tol * self.a := le_of_mul_le_mul_right hkey h4
  have hlow : -(self.tol * self.a) ≤ x * x - self.a := by
    have := mul_pos htol ha
    linarith
  have hgood : good_enough self x := ⟨hlow, hup⟩
  have hfind := Iteration.finds (fun y => good_enough self y) (next_guess self)
    (self.max_steps + 1) self.max_steps self.first_guess (Nat.lt_succ_self _) hgood
  unfold result
  exact hfind

end NewtonRoot
```
