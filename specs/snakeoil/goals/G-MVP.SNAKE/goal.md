# Goal G-MVP.SNAKE – Snake model translates

- Kind: subgoal
- Parent: G-MVP
- Statement: The Snake game model (parts, a wall-collision requirement with formal part, states with guards) is written in the language and translates into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-1 and OC-2 hold (VAL-002 of `test-spec.md`, A-64).
- Supervision: supervised
- Accepted by: Mal'Dun Finsterschreck, 2026-12-21
- Line of work: goal/mvp.snake
- Subgoals: –
- Status: Closed

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the Snake model (parts, a wall-collision requirement, states idle/running/over with guards), when translated, then all of them appear in the result and the reference tooling accepts it | OC-4 (parent) |
| OC-2 | Given the Snake wall-collision requirement with formal and prose parts, when translated with the CORE translator, then OC-3 of the parent holds for it | OC-3 (parent) |

## Dependencies and bounds
| Item | Real or stand-in | Note |
|---|---|---|
| Translator core of G-MVP.CORE | stand-in until its first slice is merged, then real | order to be confirmed |
| Reference tooling | real | |

## Split check
| Suggestion | Decision | Reason | Date |
|---|---|---|---|
| none | keep together | about 4 items in scope | 2026-11-16 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-3 | out | structure translation is G-MVP.CORE; SNAKE uses it |
| FR-4 | out | requirement translation is G-MVP.CORE; SNAKE uses it |
| FR-5 | in | states, transitions, guards |
| FR-11 | in | game model only |
| FR-13 | out | diagnostics are G-MVP.CORE |
| NFR-3 | out | robustness is G-MVP.CORE |
| FR-1 | out | provided by G-MVP.CORE |
| FR-2 | out | provided by G-MVP.CORE |
| FR-10 | out | provided by G-MVP.CORE |
| NFR-2 | out | provided by G-MVP.CORE |
| NFR-4 | out | provided by G-MVP.CORE |
| NFR-5 | out | provided by G-MVP.CORE |
| NFR-7 | out | provided by G-MVP.CORE |
| FR-6 | out | out of G-MVP |
| FR-7 | out | out of G-MVP |
| FR-8 | out | out of G-MVP |
| FR-9 | out | out of G-MVP |
| FR-12 | out | out of G-MVP |
| NFR-1 | out | out of G-MVP |
| NFR-6 | out | out of G-MVP |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Behavior translation (state machines, guards) | real | |
| Snake model | real | |
| Translator core | stand-in | becomes real when G-MVP.CORE merges its first slice |

## Frozen requirements
see G-MVP

## Agreement
see G-MVP

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | empty | scope given by G-MVP |
| Plan | done | worked in the line of G-MVP (`goal/mvp`), no branch of its own; verified with the whole goal (`verification-report-g-mvp-4.md`); merged with G-MVP (A-50) |
| Implement | done | worked in the line of G-MVP (`goal/mvp`), no branch of its own; verified with the whole goal (`verification-report-g-mvp-4.md`); merged with G-MVP (A-50) |
| Verify | done | worked in the line of G-MVP (`goal/mvp`), no branch of its own; verified with the whole goal (`verification-report-g-mvp-4.md`); merged with G-MVP (A-50) |
| Commit | done | `goal/mvp` merged into `main` as `245e71d` (2026-12-21) and tagged `v0.1.0`, both pushed; merge gate PASS on `8601edf` (local stage logs, no CI), approved by maldun |
| Deploy | empty | nothing users can reach alone; the release `v0.1.0` is a checkout of the repository (see G-MVP) |
| Validate | done | accepted by maldun 2026-12-22: manual tests M-A to M-D ticked (M-C without the pilot GUI, M-D in a container), VAL-001 to VAL-004 as in `test-spec.md` (A-64); the own-model test M-E is deferred to G-CONCEPT.OWN and the test on a real second machine to G-CONCEPT.DIST |
