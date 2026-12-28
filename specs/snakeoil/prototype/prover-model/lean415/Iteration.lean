/- The library: what `for` and `iter`/`next` mean, and what holds for every iteration. Proved once. -/
namespace Iteration
variable {α : Type}
/-- The n-th value of an iteration without an end. -/
def seq (step : α → α) (first : α) : Nat → α
  | 0 => first
  | n + 1 => step (seq step first n)

/-- `for x in it: if good(x): return x` and then `return None`. -/
def forLoop (good : α → Prop) [DecidablePred good] (step : α → α) : Nat → α → Option α
  | 0, _ => none
  | left + 1, x => if good x then some x else forLoop good step left (step x)

/-- What `iter` returns: the coming value and how many are left. -/
structure It (α : Type) where
  coming : α
  left : Nat
/-- `next(it, None)`: the value and the iterator afterwards. -/
def It.next (step : α → α) : It α → Option α × It α
  | ⟨x, 0⟩ => (none, ⟨x, 0⟩)
  | ⟨x, l + 1⟩ => (some x, ⟨step x, l⟩)

/-- `while x is not None and not good(x): x = next(it, None)` and then `return x`. -/
def whileFrom (good : α → Prop) [DecidablePred good] (step : α → α) (x : Option α) (it : It α) : Option α :=
  match x with
  | none => none
  | some v => if good v then some v else whileFrom good step (it.next step).1 (it.next step).2
termination_by it.left + (if x.isSome then 1 else 0)
decreasing_by
  obtain ⟨c, l⟩ := it
  cases l <;> simp [It.next]
def whileLoop (good : α → Prop) [DecidablePred good] (step : α → α) (count : Nat) (first : α) : Option α :=
  let (x, it) := It.next step ⟨first, count⟩
  whileFrom good step x it

/-- Both ways to write the loop give the same result, for every iteration. -/
theorem while_is_for (good : α → Prop) [DecidablePred good] (step : α → α) (count : Nat) (first : α) :
    whileLoop good step count first = forLoop good step count first := by
  induction count generalizing first with
  | zero => simp [whileLoop, It.next, whileFrom, forLoop]
  | succ l ih =>
    have h := ih (step first)
    simp only [whileLoop, It.next, forLoop] at h ⊢
    rw [whileFrom, ← h]
    rfl

theorem seq_shift (step : α → α) (x : α) (n : Nat) : seq step (step x) n = seq step x (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [seq] at *; rw [ih]

/-- What the loop returns is one of the values, and it is good. -/
theorem returned (good : α → Prop) [DecidablePred good] (step : α → α) (k : Nat) (x v : α)
    (h : forLoop good step k x = some v) : ∃ m, m < k ∧ v = seq step x m ∧ good v := by
  induction k generalizing x with
  | zero => simp [forLoop] at h
  | succ k ih =>
    simp only [forLoop] at h
    split at h
    · next hg => cases h; exact ⟨0, by omega, rfl, hg⟩
    · obtain ⟨m, hm, e, hg⟩ := ih _ h
      exact ⟨m + 1, by omega, by rw [e, seq_shift], hg⟩

/-- If one of the values is good, the loop returns something. -/
theorem finds (good : α → Prop) [DecidablePred good] (step : α → α) (k m : Nat) (x : α)
    (hm : m < k) (hg : good (seq step x m)) : forLoop good step k x ≠ none := by
  induction k generalizing x m with
  | zero => omega
  | succ k ih =>
    simp only [forLoop]
    split
    · simp
    · next hn =>
      cases m with
      | zero => exact absurd hg hn
      | succ m => exact ih m (step x) (by omega) (by rw [seq_shift]; exact hg)
end Iteration
