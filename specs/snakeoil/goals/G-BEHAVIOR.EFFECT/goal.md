# Goal G-BEHAVIOR.EFFECT – One step changes the data of a model

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: The step "close" of the pomodoro, written as ordinary code, becomes changes that a tool can read; what the step does not mention is unchanged.
- Exit criterion: OC-1 to OC-3 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.effect
- Subgoals: –
- Status: Proposed
- Note (2026-12-22): split decided by maldun, text drafted by the agent. Prototype `prototype/effect/` (2026-12-22): works for assignments and conditions.
- Note (2026-12-22, agreed by maldun in chat): also takes fixed choices (`Enum`) and values calculated from others (`@property`), gaps 1 and 9 of `ideas/alarm-clock-gaps.md`.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the step "close", when translated, then the task's new condition and "no current task" are elements of the result in the order written, and no part of the step is only a comment | G-BEHAVIOR OC-1, FR-2 |
| OC-2 | Given a value that a step changes, when translated, then the result states its value at the start, not a fixed value | G-BEHAVIOR OC-3 |
| OC-3 | Given a step that is not marked, or uses something that cannot be checked, or changes something to a value of the wrong kind, when translated, then the user is told, with file and line, and nothing is written | G-BEHAVIOR OC-4 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| State machines and parts of G-MVP | real | Extended |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| FR-2 | in | Home of this item in G-BEHAVIOR |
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
| NFR-2 | in | Home of this item in G-BEHAVIOR |
| NFR-3 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| NFR-4 | out | Not part of this step |
| NFR-5 | in | Home of this item in G-BEHAVIOR |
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
| Explore | in progress | `prototype/effect/README.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
