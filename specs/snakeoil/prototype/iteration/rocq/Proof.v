From Stdlib Require Import Reals Lra Lia Psatz.
Require Import Iteration Model.
Open Scope R_scope.

Lemma above s x : a s > 0 -> x > 0 -> next_guess s x > 0 /\ next_guess s x * next_guess s x >= a s.
Proof.
  intros Ha Hx. unfold next_guess. split.
  - assert (0 < a s / x) by (apply Rdiv_lt_0_compat; lra). lra.
  - assert (E : (x + a s / x) / 2 * ((x + a s / x) / 2) - a s = Rsqr ((x * x - a s) / x / 2))
      by (unfold Rsqr; field; lra).
    pose proof (Rle_0_sqr ((x * x - a s) / x / 2)). lra.
Qed.

Lemma shrinks s x : x > 0 -> x * x >= a s -> a s > 0 ->
  next_guess s x * next_guess s x - a s <= (x * x - a s) / 4.
Proof.
  intros Hx H Ha. unfold next_guess.
  assert (E : (x + a s / x) / 2 * ((x + a s / x) / 2) - a s = (x * x - a s) / 4 * (1 - a s / (x * x)))
    by (field; lra).
  assert (0 < a s / (x * x)) by (apply Rdiv_lt_0_compat; nra). rewrite E. nra.
Qed.

Lemma all_above s n : assumptions s ->
  let x := seq (next_guess s) (first_guess s) n in x > 0 /\ x * x >= a s.
Proof.
  intros (Ha & _ & _ & H0 & H1). induction n as [|n [IH _]]; simpl; [split; assumption|]. now apply above.
Qed.

Theorem stays_above : Claim_stays_above.
Proof. intros s H n _. now apply all_above. Qed.

Theorem converges : Claim_converges.
Proof.
  intros s H n _. induction n as [|n IH]; simpl; [lra|].
  destruct (all_above s n H) as [P Q]. destruct H as (Ha & _). simpl in IH.
  pose proof (shrinks s _ P Q Ha). assert (0 < 4 ^ n) by (apply pow_lt; lra). nra.
Qed.

Theorem result_is_good : Claim_result_is_good.
Proof.
  intros s H root v E. unfold root, result in E. rewrite ?while_is_for in E.
  destruct (returned _ _ _ _ _ _ _ E) as (m & _ & -> & _ & G).
  destruct (all_above s m H). simpl in *. repeat split; lra.
Qed.

Theorem arrives : Claim_arrives.
Proof.
  intros s H E. unfold result. rewrite ?while_is_for. apply finds with (m := max_steps s); [lia|].
  destruct (all_above s (max_steps s) H) as [P Q].
  pose proof (converges s H (max_steps s) (le_n _)) as C. simpl in C.
  destruct H as (Ha & Ht & _). assert (0 < 4 ^ max_steps s) by (apply pow_lt; lra).
  split; [nra|]. apply Rmult_le_reg_r with (4 ^ max_steps s); lra.
Qed.

(* Not a claim of the model: about the root itself, which needs real numbers. *)
Theorem near_the_root s v : assumptions s -> result s = Some v ->
  sqrt (a s) <= v <= sqrt (a s) * (1 + tol s).
Proof.
  intros H E. destruct (result_is_good s H v E) as (P & L & U). destruct H as (Ha & Ht & _).
  pose proof (sqrt_sqrt (a s) ltac:(lra)). pose proof (sqrt_lt_R0 (a s) Ha).
  assert (forall p q, 0 < p -> 0 < q -> p * p <= q * q -> p <= q) as M by (intros; nra).
  split; apply M; try nra.
Qed.
