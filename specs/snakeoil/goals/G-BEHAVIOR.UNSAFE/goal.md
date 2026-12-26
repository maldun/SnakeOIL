# Goal G-BEHAVIOR.UNSAFE – A step that cannot be checked, with its promise

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: The pomodoro saves its open tasks to a file; the step may hold any code, but only with a full promise.
- Exit criterion: OC-1 to OC-2 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.unsafe
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): split decided by maldun, text drafted by the agent. The code itself must at least be valid; the reference tooling does not look at it.
- Note (2026-12-22, decided by maldun in chat): also owns the marks for helper functions: unsafe, or with a promise. A publication that is cited counts as a promise, not as a proof. A helper that only calculates may be unsafe without a promise; for a step that changes data a missing promise stays an error. The warning for a function without a mark comes earlier, with G-BEHAVIOR.DEMAND. Functions marked as verified belong to G-CHECK. Outcome criteria for helpers are to be added in Explore; details in `ideas/algorithms-notes.md`.
- Note (2026-12-23, decided by maldun in chat): the mark `unsafe` for a helper function without a promise is built in G-BEHAVIOR.DEMAND (REQ-SYN-062).
- Note (2026-12-23, decided by maldun in chat): a model is free of warnings only when all its functions are verified or at least have promises; an `unsafe` function without a promise keeps its warning (A-72).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the save step without what it may change, or without what holds afterwards, when translated, then the user is told which one is missing, with file and line, and nothing is written | G-BEHAVIOR OC-4, FR-21, FR-13, NFR-3 |
| OC-2 | Given the save step with its full promise, when translated, then the code and the promise are both in the result and the promise is listed as not proven | G-BEHAVIOR OC-4, FR-21 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.EFFECT | not built | The checkable step is the default |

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
| FR-5 | out | Home is G-BEHAVIOR.EVENT; it holds for every step |
| FR-6 | out | Not part of this step |
| FR-7 | out | Not part of this step |
| FR-8 | out | Not part of this step |
| FR-9 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| FR-10 | out | Not part of this step |
| FR-11 | out | Not part of this step |
| FR-12 | out | Not part of this step |
| FR-13 | in | Home of this item in G-BEHAVIOR |
| FR-14 | out | Not part of this step |
| FR-15 | out | Not part of this step |
| FR-16 | out | Not part of this step |
| FR-17 | out | Not part of this step |
| FR-18 | out | Not part of this step |
| FR-19 | out | Not part of this step |
| FR-20 | out | Not part of this step |
| FR-21 | in | Home of this item in G-BEHAVIOR |
| FR-22 | out | Not part of this step |
| NFR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| NFR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-3 | in | Home of this item in G-BEHAVIOR |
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
