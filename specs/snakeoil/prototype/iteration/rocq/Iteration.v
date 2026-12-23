(* The library: what the two loops mean, and what holds for every iteration. Proved once. *)
From Stdlib Require Import Lia.
Lemma both_dec (P Q : Prop) : {P} + {~ P} -> {Q} + {~ Q} -> {P /\ Q} + {~ (P /\ Q)}.
Proof. tauto. Defined.

Section Loops.
Variable A : Type.
Variable P : A -> Prop.
Variable good : forall x, {P x} + {~ P x}.
Variable step : A -> A.

Fixpoint seq (first : A) (n : nat) : A :=
  match n with O => first | S n => step (seq first n) end.

(* for x in it: if good(x): return x      then: return None *)
Fixpoint forLoop (left : nat) (x : A) : option A :=
  match left with O => None | S l => if good x then Some x else forLoop l (step x) end.

(* while x is not None and not good(x): x = next(it, None); `next` is written out here *)
Fixpoint whileFrom (left : nat) (coming : A) (x : option A) : option A :=
  match x with
  | None => None
  | Some v => if good v then Some v else
      match left with O => None | S l => whileFrom l (step coming) (Some coming) end
  end.
Definition whileLoop (count : nat) (first : A) : option A :=
  match count with O => None | S l => whileFrom l (step first) (Some first) end.

Theorem while_is_for count first : whileLoop count first = forLoop count first.
Proof.
  destruct count as [|l]; [reflexivity|]. simpl. revert first.
  induction l as [|l IH]; intro x; simpl; destruct (good x); auto.
Qed.

Lemma seq_shift x n : seq (step x) n = seq x (S n).
Proof. induction n as [|n IH]; simpl in *; congruence. Qed.

Theorem returned k x v : forLoop k x = Some v -> exists m, m < k /\ v = seq x m /\ P v.
Proof.
  revert x. induction k as [|k IH]; simpl; intros x H; [discriminate|].
  destruct (good x).
  - injection H as <-. exists 0. repeat split; auto; lia.
  - destruct (IH _ H) as (m & L & E & G). exists (S m). rewrite seq_shift in E. repeat split; auto; lia.
Qed.

Theorem finds k m x : m < k -> P (seq x m) -> forLoop k x <> None.
Proof.
  revert x m. induction k as [|k IH]; intros x m L G; [lia|]. simpl.
  destruct (good x) as [|N]; [discriminate|]. destruct m as [|m]; [contradiction|].
  apply (IH _ m); [lia|]. now rewrite seq_shift.
Qed.
End Loops.
Arguments seq {A} step first n.
Arguments forLoop {A P} good step left x.
Arguments whileLoop {A P} good step count first.
