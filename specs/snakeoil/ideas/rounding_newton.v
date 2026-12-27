(* Throwaway (2026-12-27): stays_above with rounding errors, Rocq 9.3.1 with Flocq. See rounding-notes.md. *)
From Stdlib Require Import Reals Lra Lia.
From Flocq Require Import Core Relative.
Open Scope R_scope.

(* Part 1: any rounding with relative error at most u. *)
Section Any.
Variables (u a : R) (rnd : R -> R).
Hypothesis rounds : forall z, 0 <= z -> z * (1 - u) <= rnd z <= z * (1 + u).
Hypotheses (u1 : u < 1) (apos : 0 < a).

(* one step as a computer does it: division and sum are rounded, halving is exact in binary *)
Definition next (x : R) := rnd (x + rnd (a / x)) / 2.

Lemma above : forall x, 0 < x -> 0 < next x /\ a * (1 - u) ^ 3 <= next x * next x.
Proof.
  intros x xpos.
  assert (v : 0 < 1 - u) by lra.
  set (b := a * (1 - u)).
  assert (bpos : 0 < b) by (apply Rmult_lt_0_compat; lra).
  assert (ax : 0 < a / x) by (apply Rdiv_lt_0_compat; lra).
  assert (q : b / x <= rnd (a / x)).
  { replace (b / x) with (a / x * (1 - u)) by (unfold b; field; lra). apply rounds; lra. }
  assert (bx : 0 < b / x) by (apply Rdiv_lt_0_compat; lra).
  set (m := (x + b / x) / 2).
  assert (mpos : 0 < m) by (unfold m; lra).
  assert (low : m * (1 - u) <= next x).
  { unfold next, m.
    assert (h : (x + rnd (a / x)) * (1 - u) <= rnd (x + rnd (a / x))) by (apply rounds; lra).
    assert (k : (x + b / x) * (1 - u) <= (x + rnd (a / x)) * (1 - u))
      by (apply Rmult_le_compat_r; lra).
    lra. }
  assert (am : b <= m * m).
  { assert (d : m * m - b = ((x - b / x) / 2) * ((x - b / x) / 2)) by (unfold m; field; lra).
    pose proof (Rle_0_sqr ((x - b / x) / 2)) as s. unfold Rsqr in s. lra. }
  assert (p : 0 < m * (1 - u)) by (apply Rmult_lt_0_compat; lra).
  split; [lra |].
  replace (a * (1 - u) ^ 3) with (b * ((1 - u) * (1 - u))) by (unfold b; ring).
  apply Rle_trans with ((m * (1 - u)) * (m * (1 - u))).
  - replace ((m * (1 - u)) * (m * (1 - u))) with (m * m * ((1 - u) * (1 - u))) by ring.
    apply Rmult_le_compat_r; [apply Rlt_le, Rmult_lt_0_compat; lra | exact am].
  - apply Rmult_le_compat; lra.
Qed.

(* for every number of steps *)
Theorem stays_above : forall first n, 0 < first ->
  0 < Nat.iter (S n) next first /\
  a * (1 - u) ^ 3 <= Nat.iter (S n) next first * Nat.iter (S n) next first.
Proof.
  intros first n f.
  assert (pos : forall k, 0 < Nat.iter k next first).
  { induction k as [|k IH]; simpl; [exact f | apply above; exact IH]. }
  simpl. apply above, pos.
Qed.
End Any.

(* Part 2: the rounding of binary numbers with 53 bits, to nearest even, as Python floats.
   FLX: the exponent has no limits, so overflow and underflow are left out. *)
Definition rnd53 := round radix2 (FLX_exp 53) ZnearestE.
Definition u53 := bpow radix2 (-53).

Lemma u53_small : 0 < u53 < 1.
Proof.
  split; [apply bpow_gt_0 |].
  change 1 with (bpow radix2 0). apply bpow_lt. lia.
Qed.

Lemma rounds53 : forall z, 0 <= z -> z * (1 - u53) <= rnd53 z <= z * (1 + u53).
Proof.
  intros z zpos.
  assert (p53 : (0 < 53)%Z) by lia.
  pose proof (relative_error_N_FLX radix2 53 p53 (fun t => negb (Z.even t)) z) as h.
  fold ZnearestE in h. fold rnd53 in h.
  assert (e : / 2 * bpow radix2 (- (53) + 1) = u53).
  { unfold u53. rewrite bpow_plus. change (bpow radix2 1) with 2. change (- (53))%Z with (-53)%Z. field. }
  rewrite e in h.
  rewrite (Rabs_pos_eq z zpos) in h.
  apply Rabs_le_inv in h. split; lra.
Qed.

Theorem stays_above_53 : forall a first n, 0 < a -> 0 < first ->
  a * (1 - u53) ^ 3 <= Nat.iter (S n) (next a rnd53) first * Nat.iter (S n) (next a rnd53) first.
Proof.
  intros a first n apos f.
  apply (stays_above u53 a rnd53 rounds53); [apply u53_small | exact apos | exact f].
Qed.

Print Assumptions stays_above_53.
