# Throwaway experiment: from the claim to the procedure (2026-12-23)

Explore of G-CHECK.NEWTON. No code is taken over into `src`. Findings and open decisions:
`goals/G-CHECK.NEWTON/explore-findings.md`. Follows `prototype/theorem/`.

| File | What |
|---|---|
| `newton_method.pyoil` | Inputs, result, assumptions, sequence, procedure and four claims in one class (does not translate) |
| `gen.py` | Writes the definitions and claims for Lean; refuses every other form |
| `Proof.lean` | The proofs, written by the agent |
| `check.sh`, `Judge.lean` | Compiles the proof in a box, replays it in the kernel, compares it with the generated claims |
| `attack.py` | Planted faults and dishonest proofs (about 12 s) |
| `Loop.lean` | Form B: a loop with variables of its own, and the proof that it equals the sequence (written by hand) |
| `z3/` | Can the assumptions be met? The steps of the proofs as questions to z3 |
| `try_floats.py`, `stub/` | Runs the claims with fractions and floats; needs Python 3.12 |
| `form_a_sequence.sysml`, `form_b_loop.sysml` | SysML by hand, accepted by the pilot 2026-09.1 |

Run here: `./check.sh newton_method.pyoil Proof.lean`, `python3 attack.py`, `z3 z3/assume_ok.smt2`,
`python3.12 try_floats.py`. Needs `lean`, `leanchecker`, `z3` and `bwrap`.
