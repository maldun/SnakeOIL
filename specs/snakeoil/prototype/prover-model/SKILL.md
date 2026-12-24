---
name: snakeoil-method
description: Find your way from a SnakeOIL model of a method (a .pyoil file with a VerifiedSystem class) to its claims, its proofs and the reason a claim was refused. Use when asked to read, prove, repair or implement such a method.
---

# From a `.pyoil` method to its proofs

Draft for the sketch of 2026-12-23; the translator does not read this form yet. Works with any model and any tool:
everything below is a file or a command.

## 1. Read the model first
The `.pyoil` file is the source. Everything else is made from it or checked against it. Read the class in this order:

| Look for | It tells you |
|---|---|
| Fields marked `so.Input[...]` | What goes in |
| `assumptions` | What you may rely on. Nothing else is given |
| `so.Iteration(first=..., step=..., max_steps=...)` | The sequence: beginning, one step, end. The member's name is the name of the sequence |
| The method named by `step=` | The formula, the only place where it stands |
| `result` | What comes out. `None` means: not reached, and that is an answer, not a fault |
| `@so.theorem` | The claims. Each one needs a proof |

How to read a claim:
- `for x in self.guesses:` means "for every value"; `for n, x in enumerate(self.guesses):` adds "after n steps".
- `if c: assert p` means "if c holds, then p holds". Several `assert` lines are all demanded.
- `float` is an exact number in the proof. A proof says nothing about rounding.

## 2. From the model to the prover
| In the class | Lean | Rocq |
|---|---|---|
| class `NewtonRoot` | `structure NewtonRoot`, namespace `NewtonRoot` | `Record NewtonRoot` |
| field `a` | `self.a` | `a self` |
| method `next_guess(x)` | `next_guess self x` | `next_guess self x` |
| value n of `self.guesses` | `Iteration.seq (next_guess self) self.first_guess n` | `Iteration.seq (next_guess self) (first_guess self) n` |
| `for` loop in `result` | `Iteration.forLoop` | `Iteration.forLoop` |
| `while` loop with `next` | `Iteration.whileLoop` | `Iteration.whileLoop` |
| claim `converges` | `Claim.converges`, to be proved as `theorem converges : Claim.converges` | `Claim_converges`, as `Theorem converges : Claim_converges` |

To see the exact statements: `python3 gen.py lean MODEL.pyoil` (or `rocq`), in `prototype/iteration/`.

## 3. Write a proof
You may write **only the proof file**. Never change the model, a claim, the assumptions, the library or the check to get a
proof through. If a claim looks false, say so and give an example; that is a useful result.

1. **First look at what is already proved, and use it.** Read the lemmas of the library, of the proof file and of the task before
   you write a line. If one of them says what a step needs, apply it by name; do not prove it again.
2. Prove what one step does, from the formula alone, without the sequence.
3. Carry it to every step by induction over n.
4. For a claim about `result`, use the library: `while_is_for` (both loops are the same), `returned` (a result is one of
   the values and passed the test), `finds` (if a value within the steps passes, there is a result).
5. Later claims may use earlier ones.

Keep it short. If a proof grows long or tries the same tactics again and again, stop and look for a lemma you have missed.

Names you remember may be out of date. If the check says a name is unknown, trust the check and its hint, not your memory.

Not accepted: `sorry`, `Admitted`, axioms of your own, `native_decide`, switching off checks.

## 4. Check, and read the answer
`python3 check.py lean MODEL.pyoil PROOF.lean` (or `rocq`) answers for each claim:

| Answer | Look at |
|---|---|
| `proved` | Done |
| `model not read: line N` | Line N of the `.pyoil` file uses a form that is not supported |
| `proof does not compile` | The proof; or the model has changed since the proof was written |
| `takes for granted: [...]` | A gap or an axiom with that name in the proof |
| `proves something else` | The theorem has the right name but not the generated claim |
| `no proof` | A theorem with the name of the claim is missing |

The check does not notice assumptions that contradict each other: then everything can be proved. Look whether some
numbers meet all of them, or ask a solver (`prototype/newton/z3/`).

## 5. Implement from it
Build `first`, `step`, the test and the limit of steps as the class states them, and return "not reached" as such. The proof
is about the model with exact numbers: try the claims on your program with ordinary numbers as well.
