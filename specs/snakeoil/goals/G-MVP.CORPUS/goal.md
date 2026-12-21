# Goal G-MVP.CORPUS – Six further OMG examples translate

- Kind: subgoal
- Parent: G-MVP
- Statement: Six further public OMG examples (training lessons 01 to 05: packages, part definitions, generalization, subsetting, redefinition; and RequirementDerivationExample), written in the language, translate into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-1 and OC-2 hold for the six examples (VAL-002 of `test-spec.md`, A-64).
- Supervision: supervised
- Accepted by: Mal'Dun Finsterschreck, 2026-12-21
- Line of work: goal/mvp.corpus
- Subgoals: –
- Status: Closed

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the six OMG examples (training lessons 01 to 05 and RequirementDerivationExample) written in the language, when each is translated, then the reference tooling accepts the result and a SysML-literate reviewer confirms the same structure; every item that is dropped or simplified is on the documented deviation list | OC-1 (parent) |
| OC-2 | Given the same model files, when opened in an ordinary editor and run through the usual style check of the language, then they are highlighted and checked like the host language, and every deviation from it is on a documented list | OC-2 (parent) |
| OC-3 | Given a model with a construct the language does not support, when translated, then the user sees file, line and name, and no output is presented as valid | OC-5 (parent) |

## Dependencies and bounds
| Item | Real or stand-in | Note |
|---|---|---|
| Translator core, diagnostics, reference tooling, example fetch | real | from G-MVP.CORE (merged into goal/mvp before this goal starts) |
| OMG examples (fetched, EPL-2.0) | real | their language ports stay in third_party/, never committed (owner decision 2026-11-16) |

## Split check
| Suggestion | Decision | Reason | Date |
|---|---|---|---|
| three slices: structure forms (training 02 to 05), packages and requirement derivation (training 01 and RequirementDerivationExample) | proposed, to be decided when the goal is planned | each slice ends in pilot acceptance of its examples | 2026-11-19 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-10 | in | the six further examples; the new language constructs they need get new requirements with parent FR-10, so they belong to this goal alone |
| FR-1, FR-2, FR-3, FR-4, FR-13 | out | provided by G-MVP.CORE; this goal extends them only through its own FR-10 requirements |
| NFR-2, NFR-3, NFR-5, NFR-7 | out | provided by G-MVP.CORE |
| FR-5 | out | behavior is G-MVP.SNAKE |
| FR-6, FR-7, FR-8, FR-9, FR-11, FR-12, NFR-1, NFR-4, NFR-6 | out | later goals |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Translator core, diagnostics, fetch script, refcheck | real | from G-MVP.CORE |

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
