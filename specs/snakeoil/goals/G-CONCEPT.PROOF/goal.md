# Goal G-CONCEPT.PROOF – SnakeOIL beats the current way of working on an example

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONCEPT
- Statement: One example system is built twice, once the current way of working (with skills) and once from its SnakeOIL description; SnakeOIL has succeeded for that example if both programs do the same and the SnakeOIL way took less development time. First example: Tetris, a fresh game; more examples follow for a firmer proof.
- Exit criterion: OC-1 to OC-3 hold for Tetris; VAL-nnn to be set in Plan. The goal stays open for further examples (maldun, 2026-12-21).
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept.proof
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): last subgoal of G-CONCEPT, after TL and SPLIT. Example decided by maldun on 2026-12-21: Tetris, written fresh for both builds. The snake game was considered first and dropped, because its model already exists (its writing time would not be measured and the build would not be fresh). G-SNAKE (an agent builds the snake game from its model) stays a separate goal; this goal does not depend on it. Tetris needs a fixed seed for the order of pieces, as G-SNAKE OC-2 does for the food, so the two builds can be compared on the same runs.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given Tetris and acceptance checks written beforehand, when it is built once the current way and once from its SnakeOIL description, then both programs pass the same checks | NFR-11 |
| OC-2 | Given both builds, when their development time is compared, then it was measured the same way for both, the writing of the SnakeOIL description is included, and a report states which took less time and by how much | NFR-11 |
| OC-3 | Given another example system, when a person follows the written procedure (checks first, fresh builder without memory of the other build, same measure), then they get the same kind of report, without changing the procedure | NFR-11 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Model of Tetris | to be written | New, as the first step of the SnakeOIL build; its writing time is part of the measure |
| G-CONCEPT.TL and G-CONCEPT.SPLIT | real | The method should be at its best before it is measured |
| Acceptance checks of the game | to be written | By neither builder; before either build |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| One example now, more later | keep together for Tetris | maldun: more examples later for a more solid proof; each gets its own run of the procedure | 2026-12-21 |

## Open points (Plan)
- How time is measured: people time, agent time, tokens, waiting for sign-offs; report them separately.
- Order effect: the second builder must not know the first program (fresh agent without memory); alternate the order over several examples.
- Who writes the acceptance checks: neither builder.
- "Functionally the same" means passing the same checks, not identical code.

## Scope
| Item | In/Out | Reason |
|---|---|---|
| NFR-11 | in | Addendum draft: productivity |
| FR-1 | out | Mirrored or built by another goal |
| FR-2 | out | Mirrored or built by another goal |
| FR-3 | out | Mirrored or built by another goal |
| FR-4 | out | Mirrored or built by another goal |
| FR-5 | out | Mirrored or built by another goal |
| FR-6 | out | Mirrored or built by another goal |
| FR-7 | out | Mirrored or built by another goal |
| FR-8 | out | Mirrored or built by another goal |
| FR-9 | out | Mirrored or built by another goal |
| FR-10 | out | Mirrored or built by another goal |
| FR-11 | out | Mirrored or built by another goal |
| FR-12 | out | Mirrored or built by another goal |
| FR-13 | out | Mirrored or built by another goal |
| NFR-1 | out | Mirrored or built by another goal |
| NFR-2 | out | Mirrored or built by another goal |
| NFR-3 | out | Mirrored or built by another goal |
| NFR-4 | out | Mirrored or built by another goal |
| NFR-5 | out | Mirrored or built by another goal |
| NFR-6 | out | Mirrored or built by another goal |
| NFR-7 | out | Mirrored or built by another goal |
| NFR-8 | out | Mirrored or built by another goal |
| NFR-9 | out | Mirrored or built by another goal |
| NFR-10 | out | Mirrored or built by another goal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Tetris, two builds | stand-in | Not built yet; the two programs to be compared, written fresh in this goal |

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
