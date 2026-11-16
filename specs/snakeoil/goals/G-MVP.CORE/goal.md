# Goal G-MVP.CORE – Compile the OMG Flashlight example

- Kind: subgoal
- Parent: G-MVP
- Statement: The Flashlight example of the OMG, written in the language, translates into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-1 to OC-3, OC-5, OC-6 hold (VAL-001 proposed).
- Supervision: supervised
- Accepted by: –
- Line of work: goal/mvp.core
- Subgoals: –
- Status: Proposed

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | As G-MVP OC-1 | OC-1 (parent) |
| OC-2 | As G-MVP OC-2 | OC-2 (parent) |
| OC-3 | As G-MVP OC-3 | OC-3 (parent) |
| OC-4 | As G-MVP OC-5 | OC-5 (parent) |
| OC-5 | As G-MVP OC-6 | OC-6 (parent) |

## Dependencies and bounds
| Item | Real or stand-in | Note |
|---|---|---|
| Reference tooling | real | |
| Flashlight example (fetched) | real | |

## Split check
| Suggestion | Decision | Reason | Date |
|---|---|---|---|
| further split front end / writer | keep together (owner) | Tightly linked; re-count after step 1b | 2026-11-16 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | only what Flashlight needs |
| FR-2 | in |  |
| FR-3 | in |  |
| FR-4 | in |  |
| FR-5 | out | behavior is G-MVP.SNAKE (re-check in step 1b if Flashlight needs it) |
| FR-10 | in | Flashlight plus five more OMG examples |
| FR-13 | in |  |
| NFR-2 | in |  |
| NFR-3 | in |  |
| NFR-4 | in |  |
| NFR-5 | in |  |
| NFR-7 | in |  |
| FR-6 | out | G-CHECK |
| FR-7 | out | G-CHECK |
| FR-8 | out | G-REVERSE |
| FR-9 | out | later goal |
| FR-12 | out | later goal |
| FR-11 | out | Snake model is G-MVP.SNAKE; others later |
| NFR-1 | out | later goal |
| NFR-6 | out | later goal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Translator core, diagnostics, fetch script | real | |
| Behavior translation | stand-in | none needed in CORE; real in G-MVP.SNAKE |

## Frozen requirements
see G-MVP

## Agreement
see G-MVP

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | empty | scope given by G-MVP |
| Plan | in progress | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | empty | nothing users can reach alone (reason to confirm) |
| Validate | open | |
