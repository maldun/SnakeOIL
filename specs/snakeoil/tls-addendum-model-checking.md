# Top-Level Specification, addendum: a part that checks claims, and safety while it does

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-24
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`, gate of Explore for G-CHECK.NEWTON. Drafted by the agent. Merged into `top-level-spec.md` and `architecture.sysml` on 2026-12-24.

Approved by: Mal'Dun Finsterschreck, 2026-12-24

## What you decide here
| # | Question | Proposal | Where |
|---|---|---|---|
| 1 | New part "Model checking" in the overall architecture? | yes | section 1 |
| 2 | Does it get the understood model from the Core, or read the model itself? | from the Core | section 2 |
| 3 | New item NFR-14: a proof can do no harm while it is checked? | yes | section 3 |
| 4 | A prototype before Plan? | yes, a small one: round 08 | section 5 |

The signature above approves 1 to 3 as proposed. Question 4 is decided by signing `prototype/rounds/08/run.md`, or by saying no.

## 1. The new part
FR-28 has no part that answers for it. Section 4.3 of the top-level spec names "Model checking" as a later part, to be drawn when its goal starts.

| Part | Responsibility | Gets | Gives | State |
|---|---|---|---|---|
| Model checking | Finds out which claims of a model hold, and says what each answer rests on; changes neither the model nor the result | the understood model, evidence (a proof) | findings for each claim, problems | new (first form in `prototype/iteration/`) |

```text
Core ── understood model ──> Model checking <── evidence ── author (written by anyone, never trusted)
                              │         ^
                              │ claim, evidence
                              v         │ judgement
                             Prover (outside of SnakeOIL)
