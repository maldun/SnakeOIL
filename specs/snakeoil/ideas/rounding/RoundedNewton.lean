import Mathlib
import Iteration
import Rounding

/- Throwaway (2026-12-27): the four claims of the square root by Newton's method, as a computer calculates it.
   Written by hand from newton_for.pyoil, not generated. See ../rounding-notes.md. -/
namespace RoundedNewton
open Rounding Iteration

variable {u a x tol first : ℚ} {rnd : ℚ → ℚ}

/-- One step: division and sum are rounded, halving is exact in binary. -/
def next (rnd : ℚ → ℚ) (a x : ℚ) : ℚ := rnd (x + rnd (a / x)) / 2

/-- The accuracy test as the model writes it, each operation rounded. -/
def good (rnd : ℚ → ℚ) (a tol x : ℚ) : Prop :=
  rnd (-tol * a) ≤ rnd (rnd (x * x) - a) ∧ rnd (rnd (x * x) - a) ≤ rnd (tol * a)

instance : DecidablePred (good rnd a tol) := fun _ => by unfold good; infer_instance

/-- The procedure: the first guess that passes the test, or nothing. -/
def root (rnd : ℚ → ℚ) (a tol first : ℚ) (maxSteps : ℕ) : Option ℚ :=
  forLoop (good rnd a tol) (next rnd a) (maxSteps + 1) first

/-! ### One step -/

theorem step_below (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hx : 0 < x) :
    0 < next rnd a x ∧ a * (1 - u) ^ 3 ≤ next rnd a x * next rnd a x := by
  have v : 0 < 1 - u := by linarith
  have q1 := lower h (z := a / x) (by positivity)
  have q0 : 0 < rnd (a / x) := lt_of_lt_of_le (mul_pos (by positivity) v) q1
  have s1 := lower h (z := x + rnd (a / x)) (by positivity)
  have y0 : 0 < next rnd a x := by
    unfold next; exact div_pos (lt_of_lt_of_le (mul_pos (by positivity) v) s1) two_pos
  set b := a * (1 - u) with hb
  have b0 : 0 < b := by positivity
  have eb : a / x * (1 - u) = b / x := by rw [hb]; ring
  set m := (x + b / x) / 2 with hm
  have low : m * (1 - u) ≤ next rnd a x := by
    have := mul_le_mul_of_nonneg_right (show x + b / x ≤ x + rnd (a / x) by linarith) v.le
    unfold next; rw [hm]; linarith
  have am : b ≤ m * m := by
    have d : m * m - b = ((x - b / x) / 2) ^ 2 := by rw [hm]; field_simp; ring
    linarith [sq_nonneg ((x - b / x) / 2)]
  have p : 0 ≤ m * (1 - u) := by positivity
  refine ⟨y0, ?_⟩
  calc a * (1 - u) ^ 3 = b * (1 - u) ^ 2 := by rw [hb]; ring
    _ ≤ m * m * (1 - u) ^ 2 := mul_le_mul_of_nonneg_right am (sq_nonneg _)
    _ = (m * (1 - u)) * (m * (1 - u)) := by ring
    _ ≤ next rnd a x * next rnd a x := mul_le_mul low low p y0.le

/-- A guess that may be a little below the root is at most that little below it. -/
theorem not_far_below (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hxa : a * (1 - u) ^ 3 ≤ x * x) :
    a * (1 - 301 / 100 * u) ≤ x * x ∧ a * (96 / 100) ≤ x * x := by
  have uu : u * u ≤ u * (1 / 100) := mul_le_mul_of_nonneg_left hu1 hu
  have c : 1 - 301 / 100 * u ≤ (1 - u) ^ 3 := by
    have : u * u * u ≤ u * u * (1 / 100) := mul_le_mul_of_nonneg_left hu1 (mul_nonneg hu hu)
    have e : (1 - u) ^ 3 = 1 - 3 * u + 3 * (u * u) - u * u * u := by ring
    rw [e]; linarith [mul_nonneg hu hu]
  have k := le_trans (mul_le_mul_of_nonneg_left c ha.le) hxa
  refine ⟨k, le_trans (mul_le_mul_of_nonneg_left ?_ ha.le) k⟩
  linarith

