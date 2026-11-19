# Goal G-MVP.CORPUS – Six further OMG examples translate

- Kind: subgoal
- Parent: G-MVP
- Statement: Six further public OMG examples (training lessons 01 to 05: packages, part definitions, generalization, subsetting, redefinition; and RequirementDerivationExample), written in the language, translate into SysML v2 text accepted by the reference tooling.
- Exit criterion: OC-1 and OC-2 hold for the six examples (VAL-001 proposed).
- Supervision: supervised
- Accepted by: –
- Line of work: goal/mvp.corpus
- Subgoals: –
- Status: Proposed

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
| FR-1 | in | only what the six examples need |
| FR-2 | in | |
| FR-3 | in | specialization, multiplicity, subsetting, redefinition, `ref` |
| FR-4 | in | requirement derivation and satisfy of RequirementDerivationExample |
| FR-10 | in | the six further examples |
| FR-13 | in | |
| NFR-2 | in | |
| NFR-3 | in | |
| NFR-5 | in | |
| FR-5 | out | behavior is G-MVP.SNAKE |
| FR-6, FR-7, FR-8, FR-9, FR-11, FR-12, NFR-1, NFR-4, NFR-6, NFR-7 | out | later goals or provided by G-MVP.CORE |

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
| Plan | open | starts after G-MVP.CORE |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | empty | nothing users can reach alone (reason to confirm) |
| Validate | open | |
