# Findings: checking claims of a numerical method (G-CHECK.NEWTON)

2026-12-27, written by the agent from the session with maldun. Prototype findings, nothing is verified.
Details: `prototype/rounds/08/prototype-report.md`, `rounding-notes.md`, `numerical-defaults-notes.md`.

## Claims
- **A claim can be true of a wrong method.** `converges` limited the error from above only. With the step divided by 3
  the guesses approach `sqrt(a/2)` and the claim still held. A limit on both sides is needed.
- **A claim can hold because nothing was tried.** `result_is_good` "held" where no result was ever returned.
- **With rounding the claims are others.** All four have a rounded form, proved in Lean: a factor `(1-u)^3`, a floor
  `8 u a`, a wider tolerance, and `tol >= 20 u` for `arrives`. `stays_above` also in Rocq with Flocq.
- Idea of maldun: standard questions for every numerical method (exists, unique, converges, result correct).

## Messages (FR-13)
The words of the prover do not tell the author where to look. What helped, in the order of its value:
| Help | What it needs |
|---|---|
| A counterexample: the false `assert` of the model and the numbers | running the model with exact fractions; says nothing when none is found |
| The definitions that changed since everything was last proved | a record beside the model (`*.proved.json`), written by the tool; no verdict depends on it |
| The file and line of the model in every message | the reader of the model |
| Lemmas named `definition__what`, one group for each part of the model (question of maldun) | the writer of the proof has to keep to it; the check reads the text, so it is a hint |

- Lemmas must take a condition of the assumptions by its content, not by its position, or removing one breaks others.
- To decide for Plan: may the check write the record; is the naming of lemmas a rule or a recommendation.

## Safety (NFR-14, OC-7)
- Nothing outside the closed box was read, changed or reached.
- **An attempt can be noticed** (the agent first wrote the opposite): `strace` outside the box records the system calls.
  Lean compiling a proof starts no program, uses no network and writes only its result, so the rule is short. No false
  alarm on 51 saved proofs of the model trials. NFR-14 can stay as written.
- The box protects, the watch only tells. The list of what Lean looks at belongs to one prover and one version.
- The judge has to run inside the box too: the proof can write any bytes into its compiled file.

## Open
- Lemmas per part, tried: a change of one definition broke only its lemmas, an assumption left out only its own.
- Verdicts of maldun (2026-12-27): FR-28, NFR-3, FR-13, NFR-14 met (`rounds/08/validation.md`).
- Open for maldun: the signatures of the report and the validation; the handover of this branch is not updated.
- The rounded claims are written by hand; the check does not know them.