/-- The exact step from a guess not far below the root: the error shrinks to a quarter, up to `u * a`. -/
theorem exact_part (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hx : 0 < x) (hxa : a * (1 - u) ^ 3 ≤ x * x) :
    (x * x - a * (1 + u)) ^ 2 / (4 * (x * x)) ≤ max (x * x - a) 0 / 4 + u * a := by
  set E := max (x * x - a) 0 with hE
  have E0 : 0 ≤ E := le_max_right _ _
  have E1 : x * x - a ≤ E := le_max_left _ _
  have xx : 0 < x * x := mul_pos hx hx
  have ua : 0 ≤ u * a := mul_nonneg hu ha.le
  obtain ⟨n1, n2⟩ := not_far_below hu hu1 ha hxa
  rw [div_le_iff₀ (by positivity)]
  rcases le_total (a * (1 + u)) (x * x) with k | k
  · have s : (x * x - a * (1 + u)) ^ 2 ≤ E * (x * x) := by
      rw [sq]
      exact mul_le_mul (by linarith) (by linarith [mul_nonneg ha.le (show (0:ℚ) ≤ 1 + u by linarith)]) (by linarith) E0
    linarith [mul_nonneg ua xx.le]
  · have g : a * (1 + u) - x * x ≤ 401 / 100 * (u * a) := by linarith
    have s : (x * x - a * (1 + u)) ^ 2 ≤ (401 / 100 * (u * a)) ^ 2 := by
      rw [show (x * x - a * (1 + u)) ^ 2 = (a * (1 + u) - x * x) ^ 2 by ring]
      exact pow_le_pow_left₀ (by linarith) g 2
    have s1 : u * a ≤ a / 100 := by
      have := mul_le_mul_of_nonneg_right hu1 ha.le; linarith
    have t : (401 / 100 * (u * a)) ^ 2 ≤ u * a * (4 * (x * x)) := by
      have : u * a * (401 / 100) ^ 2 * (u * a) ≤ u * a * (401 / 100) ^ 2 * (a / 100) :=
        mul_le_mul_of_nonneg_left s1 (by positivity)
      have : u * a * (4 * (a * (96 / 100))) ≤ u * a * (4 * (x * x)) :=
        mul_le_mul_of_nonneg_left (by linarith) ua
      linarith [mul_nonneg ua ha.le]
    linarith [mul_nonneg E0 xx.le]

