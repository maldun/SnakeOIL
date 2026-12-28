# Top-Level Specification, addendum: what a calculation guarantees, and whether it is proved

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-23
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`: new item FR-28. The rules come from maldun's answers in chat on 2026-12-22, the wording is the agent's. After the signature it is merged into `top-level-spec.md`. Merged on 2026-12-23.

Approved by: owner

## 1. New text
- FR-28: The system shall let people state what a calculation guarantees, and shall show for each such claim whether it was proved by a proof that a machine has checked.
  - Outcome: Given a method for the square root with the claim that its error shrinks with every step, when the model is checked together with a valid proof, then the claim is shown as proved, with everything that was assumed; given the same claim marked as proved but without a valid proof, then the run stops with a message that names the claim and the reason; and given a claim that only refers to a publication, then it is shown as stated, not as proved.

## 2. Reasons
| Question | Answer |
|---|---|
| Why a new item? | FR-6 is about rules that contradict each other, FR-7 about states. Neither covers what a calculation guarantees |
| Why does a publication not count as a proof? | It is not as strict as a proof a machine can check; it is treated like a promise (maldun) |
| Why does the run stop? | A claim marked as proved must not pass without a proof (maldun) |
| Why "everything that was assumed"? | Tried on 2026-12-22: a prover accepted a false claim without an error, because the proof file simply assumed it |

## 3. What it touches
| Item | Effect |
|---|---|
| FR-21 (code that is not checked states its promise) | Unchanged. A helper function without a proof falls under it |
| FR-22 (promises of imported definitions) | Unchanged. It already tells checked from only stated |
| FR-27 (the core runs nothing) | Unchanged: checking a proof is a step of its own, not part of the translation |
| NFR-3 (no output that looks valid) | Unchanged; the stop of the run follows from it |
| G-CHECK, G-CHECK.NEWTON | FR-28 comes into their scope; NEWTON has FR-7 in scope only until then |
| All other goals | FR-28 is entered as "out" when it is merged |

## 4. Not part of it
- Which prover is used, and how the claims are written: decided in G-CHECK.NEWTON.
- Rounding: a proof may be about exact numbers. The result has to say so, because that belongs to what was assumed.
