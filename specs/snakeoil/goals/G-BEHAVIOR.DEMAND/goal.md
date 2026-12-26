# Goal G-BEHAVIOR.DEMAND – What a requirement demands is written in plain Python

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: A programmer states what a requirement demands in ordinary Python, in a short form for simple demands and a longer one for demands with values, cases and stricter versions of their own.
- Exit criterion: OC-1 to OC-7 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.demand
- Subgoals: –
- Status: Closed
- History: Agreed confirmed in Emacs on 2026-12-22
- Note (2026-12-22): group A of `draft-rule-forms.md` (16 draft requirements); order decided by maldun with the signature there, name agreed in chat, text drafted by the agent. Groups B (rules about a machine) and C (overlay) are not part of it.
- Note (2026-12-22, added after the agreement with maldun's yes in chat): the goal also takes the warning for a function at the top level that has no mark and would be left out in silence. Needs an amendment of REQ-SRD-027 and of the protected TC-SRD-028, and a new requirement in Plan.
- Note (2026-12-23, decided by maldun in chat): the goal also brings the mark `unsafe` for a helper function; OC-7 and the scope rows of FR-13 and FR-21 record it, text drafted by the agent.
- Note (2026-12-23): OC-7 changed by amendment A-72, signed by maldun: an unsafe function warns too.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a simple demand on a part ("the limit is above zero"), when it is written once in the short and once in the long form, then both results have the same subject, explanation and condition | FR-4 |
| OC-2 | Given a demand with several conditions, some of them only for a certain case, when it is translated, then each condition appears on its own in the result, together with its case | FR-4 |
| OC-3 | Given a requirement with a limit of its own and a stricter version of it, when both are translated, then the result shows the second as a version of the first with the new limit, and other tools accept it | FR-4, G-BEHAVIOR OC-3 |
| OC-4 | Given a demand with a typical mistake (nothing demanded, the ending forgotten, a value misspelt), when it is translated, then the user is told the place and the reason, and nothing is written | FR-4, G-BEHAVIOR OC-4 |
| OC-5 | Given a demand with a misspelt name of the part, when the programmer runs the usual editor and style checks, then they find it without the translator | FR-4, G-BEHAVIOR OC-5 |
| OC-6 | Given the example models that exist today, when they are translated, then the results are the same as before | FR-4 |
| OC-7 | Given a helper function in a model, when it is translated, then the user is told its name and place as left out, and for a function marked as unchecked that unchecked code remains. | FR-13, FR-21 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator and reference tooling of G-MVP | real | Read requirements on parts today |
| Proof prototype (`prototype/proof/`) | not needed | It tried the forms; none of its code is taken over |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| `goal_check` GL11: 46 existing requirements in scope through FR-4 | keep together (proposal of the agent, to confirm) | About 7 of the 46 change and 16 are new; the rest only has to stay as it is (OC-6) | 2026-12-22 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| FR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| FR-3 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-4 | in | How a demand is written; rules over states stay with G-BEHAVIOR.LIST and later steps |
| FR-5 | out | Home is G-BEHAVIOR.EVENT; rules about a machine come after it |
| FR-6 | out | Not part of this step |
| FR-7 | out | Not part of this step |
| FR-8 | out | Not part of this step |
| FR-9 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| FR-10 | out | Not part of this step |
| FR-11 | out | Not part of this step |
| FR-12 | out | Not part of this step |
| FR-13 | in | A function left out is said (OC-7) |
| FR-14 | out | Not part of this step |
| FR-15 | out | Not part of this step |
| FR-16 | out | Not part of this step |
| FR-17 | out | Not part of this step |
| FR-18 | out | Not part of this step |
| FR-19 | out | Not part of this step |
| FR-20 | out | Not part of this step |
| FR-21 | in | Only the simplest mark for a helper; the promise stays with G-BEHAVIOR.UNSAFE |
| FR-22 | out | Not part of this step |
| FR-23 | out | Not part of this step |
| FR-24 | out | Not part of this step |
| FR-25 | out | Not part of this step |
| FR-26 | out | Not part of this step |
| FR-27 | out | Not part of this step |
| FR-28 | out | G-CHECK |
| NFR-13 | out | Not part of this step |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| NFR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-3 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| NFR-4 | out | Not part of this step |
| NFR-5 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-6 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| NFR-7 | out | Not part of this step |
| NFR-8 | out | Not part of this step |
| NFR-9 | out | Not part of this step |
| NFR-10 | out | Not part of this step |
| NFR-11 | out | Not part of this step |
| STAB-1 | out | Not part of this step |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Language library, requirement reader, requirement writer, messages | real | Changed where the forms need it |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | done | `ideas/alarm-clock-gaps.md`, `prototype/proof/README.md`, `draft-rule-forms.md` (decisions signed 2026-12-22) |
| Plan | done | `plan.md` (T-52 to T-54), approved by maldun in chat 2026-12-23; tag `plan-baseline-behavior.demand` |
| Implement | done | T-52 to T-54 (`dc8b39f`, `3d3d759`, `21ea724`); after the reviews T-55 to T-63 and T-72 to T-75 (`5d1ff79`); `implementation-log.md` |
| Verify | done | Verified with accepted deviations: `verification-report-g-behavior-demand-7.md` and `-8.md`, signed by maldun 2026-12-26; reports 1 to 6 before them. Local runs, accepted by maldun in place of CI |
| Commit | done | merged into `goal/behavior` by maldun as `5d91726` (2026-12-26, fast-forward); merge gate PASS on `5d91726` (local stage logs, no CI), approved by maldun; `merge-request-g-behavior-demand.md` |
| Deploy | done | Current-state deployment of `4dce32a`, no release: `deployment/current-state.md`; user documentation `docs/requirements.md` (P-14) |
| Validate | done | User tests suggested in `validation-tests.md`; closed without waiting for them, not validated |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
