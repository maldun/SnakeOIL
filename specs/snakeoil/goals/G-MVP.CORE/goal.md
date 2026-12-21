# Goal G-MVP.CORE – Compile the OMG Flashlight example

- Kind: subgoal
- Parent: G-MVP
- Statement: The Flashlight example of the OMG, written in the language, translates into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-1 to OC-5 hold (VAL-001 and VAL-002 of `test-spec.md`, A-64).
- Supervision: supervised
- Accepted by: Mal'Dun Finsterschreck, 2026-12-21
- Line of work: goal/mvp.core
- Subgoals: –
- Status: Closed

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the OMG Flashlight example (the six further examples are G-MVP.CORPUS; owner decision 2026-11-19) written in the language, when it is translated, then the reference tooling accepts the result and a SysML-literate reviewer confirms the same structure | OC-1 (parent) |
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
| REQ-SYN-023, REQ-SYN-024, REQ-SYN-025, REQ-SYN-026, REQ-SYN-027, REQ-SYN-028, REQ-SYN-029, REQ-LIB-025, REQ-LIB-026, REQ-LIB-027, REQ-RDR-014, REQ-SRD-059, REQ-SRD-060, REQ-SRD-061, REQ-SRD-062, REQ-SRD-063, REQ-SRD-064, REQ-SRD-065, REQ-SRD-066, REQ-SRD-067, REQ-SRD-068, REQ-SRD-069, REQ-SRD-070 | out | slice 7 (training examples 02 to 05, forms of the corpus): belong to G-MVP.CORPUS alone; they also descend from HR-001, which is why they would otherwise fall in this scope too (B9, owner decision 2026-11-29) |
| FR-10 | out | G-MVP.CORPUS holds FR-10; the Flashlight part (OC-1) was delivered by this goal in slices 4 to 6, the six further examples and their forms (slice 7) belong to G-MVP.CORPUS alone (owner decision 2026-11-19, B9 2026-11-29) |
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
| Plan | done | slices 1 to 9 planned and approved (tags `plan-baseline-slice2` to `slice9`, `plan-baseline-a20` to `a34`) and the amendments A-01 to A-42 signed (`implementation-log.md`); the six further examples are G-MVP.CORPUS |
| Implement | done | slices 1 to 9 (T-01 to T-48), the fixes T-49 to T-51 and the amendments A-01 to A-42 (`implementation-log.md`); open low findings of older reports are listed in `handover.md` |
| Verify | done | independent verification: slices 1 to 9 (`verification-report-slice1.md` to `slice9.md`), the amendments A-04 to A-36 (`verification-report-a*.md`; the reports A-30 to A-36 are signed), and the goal as a whole four times (`verification-report-g-mvp.md`, `-2`, `-3` with fixes, and **`verification-report-g-mvp-4.md`, 2026-12-20, tree `c71080b`, signed by maldun: verdict *verified with accepted deviations***, on two conditions: B-1 (retroactive approval record for the changed protected checks) and B-2 (SysML review of the OMG ports) are closed; 0 Blocker, 0 High, 9 Medium, 11 Low findings, listed in the report). B-1 is closed by A-46 and B-2 by A-49 (both signed 2026-12-20); `done` on maldun's request, 2026-12-20. The Medium findings M-1 to M-9 stay open as listed in the report |
| Commit | done | `goal/mvp` merged into `main` as `245e71d` (2026-12-21) and tagged `v0.1.0`, both pushed; merge gate PASS on `8601edf` (local stage logs, no CI), approved by maldun |
| Deploy | empty | nothing users can reach alone; the release `v0.1.0` is a checkout of the repository (see G-MVP) |
| Validate | done | accepted by maldun 2026-12-22: manual tests M-A to M-D ticked (M-C without the pilot GUI, M-D in a container), VAL-001 to VAL-004 as in `test-spec.md` (A-64); the own-model test M-E is deferred to G-CONCEPT.OWN and the test on a real second machine to G-CONCEPT.DIST |