Model checking ── findings ──> author          Model checking ── problems ──> Messages
```

- **The prover is outside**, like the official tool behind the Reference check. SnakeOIL offers the border and no prover of its own (maldun, 2026-12-23).
- **Who writes a proof is outside too:** the author, or an assistant such as MIACode. The versions of provers are managed there (maldun, 2026-12-24).
- **It answers for** FR-28 now, and for FR-6 and FR-7 when their goals start. FR-22 (promises of imported definitions) stays open until G-IMPORT.PROMISE.
- **Untrusted input also enters here:** evidence is foreign code (section 3).
- The first level then has 7 parts, which is the limit. The Way back (FR-8) needs a new look at the cut when its goal starts.

## 2. Alternatives
| Cut | Easy | Hard | Decision |
|---|---|---|---|
| **Model checking gets the understood model from the Core** | The model is read once. What is proved is what is translated | The Core gives away something new, which has to be defined exactly in Plan | recommended |
| Model checking reads the plain model itself | No new border in the Core; the prototype works like this | Two readers can understand the same text differently. Then a claim is proved about something else than the result, and nobody notices | not recommended |
| Checking inside the Core | One part less | The Core "never runs anything" (FR-27); checking a proof runs foreign code | not recommended |

## 3. New item: safety while a proof is checked
NFR-13 is only about Python code of a model. A proof is foreign code as well: in the trials a planted proof file tried to overwrite the generated model and to read the home folder. Only the closed box of the prototype stopped it. No requirement asks for that box.

- NFR-14 (Safety): Checking a proof cannot read or change anything that was not given for the check, and a proof cannot change the claim it is meant to prove or the judgement about it.
  - Outcome: Given a proof that tries to read a file of the user, to reach the network, or to replace the claim by an easier one, when it is checked, then the claim is not shown as proved, the user is told so, and nothing outside the check has changed.

Number: NFR-12 is reserved for distribution (G-CONCEPT.DIST). NFR-14 comes into the scope of G-CHECK and G-CHECK.NEWTON, and is "out" for all other goals.

## 4. New scenario and risks
- AC-6: A programmer describes the square root by Newton's method with its claims and puts the proofs beside it. They check the model and see each claim as proved, what was assumed, and that this holds for exact numbers. They change the formula and check again: the run stops and names the claims whose proof no longer fits.

| Risk / question | Impact | Mitigation / owner |
|---|---|---|
| R-18: Models, provers and their libraries only fit together in certain versions; a proof may fail after an update although nothing in the model changed | Medium: FR-28 | The finding names what it was checked with; versions are managed by MIACode |
| R-19: A claim holds for exact numbers and fails on a computer through rounding | High: FR-28 | The finding says so; the claims are also tried with ordinary numbers (OC-5 of NEWTON). A proof about rounding is a goal of its own |
| R-20: Assumptions nobody can meet make every claim provable | High: FR-28, NFR-3 | Checked by itself before any claim counts (OC-4 of NEWTON) |
| R-21: The official tool calls every requirement true, also a wrong one (seen 2026-12-24) | Medium: NFR-3 | Its answer about a requirement is never shown as a finding |
| OQ-20: What is the output called in the result, where `result` already has a meaning? | Low | RESOLVED 2026-12-24 by maldun: the author gives it a name. Open for Plan: how the author marks it, and the message when the name is taken |
| OQ-21: Where does the evidence lie, and how does it name its model? | Medium | Plan |

## 5. Prototype
| Item | Proposed decision | Report or reason |
|---|---|---|
| Claims with proofs (FR-28, NFR-14) | one small round, MVP: round 08 | Feasibility is shown by the trials. **Nobody has seen yet what the user sees:** the findings, the messages, the table for rounding. The pieces lie in separate scripts |

It would be one command for the one example, made of the present pieces: OC-2 to OC-6 of NEWTON, with maldun trying it. No model writes proofs in it; the proofs are there.
Reason against it: Plan could draw the output on paper, and one approval less is needed.

## 6. State of Explore for G-CHECK.NEWTON
| Outcome | Evidence so far |
|---|---|
| OC-1 one place, also in the result | Class accepted by the type checkers; SysML by hand, 108 of 108 values the same as in Python |
| OC-2 proved | Four claims, two loop forms, Lean and Rocq |
| OC-3 refused | 17 faults, refused by Lean 4.36, Lean 4.15 and Rocq |
| OC-4 assumptions nobody can meet | z3 finds them; not joined to the check yet |
| OC-5 rounding | Shown by a script; not joined to the check yet |
| OC-6 accuracy not reached | `None`, and an empty output in SysML |

Decided by maldun: the form with `guesses`; Lean 4.15 first, Rocq second; z3 for the assumptions; names; the output gets a name from the author; MIACode tests the open models. Details: `goals/G-CHECK.NEWTON/explore-findings.md`.

**Not looked at:** more than one iteration in a class, other methods than Newton's square root, any system but Linux.
**Before Implement:** G-BEHAVIOR.DEMAND has to be merged (its second Verify is still to come).
**Still empty:** the row for NEWTON in the Agreement table of `goals/G-CHECK/goal.md`; to be entered by maldun.

## 7. Model
The changes to the package `SnakeOILOverall`:

```sysml
item def UnderstoodModel { doc /* what the Core has understood of a model */ }
item def Evidence { doc /* a proof for claims of a model; foreign code */ }
item def Finding { doc /* one claim: holds or not, and what the answer rests on */ }
item def Judgement { doc /* the answer of a prover for one claim */ }

part def ModelChecking {
    in item model : UnderstoodModel;
    in item evidence : Evidence;
    in item judgement : Judgement;
    out item toJudge : Evidence;
    out item findings : Finding;
    out item problems : Problem;
}
part def Prover { in item toJudge : Evidence; out item judgement : Judgement; }

// Core:     out item understood : UnderstoodModel;
// Messages: in item fromChecking : Problem;
// Author:   out item evidence : Evidence; in item findings : Finding;
// SnakeOIL: part checking : ModelChecking;
//           flow of UnderstoodModel from core.understood to checking.model;
//           flow of Problem from checking.problems to messages.fromChecking;
// context:  part prover : Prover;
//           flow of Evidence from author.evidence to system.checking.evidence;
//           flow of Evidence from system.checking.toJudge to prover.toJudge;
//           flow of Judgement from prover.judgement to system.checking.judgement;
//           flow of Finding from system.checking.findings to author.findings;
```
