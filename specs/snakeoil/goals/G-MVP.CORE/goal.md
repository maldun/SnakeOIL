# Goal G-MVP.CORE – Compile the OMG Flashlight example

- Kind: subgoal
- Parent: G-MVP
- Statement: The Flashlight example of the OMG, written in the language, translates into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-1 to OC-5 hold (VAL-001 proposed).
- Supervision: supervised
- Accepted by: –
- Line of work: goal/mvp.core
- Subgoals: –
- Status: In progress

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the OMG Flashlight example and six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample; owner decision 2026-11-16) written in the language, when it is translated, then the reference tooling accepts the result and a SysML-literate reviewer confirms the same structure | OC-1 (parent) |
| OC-2 | Given a model file, when opened in an ordinary editor and run through the usual style check of the language it is a dialect of, then it is highlighted and checked like the host language, and every deviation from it is on a documented list | OC-2 (parent) |
| OC-3 | Given a requirement with a formal part and a prose part, when translated, then the formal part is a checkable constraint, the prose is documentation, and the user is warned that prose is not verified | OC-3 (parent) |
| OC-4 | Given a model with an undefined type or an unsupported construct, when translated, then the user sees file, line and name, and no output is presented as valid | OC-5 (parent) |
| OC-5 | Given one model, when translated twice on two machines, then the results are identical; translating a typical model feels instant while editing; no network is needed | OC-6 (parent) |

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
| FR-10 | in | Flashlight plus six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample) |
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
| Implement | in progress | slice 1 (T-01 to T-06) done, see specs/snakeoil/implementation-log.md; slices 2 and 3 (translator: structure, requirements) not planned yet |
| Verify | open | |
| Commit | open | |
| Deploy | empty | nothing users can reach alone (reason to confirm) |
| Validate | open | |