theorem step_error (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hx : 0 < x)
    (hxa : a * (1 - u) ^ 3 ≤ x * x) :
    max (next rnd a x * next rnd a x - a) 0 ≤ 1 / 3 * max (x * x - a) 0 + 5 * u * a := by
  have y0 := (step_below h hu hu1 ha hx).1
  have part := exact_part hu hu1 ha hx hxa
  set E := max (x * x - a) 0 with hE
  have E0 : 0 ≤ E := le_max_right _ _
  have ua : 0 ≤ u * a := mul_nonneg hu ha.le
  have q2 := upper h (z := a / x) (by positivity)
  have q0 : 0 ≤ rnd (a / x) :=
    le_trans (mul_nonneg (by positivity) (by linarith)) (lower h (z := a / x) (by positivity))
  have s2 := upper h (z := x + rnd (a / x)) (by positivity)
  set c := a * (1 + u) with hc
  have ec : a / x * (1 + u) = c / x := by rw [hc]; ring
  set m := (x + c / x) / 2 with hm
  have high : next rnd a x ≤ m * (1 + u) := by
    have := mul_le_mul_of_nonneg_right (show x + rnd (a / x) ≤ x + c / x by linarith)
      (show (0:ℚ) ≤ 1 + u by linarith)
    unfold next; rw [hm]; linarith
  have d : m * m = c + (x * x - c) ^ 2 / (4 * (x * x)) := by rw [hm]; field_simp; ring
  have mm : m * m ≤ c + E / 4 + u * a := by linarith
  have y2 : next rnd a x * next rnd a x ≤ (c + E / 4 + u * a) * (1 + u) ^ 2 := by
    calc next rnd a x * next rnd a x ≤ m * (1 + u) * (m * (1 + u)) :=
          mul_le_mul high high y0.le (le_trans y0.le high)
      _ = m * m * (1 + u) ^ 2 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right mm (sq_nonneg _)
  have uu : u * u ≤ u * (1 / 100) := mul_le_mul_of_nonneg_left hu1 hu
  have uuu : u * u * u ≤ u * u * (1 / 100) := mul_le_mul_of_nonneg_left hu1 (mul_nonneg hu hu)
  have k : (1 + u) ^ 2 ≤ 103 / 100 :=
    le_trans (pow_le_pow_left₀ (by linarith) (show 1 + u ≤ 101 / 100 by linarith) 2) (by norm_num)
  have t1 : E / 4 * (1 + u) ^ 2 ≤ E / 3 := by
    have := mul_le_mul_of_nonneg_left k (show (0:ℚ) ≤ E / 4 by positivity); linarith
  have t2 : (c + u * a) * (1 + u) ^ 2 ≤ a + 5 * u * a := by
    have f : (1 + 2 * u) * (1 + u) ^ 2 ≤ 1 + 5 * u := by
      have e : (1 + 2 * u) * (1 + u) ^ 2 = 1 + 4 * u + 5 * (u * u) + 2 * (u * u * u) := by ring
      rw [e]; linarith
    have e : (c + u * a) * (1 + u) ^ 2 = a * ((1 + 2 * u) * (1 + u) ^ 2) := by rw [hc]; ring
    have := mul_le_mul_of_nonneg_left f ha.le
    rw [e]; linarith
  have split : (c + E / 4 + u * a) * (1 + u) ^ 2 = (c + u * a) * (1 + u) ^ 2 + E / 4 * (1 + u) ^ 2 := by ring
  refine max_le ?_ (by linarith)
  linarith

/-! ### Every number of steps -/

theorem always (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hf : 0 < first)
    (hfa : a ≤ first * first) (n : ℕ) :
    0 < seq (next rnd a) first n ∧ a * (1 - u) ^ 3 ≤ seq (next rnd a) first n * seq (next rnd a) first n := by
  induction n with
  | zero =>
    have : (1 - u) ^ 3 ≤ 1 := pow_le_one₀ (by linarith) (by linarith)
    exact ⟨hf, le_trans (by simpa using mul_le_mul_of_nonneg_left this ha.le) hfa⟩
  | succ n ih => exact step_below h hu hu1 ha ih.1

theorem stays_above (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hf : 0 < first)
    (hfa : a ≤ first * first) (n : ℕ) :
    0 < seq (next rnd a) first n ∧ a * (1 - u) ^ 3 ≤ seq (next rnd a) first n * seq (next rnd a) first n :=
  always h hu hu1 ha hf hfa n

