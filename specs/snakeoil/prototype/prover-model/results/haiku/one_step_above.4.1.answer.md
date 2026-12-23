## Proof Plan

Let $t = a/x$ and $y = (x + t)/2$. The goal is:
1. $y > 0$
2. $y^2 \ge a$

**Key identity.** Since $x \cdot t = a$, we have $(x+t)^2 - 4a = (x+t)^2 - 4xt = (x-t)^2$. So
$$y^2 - a = \left(\frac{x-t}{2}\right)^2 \ge 0.$$
This is the core of the argument: the AM-GM-style step is an exact square.

**Steps.**
1. **Positivity of $t$.** Since $a > 0$ and $x > 0$, $t = a/x > 0$ (`div_pos`).
2. **Positivity of $y$.** $x > 0$ and $t > 0$ give $x + t > 0$, so $y > 0$. This is linear in the atoms $x$ and $t$, so `linarith` suffices.
3. **Cancellation fact.** Derive $x \cdot (a/x) = a$ from $x \neq 0$, using `field_simp`.
4. **Square inequality.** Feed `sq_nonneg (x - a/x)` and the cancellation fact to `nlinarith`. After ring normalization, $y^2 - a = (x-t)^2/4 + (xt - a)$, and the last term is zero by step 3.

**Design choice.** Abstracting $a/x$ as an atom with a multiplicative relation avoids `field_simp` on the main goal, which tends to produce brittle normal forms.

## Lean 4 Proof

```lean4
import Mathlib
import Aesop

set_option maxHeartbeats 400000

open BigOperators Real Nat Topology Rat

theorem one_step_above (a x : ℚ) (ha : a > 0) (hx : x > 0) :
    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a := by
  have hx0 : x ≠ 0 := ne_of_gt hx
  have htpos : a / x > 0 := div_pos ha hx
  have ht : x * (a / x) = a := by
    field_simp
  constructor
  · linarith
  · nlinarith [sq_nonneg (x - a / x), ht]
```

I have not compiled this, since I have no way to run Lean in this session. The riskiest line is `ht`: if `field_simp` leaves a goal such as `x * a = a * x`, closing it with `ring` after `field_simp` should fix it. Running `lake build` or the Lean REPL on this file would confirm it.
