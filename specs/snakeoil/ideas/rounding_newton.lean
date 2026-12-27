-- Throwaway (2026-12-27): stays_above with rounding errors, Lean 4.15 with Mathlib. See rounding-notes.md.
import Mathlib

/-- Any rounding with relative error at most `u`. Nothing else is assumed about it. -/
def Rounds (u : ℚ) (rnd : ℚ → ℚ) : Prop := ∀ z : ℚ, 0 ≤ z → z * (1 - u) ≤ rnd z ∧ rnd z ≤ z * (1 + u)

/-- One step as a computer does it: division and sum are rounded (halving is exact in binary). -/
def next (rnd : ℚ → ℚ) (a x : ℚ) : ℚ := rnd (x + rnd (a / x)) / 2

theorem above (u a x : ℚ) (rnd : ℚ → ℚ) (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u < 1) (ha : 0 < a) (hx : 0 < x) :
    0 < next rnd a x ∧ a * (1 - u) ^ 3 ≤ next rnd a x * next rnd a x := by
  have v : 0 < 1 - u := by linarith
  have hq := (h (a / x) (by positivity)).1
  have b : 0 < a * (1 - u) := by positivity
  have e : a / x * (1 - u) = a * (1 - u) / x := by ring
  rw [e] at hq
  have q0 : 0 < rnd (a / x) := lt_of_lt_of_le (by positivity) hq
  have hs := (h (x + rnd (a / x)) (by positivity)).1
  set m := (x + a * (1 - u) / x) / 2 with hm
  have m0 : 0 < m := by positivity
  have low : m * (1 - u) ≤ next rnd a x := by
    unfold next
    have : (x + a * (1 - u) / x) * (1 - u) ≤ (x + rnd (a / x)) * (1 - u) :=
      mul_le_mul_of_nonneg_right (by linarith) v.le
    rw [hm]; linarith
  have am : a * (1 - u) ≤ m * m := by
    have d : m * m - a * (1 - u) = ((x - a * (1 - u) / x) / 2) ^ 2 := by rw [hm]; field_simp; ring
    nlinarith [sq_nonneg ((x - a * (1 - u) / x) / 2)]
  have p : 0 < m * (1 - u) := by positivity
  refine ⟨lt_of_lt_of_le p low, ?_⟩
  calc a * (1 - u) ^ 3 = a * (1 - u) * (1 - u) ^ 2 := by ring
    _ ≤ m * m * (1 - u) ^ 2 := mul_le_mul_of_nonneg_right am (sq_nonneg _)
    _ = (m * (1 - u)) * (m * (1 - u)) := by ring
    _ ≤ next rnd a x * next rnd a x := mul_le_mul low low p.le (le_trans p.le low)

/-- For every number of steps. -/
theorem stays_above (u a first : ℚ) (rnd : ℚ → ℚ) (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u < 1) (ha : 0 < a)
    (hf : 0 < first) (n : ℕ) : 0 < (next rnd a)^[n + 1] first ∧
      a * (1 - u) ^ 3 ≤ (next rnd a)^[n + 1] first * (next rnd a)^[n + 1] first := by
  have pos : ∀ k, 0 < (next rnd a)^[k] first := by
    intro k
    induction k with
    | zero => simpa using hf
    | succ k ih => rw [Function.iterate_succ_apply']; exact (above u a _ rnd h hu hu1 ha ih).1
  rw [Function.iterate_succ_apply']
  exact above u a _ rnd h hu hu1 ha (pos n)

#print axioms stays_above
