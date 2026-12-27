# Goal G-MVP – First compiler: an OMG example and the Snake model translate

- Kind: iteration
- Parent: –
- Statement: A programmer can write a model in the Python-like language and get SysML v2 text that the reference tooling accepts, shown on one official OMG example and on the Snake game model.
- Exit criterion: OC-1 to OC-6 hold and the validation criteria VAL-001 to VAL-004 of `test-spec.md` are settled (A-64; the Flashlight, the six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample) and the Snake model are VAL-002).
- Supervision: supervised
- Accepted by: Mal'Dun Finsterschreck, 2026-12-21
- Line of work: goal/mvp
- Subgoals: G-MVP.CORE, G-MVP.SNAKE, G-MVP.CORPUS
- Status: Closed

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the OMG Flashlight example and six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample; owner decision 2026-11-16) written in the language, when it is translated, then the reference tooling accepts the result and a SysML-literate reviewer confirms the same structure | FR-2, FR-3, FR-10, NFR-5 |
| OC-2 | Given a model file, when opened in an ordinary editor and run through the usual style check of the language it is a dialect of, then it is highlighted and checked like the host language, and every deviation from it is on a documented list | FR-1 |
| OC-3 | Given a requirement with a formal part and a prose part, when translated, then the formal part is a checkable constraint, the prose is documentation, and the user is warned that prose is not verified | FR-4 |
| OC-4 | Given the Snake model (parts, a wall-collision requirement, states idle/running/over with guards), when translated, then all of them appear in the result and the reference tooling accepts it | FR-3, FR-4, FR-5, FR-11 |
| OC-5 | Given a model with an undefined type or an unsupported construct, when translated, then the user sees file, line and name, and no output is presented as valid | FR-13, NFR-3 |
| OC-6 | Given one model, when translated twice on two machines, then the results are identical; translating a typical model feels instant while editing; no network is needed | NFR-2, NFR-4, NFR-7 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference SysML v2 tooling (OMG pilot implementation) | real | To be confirmed in high-level spec; Java dependency |
| OMG example models | real, fetched by script | Never committed (EPL-2.0) |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| CORE (OMG example) and SNAKE (own model) | split | Owner's decision: different risk (syntax mapping vs behavior) | 2026-11-16 |
| 13 top-level items in scope | keep as two subgoals | Each subgoal stays below about 8 items | 2026-11-16 |
| Order: SNAKE after CORE's first slice | decided | SNAKE uses a stand-in translator core until CORE merges its first slice | 2026-11-16 |
| Corpus slice: seven OMG examples at once | split: CORE keeps Flashlight; the six further examples (training lessons 01 to 05, RequirementDerivationExample) become G-MVP.CORPUS | Owner decision 2026-11-19: start with one example; the integration of the others is its own subgoal (they need many more language constructs: specialization, subsetting, redefinition, packages, derivation) | 2026-11-19 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | |
| FR-2 | in | |
| FR-3 | in | |
| FR-4 | in | |
| FR-5 | partly | Snake needs states, transitions and guards; loops and richer expressions later |
| FR-6 | out | G-CHECK |
| FR-7 | out | G-CHECK |
| FR-8 | out | G-REVERSE, owner: later |
| FR-9 | out | G-SNAKE (agent implements); here only the model |
| FR-10 | partly | Flashlight (G-MVP.CORE) plus six further OMG examples (training lessons 01 to 05 and RequirementDerivationExample, G-MVP.CORPUS); all others later |
| FR-11 | partly | Snake model only; compiler and sketch app later |
| FR-12 | out | Needs agent-built products |
| FR-13 | in | |
| NFR-1 | out | Validated with users in a later goal |
| NFR-2 | in | |
| NFR-3 | in | |
| NFR-4 | in | |
| NFR-5 | in | |
| NFR-6 | out | Needs the finished documentation |
| NFR-7 | in | |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Translator (reading, mapping, writing SysML) | real | |
| Diagnostics | real | |
| Example fetch script | real | |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|
| REQ-SYN-001 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-002 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-003 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-004 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-005 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-006 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-007 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-008 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-009 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-SYN-010 | CORE, SNAKE | as above |
| REQ-SYN-011 | CORE, SNAKE | Owner decision 2026-11-16: the whole syntax mapping is frozen; changed only by joint amendment |
| REQ-CHK-001 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-002 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-003 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-004 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-005 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-006 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-007 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-008 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-009 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-010 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-CHK-011 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-REF-001 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-REF-002 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-REF-003 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-REF-004 | CORE, CORPUS | Owner decision 2026-11-19: the reference check and the corpus run are used by both; changed only by joint amendment |
| REQ-SYN-030 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-031 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-032 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-033 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-034 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-035 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-036 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-037 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-038 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-039 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-040 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-041 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SYN-042 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-010 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-011 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-012 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-013 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-014 | CORE, SNAKE | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-015 | CORE, CORPUS | A-48: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-REF-016 | CORE, CORPUS | A-48: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-CHK-012 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-CHK-013 | CORE, CORPUS | A-52: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-CHK-014 | CORE, CORPUS | A-52: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-CHK-015 | CORE, CORPUS | A-62: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-CHK-017 | CORE, CORPUS | A-62: shared by two subgoals (GL5); changed only by joint amendment |
| IF-005 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-071 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-072 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-073 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-074 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-075 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-076 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-077 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-078 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-079 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-080 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-081 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-082 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-083 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-084 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-085 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-086 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-087 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-088 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-089 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-090 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-091 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-092 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-093 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-094 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-095 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-096 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-097 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-098 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-099 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-100 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-101 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-102 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-103 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-104 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-105 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-106 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-107 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SRD-126 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-LIB-030 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-LIB-031 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-LIB-032 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-LIB-034 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-RDR-015 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-RDR-016 | CORE, CORPUS | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SWR-035 | CORE, SNAKE | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |
| REQ-SWR-036 | CORE, SNAKE | Owner decision 2026-12-20: shared by two subgoals (GL5); changed only by joint amendment |

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|
| G-MVP.CORE | Mal'Dun Finsterschreck | 2026-11-16 |
| G-MVP.SNAKE | Mal'Dun Finsterschreck | 2026-11-16 |
| G-MVP.CORPUS | Mal'Dun Finsterschreck | 2026-12-20 |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | done | top-level-spec.md approved 2026-11-16 |
| Plan | done | G-MVP.CORE, G-MVP.SNAKE and G-MVP.CORPUS: done (slices 1 to 9, amendments A-01 to A-50); the Snake example came with A-33; the three subgoals were worked in one line, `goal/mvp` (A-50) |
| Implement | done | G-MVP.CORE, G-MVP.SNAKE and G-MVP.CORPUS: done (T-01 to T-51 and the amendments); the six further examples and the Snake model translate (A-50) |
| Verify | done | the goal as a whole: `verification-report-g-mvp-4.md` (2026-12-20, signed by maldun): verified with accepted deviations, on the conditions B-1 and B-2; details in G-MVP.CORE. B-1 is closed by A-46 and B-2 by A-49 (both signed 2026-12-20); `done` on maldun's request, 2026-12-20. The Medium findings M-1 to M-9 stay open as listed in the report |
| Commit | done | `goal/mvp` merged into `main` as `245e71d` (2026-12-21) and tagged `v0.1.0`, both pushed; merge gate PASS on `8601edf` (local stage logs, no CI), approved by maldun |
| Deploy | empty | `v0.1.0` is a checkout of the repository: no artifact and no CI (maldun, 2026-12-22); distribution is the subject of the proposed subgoal G-CONCEPT.DIST |
| Validate | done | accepted by maldun 2026-12-22: manual tests M-A to M-D ticked (M-C without the pilot GUI, M-D in a container), VAL-001 to VAL-004 as in `test-spec.md` (A-64); the own-model test M-E is deferred to G-CONCEPT.OWN and the test on a real second machine to G-CONCEPT.DIST |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
| A-90 | REQ-SRD-093 (relative imports leave it; G-IMPORT.PAIR) | maldun | 2026-12-27 |
| A-91 | REQ-SRD-093 (dotted modules leave it; G-IMPORT.PAIR) | maldun | 2026-12-27 |