theorem converges (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (hf : 0 < first)
    (hfa : a ≤ first * first) (n : ℕ) :
    seq (next rnd a) first n * seq (next rnd a) first n - a ≤ (1 / 3) ^ n * (first * first - a) + 8 * u * a := by
  have ua : 0 ≤ u * a := mul_nonneg hu ha.le
  have key := floor (fun k => max (seq (next rnd a) first k * seq (next rnd a) first k - a) 0)
    (1 / 3) (5 * u * a) (8 * u * a) (by norm_num) (by linarith) (by linarith)
    (fun k => step_error h hu hu1 ha (always h hu hu1 ha hf hfa k).1 (always h hu hu1 ha hf hfa k).2)
    (le_max_right _ _) n
  simp only [seq] at key
  rw [max_eq_left (show 0 ≤ first * first - a by linarith)] at key
  exact le_trans (le_max_left _ _) key

/-! ### The procedure -/

theorem result_is_good (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (ht : 0 < tol)
    (hf : 0 < first) (hfa : a ≤ first * first) (maxSteps : ℕ) (value : ℚ)
    (hv : root rnd a tol first maxSteps = some value) :
    0 < value ∧ a * (1 - u) ^ 3 ≤ value * value ∧
      value * value * (1 - u) ^ 2 ≤ a * ((1 - u) + tol * (1 + u)) := by
  obtain ⟨m, _, e, hg⟩ := returned _ _ _ _ _ hv
  have p := always h hu hu1 ha hf hfa m
  rw [← e] at p
  refine ⟨p.1, p.2, ?_⟩
  have v : 0 < 1 - u := by linarith
  have ta : 0 ≤ tol * a := (mul_pos ht ha).le
  have t := le_trans hg.2 (upper h ta)
  have s := lower h (z := value * value) (mul_self_nonneg _)
  -- the rounded square is not much above `a`
  have sa : (rnd (value * value) - a) * (1 - u) ≤ tol * a * (1 + u) := by
    rcases le_total 0 (rnd (value * value) - a) with k | k
    · exact le_trans (lower h k) t
    · exact le_trans (mul_nonpos_of_nonpos_of_nonneg k v.le) (mul_nonneg ta (by linarith))
  have := mul_le_mul_of_nonneg_right s v.le
  nlinarith

theorem arrives (h : Rounds u rnd) (hu : 0 ≤ u) (hu1 : u ≤ 1 / 100) (ha : 0 < a) (ht : 0 < tol)
    (htu : 20 * u ≤ tol) (hf : 0 < first) (hfa : a ≤ first * first) (maxSteps : ℕ)
    (enough : first * first - a ≤ tol * a / 2 * 3 ^ maxSteps) :
    root rnd a tol first maxSteps ≠ none := by
  refine finds _ _ _ maxSteps _ (by omega) ?_
  have p := always h hu hu1 ha hf hfa maxSteps
  have c := converges h hu hu1 ha hf hfa maxSteps
  set y := seq (next rnd a) first maxSteps with hy
  have ta : 0 < tol * a := mul_pos ht ha
  have ua : 0 ≤ u * a := mul_nonneg hu ha.le
  have uta : 20 * (u * a) ≤ tol * a := by
    have := mul_le_mul_of_nonneg_right htu ha.le; linarith
  have head : (1 / 3) ^ maxSteps * (first * first - a) ≤ tol * a / 2 := by
    have k := mul_le_mul_of_nonneg_left enough (show (0:ℚ) ≤ (1 / 3) ^ maxSteps by positivity)
    have one : ((1 / 3 : ℚ)) ^ maxSteps * 3 ^ maxSteps = 1 := by rw [← mul_pow]; norm_num
    have e : (1 / 3 : ℚ) ^ maxSteps * (tol * a / 2 * 3 ^ maxSteps) = tol * a / 2 := by
      linear_combination (tol * a / 2) * one
    linarith
  have hi : y * y - a ≤ 9 / 10 * (tol * a) := by linarith
  have lo : -(301 / 100 * (u * a)) ≤ y * y - a := by
    have := (not_far_below hu hu1 ha p.2).1; linarith
  have s1 := lower h (z := y * y) (mul_self_nonneg _)
  have s2 := upper h (z := y * y) (mul_self_nonneg _)
  have yy : y * y ≤ a + 9 / 10 * (tol * a) := by linarith
  have uyy : u * (y * y) ≤ u * a + 9 / 1000 * (tol * a) := by
    have := mul_le_mul_of_nonneg_left yy hu
    have := mul_le_mul_of_nonneg_right hu1 ta.le
    nlinarith
  -- the difference the computer forms before it rounds it
  have d : |rnd (y * y) - a| ≤ 96 / 100 * (tol * a) := by
    rw [abs_le]; constructor <;> linarith
  have r : |rnd (rnd (y * y) - a)| ≤ tol * a * (1 - u) := by
    refine le_trans (size h _) (le_trans (mul_le_mul_of_nonneg_right d (by linarith)) ?_)
    have := mul_le_mul_of_nonneg_left hu1 ta.le
    nlinarith
  obtain ⟨r1, r2⟩ := abs_le.mp r
  have low := upper_neg h (z := -tol * a) (by linarith)
  have high := lower h ta.le
  exact ⟨by linarith, le_trans r2 high⟩

#print axioms stays_above
#print axioms converges
#print axioms result_is_good
#print axioms arrives
end RoundedNewton
