# Goal G-CONCEPT – The core is described in its own language

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: What is known about SnakeOIL, starting with the core component (everything built so far), is written as a model in SnakeOIL itself, in steps that can each be measured; `input/snake_oil.pyoil` is the artifact for discussion and one more example, not a target.
- Exit criterion: OC-1 holds for the first subgoal and OC-2 for the second; further subgoals are added only when they have a measurable target (maldun, 2026-12-21). VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept
- Subgoals: G-CONCEPT.JOIN (before TL), G-CONCEPT.TL, G-CONCEPT.SPLIT (after TL), G-CONCEPT.DIST (after SPLIT), G-CONCEPT.OWN (independent, any time), G-CONCEPT.PROOF (last)
- Status: Proposed
- Order (maldun, 2026-12-22): waits until G-BEHAVIOR is done, except G-CONCEPT.JOIN, which starts before.
- Note (maldun, 2026-12-21): `input/snake_oil.pyoil` is a very rough draft with no clear measurable target; focus stays on the core language. The components it names (reader and interface, pre-processor, module library, development procedure) are closer to nodes than to goals; they are listed under "Not goals" and become goals only with a target of their own. The core component is the one part whose place in the architecture is certain.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the top-level spec and architecture of the core and the model file `snake_oil_core.pyoil`, when a reviewer compares them, then every top-level item of the core (FR, NFR) and every part of its top-level architecture (system, nodes, children) and every interface has exactly one counterpart in the model (same ID and outcome, same name and connections), nothing in the model lacks a counterpart, the file translates, and the reference tooling accepts the result | FR-1, FR-2, FR-3, FR-4, FR-5, FR-8, FR-13, NFR-1, NFR-2, NFR-3, NFR-4, NFR-5, NFR-6, NFR-7 |
| OC-2 | Given the core, when a person takes one component with its interface definitions and stand-in neighbours to an empty place, then its checks run and pass there, every interface is defined on both sides, and a change of an interface names the places that must change | NFR-10 |
| OC-3 | Given an example system built once the current way and once from its SnakeOIL description with the same checks written beforehand, when both pass them, then the SnakeOIL way took less development time, the writing of the description included | NFR-11 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, reference tooling and traceability check of G-MVP | real | |
| Model imports (G-IMPORT) | not needed yet | Useful once the file is split; independent of this goal |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| G-CONCEPT.JOIN: parts that are connected also answer for requirements, and ports are passed on into a system | split, before TL | The overall architecture cannot be written fully in the language without it (tried 2026-12-22); starts before G-BEHAVIOR is done (maldun) | 2026-12-22 |
| G-CONCEPT.TL: `snake_oil_core.pyoil` mirrors the top-level spec and the top-level architecture of the core | split, first | maldun: measurable target; the core is the certain part | 2026-12-21 |
| Components of `snake_oil.pyoil` as subgoals (core both directions, reader and interface, pre-processor, module library, development procedure) | not goals | maldun: closer to nodes than targets; each becomes a goal only with its own measurable target | 2026-12-21 |
| G-CONCEPT.SPLIT: each component of the core is described self-contained and its interfaces are defined, so it can be split into modules | split, after TL | maldun: measurable (extract a component alone and run its checks); long-run aim is that SnakeOIL one day replaces the current way of working with skills | 2026-12-21 |
| G-CONCEPT.PROOF (first example: Tetris, a fresh game; the snake game was dropped because its model exists already; maldun 2026-12-21): one example system is built once the current way (skills) and once from its SnakeOIL description; same acceptance checks written beforehand; succeeded if both pass the same checks and the SnakeOIL way took less development time, the writing of the description included | proposed, last | maldun: measurable form of the long-run aim (NFR-11, draft). Open: the example, how time is measured (people time, agent time, tokens, gates), order effect between the two builds, who writes the checks | 2026-12-21 |
| G-CONCEPT.DIST: the distribution of SnakeOIL is defined; a build artifact and a CI pipeline exist and are checked | split, after SPLIT | maldun 2026-12-22: the format is decided after the concept goals have advanced; measurable: a build artifact and a CI pipeline (OC-1 to OC-3 of the subgoal) | 2026-12-22 |
| G-CONCEPT.OWN: maldun writes a small model from scratch with the documentation and examples only, and records what goes wrong (test M-E of G-MVP, deferred) | split, independent | maldun 2026-12-22: measurable by the record (OC-1, OC-2 of the subgoal); weaker evidence for NFR-1 because maldun designed the language | 2026-12-22 |
| Imports | own goal G-IMPORT | maldun 2026-12-21 | 2026-12-21 |

## Not goals (nodes named in the concept draft, for later)
Core in both directions (candidate G-REVERSE), reader and interface, pre-processor (SnakeAlcohol), module library (SnakeLib, candidate G-SNAKELIB), development procedure (candidate G-SNAKE, G-SELF). Noted only.

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Mirrored by the model file of the core, not changed |
| FR-2 | in | Mirrored by the model file of the core, not changed |
| FR-3 | in | Mirrored by the model file of the core, not changed |
| FR-4 | in | Mirrored by the model file of the core, not changed |
| FR-5 | in | Mirrored by the model file of the core, not changed |
| NFR-10 | in | Addendum draft: modularity (G-CONCEPT.SPLIT) |
| NFR-11 | in | Addendum draft: productivity (G-CONCEPT.PROOF) |
| FR-14 | out | Goal G-IMPORT |
| FR-15 | out | Goal G-IMPORT |
| FR-16 | out | Goal G-IMPORT |
| FR-17 | out | Goal G-IMPORT |
| FR-18 | out | Goal G-IMPORT |
| FR-19 | out | Goal G-IMPORT |
| NFR-8 | out | Goal G-IMPORT |
| NFR-9 | out | Goal G-IMPORT |
| STAB-1 | out | Goal G-IMPORT |
| FR-20 | out | Later: module library, not in this goal |
| FR-21 | out | G-BEHAVIOR |
| FR-22 | out | G-IMPORT.PROMISE |
| FR-23 | out | G-IMPORT |
| FR-24 | out | G-OVERLAY |
| FR-25 | out | G-OVERLAY |
| FR-26 | out | G-OVERLAY |
| FR-27 | out | G-OVERLAY |
| FR-28 | out | G-CHECK |
| NFR-13 | out | G-OVERLAY |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-12 | in | Addendum draft: distribution (G-CONCEPT.DIST) |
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
| Core (translator) | real | The thing the model describes |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|
| G-CONCEPT.JOIN | | |
| G-CONCEPT.TL | | |
| G-CONCEPT.SPLIT | | |
| G-CONCEPT.PROOF | | |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | Interview 2026-12-21 |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
