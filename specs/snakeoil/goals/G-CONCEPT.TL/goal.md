# Goal G-CONCEPT.TL – `snake_oil_core.pyoil` mirrors the top-level spec and architecture of the core code

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONCEPT
- Statement: The model file `snake_oil_core.pyoil` describes only the core code that `snake_oil.pyoil` hints at (`SnakeOILCore`, the deterministic translator), and states the top-level spec and the top-level architecture of that core in SnakeOIL, item for item and part for part, and stays in step with both. Every other node of the concept and of the repository is out of scope and outside the core (maldun, 2026-12-21).
- Exit criterion: OC-1 to OC-3 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept.tl
- Subgoals: –
- Status: Proposed
- Long-run aim (maldun, 2026-12-22): the overall architecture written in `.pyoil` supersedes the one in the top-level spec and `architecture.sysml`, as proof of concept. This goal mirrors it; from when on the `.pyoil` file is the source is decided when the mirror holds. Draft of the overall architecture: `tls-addendum-overall-architecture.md`; how it looks in the language of today and what is missing: `ideas/overall_architecture.pyoil`, section 6 of the draft.
- Scope confirmed (maldun, 2026-12-22): Vocabulary, Model finding, Core and Messages of the overall architecture are mirrored, the overlay is not. This replaces the proposed mapping to nodes N-1 to N-4 below.
- Note: "TL" is short for top-level (maldun, 2026-12-21). "Mirrors" means one to one, in both directions. Scope (maldun): only the code `snake_oil.pyoil` hints at, i.e. `SnakeOILCore`; the other nodes are outside the core. **Proposed mapping, to confirm by maldun:** core = nodes N-1 language library, N-2 reader, N-3 writer, N-4 diagnostics of `architecture.sysml` (lines 1 to 147; the 478 requirement links are not mirrored); outside = N-5 reference check and N-6 development environment, and the concept's other parts (pre-processor, module library, development procedure, interface). Note that the concept's `Reader` is a separate part there but is node N-2 inside the translator in the repository. Top-level items proposed in: FR-1 to FR-5, FR-8, FR-13, NFR-1 to NFR-7; out: FR-6, FR-7 (formal checks), FR-9 to FR-12 (agent, demonstrators, three languages). The draft addendum items (imports) join once approved. `architecture.sysml` holds no actors, so none are modelled (decided by this scope).

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the top-level spec and `snake_oil_core.pyoil`, when a reviewer compares them item by item, then each FR and NFR has exactly one requirement in the model with the same ID and the same outcome in its documentation, and the model has no requirement without a counterpart | FR-1, FR-2, FR-3, FR-4, FR-5, FR-8, FR-13, NFR-1, NFR-2, NFR-3, NFR-4, NFR-5, NFR-6, NFR-7 |
| OC-2 | Given the top-level architecture and `snake_oil_core.pyoil`, when a reviewer compares them, then every part of the top-level architecture of the core (the system and the proposed nodes N-1 to N-4 with their children) and every interface between them has exactly one counterpart in the model with the same name and the same connections, and the model has no top-level part without a counterpart | FR-2, FR-3 |
| OC-3 | Given the model file, when translated, then the reference tooling accepts the result, and when the spec or the architecture changes (an item or part added, removed or renamed), then a check names what no longer matches | FR-2, FR-3, NFR-3 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Requirement and structure forms of the language (requirement definitions, parts, ports, connections, documentation) | real | G-MVP slices 8 and 9 |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| About 15 top-level items plus the top-level architecture of the core, one model file | keep together | One-to-one mirror, mostly mechanical; split spec and architecture if the file grows (then G-IMPORT helps) | 2026-12-21 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Mirrored by the model file of the core, not changed |
| FR-2 | in | Mirrored by the model file of the core, not changed |
| FR-3 | in | Mirrored by the model file of the core, not changed |
| FR-4 | in | Mirrored by the model file of the core, not changed |
| FR-5 | in | Mirrored by the model file of the core, not changed |
| FR-6 | out | Outside the core (proposal, maldun to confirm) |
| FR-7 | out | Outside the core (proposal, maldun to confirm) |
| FR-8 | in | Mirrored by the model file of the core, not changed |
| FR-9 | out | Outside the core (proposal, maldun to confirm) |
| FR-10 | out | Outside the core (proposal, maldun to confirm) |
| FR-11 | out | Outside the core (proposal, maldun to confirm) |
| FR-12 | out | Outside the core (proposal, maldun to confirm) |
| FR-13 | in | Mirrored by the model file of the core, not changed |
| NFR-1 | in | Mirrored by the model file of the core, not changed |
| NFR-2 | in | Mirrored by the model file of the core, not changed |
| NFR-3 | in | Mirrored by the model file of the core, not changed |
| NFR-4 | in | Mirrored by the model file of the core, not changed |
| NFR-5 | in | Mirrored by the model file of the core, not changed |
| NFR-6 | in | Mirrored by the model file of the core, not changed |
| NFR-7 | in | Mirrored by the model file of the core, not changed |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| `snake_oil_core.pyoil` | real | The product of this goal |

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
