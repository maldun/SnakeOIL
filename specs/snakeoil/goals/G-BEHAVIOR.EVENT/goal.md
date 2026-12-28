# Goal G-BEHAVIOR.EVENT – Choices of the user and the passing of time

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: The whole flow of the pomodoro (work, pause, close, continue or switch) is stated with its timers and choices.
- Exit criterion: OC-1 to OC-2 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.event
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): split decided by maldun, text drafted by the agent.
- Note (2026-12-22, agreed by maldun in chat): takes 12 draft requirements of group B, listed in `draft-rule-forms.md`, section 8. Look for a split in Plan: the steps first, then the rules about them.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the flow of the pomodoro, when translated, then each choice with its data and each passing of time is an element of the result, without a hand-made counter or button flag | G-BEHAVIOR OC-2, FR-5 |
| OC-2 | Given a choice that arrives where the model does not name it, when a person reads the model, then it says what happens | G-BEHAVIOR OC-6, FR-5 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.EFFECT | not built | Choices trigger steps |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| FR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| FR-3 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-4 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-5 | in | Home of this item in G-BEHAVIOR |
| FR-6 | out | Not part of this step |
| FR-7 | out | Not part of this step |
| FR-8 | out | Not part of this step |
| FR-9 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| FR-10 | out | Not part of this step |
| FR-11 | out | Not part of this step |
| FR-12 | out | Not part of this step |
| FR-13 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| FR-14 | out | Not part of this step |
| FR-15 | out | Not part of this step |
| FR-16 | out | Not part of this step |
| FR-17 | out | Not part of this step |
| FR-18 | out | Not part of this step |
| FR-19 | out | Not part of this step |
| FR-20 | out | Not part of this step |
| FR-21 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| FR-22 | out | Not part of this step |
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
| Language library, reader, writer, messages | real | Changed where the step needs it |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | open | |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
