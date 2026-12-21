# Goal G-CONCEPT.SPLIT – The core can be split into modules

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONCEPT
- Statement: The description of each component of the core is self-contained and every interface between components is defined, so that the project can easily be split into modules (later: separate repositories) that can be worked on, checked and replaced on their own.
- Exit criterion: OC-1 to OC-3 hold for every component of the core named in G-CONCEPT.TL; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept.split
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-21): comes after G-CONCEPT.TL, because it works from the model of the core. Long-run aim, measured by its own candidate subgoal G-CONCEPT.PROOF (NFR-11, maldun 2026-12-21), not by this goal: SnakeOIL one day replaces the current way of working with skills, whose modules are less self-contained. First candidate for a replaceable module: the coder (a different coding agent, adapter-style). Components and top-level items are those of G-CONCEPT.TL (proposed mapping, to be confirmed there). Related thoughts of the discussion: external nodes keep their interface requirements, mock and contract suite in the parent and their own specification, code and gates in their repository; the workflow tools assume one tree today.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given one component of the core, when a person copies only its description and the definitions of its interfaces, with stand-ins for its neighbours, to an empty place, then they can read what it must do, run its checks and see them pass, without opening anything else of the project | NFR-10 |
| OC-2 | Given the core, when a person lists its interfaces, then every interface has both sides, a stated purpose, a contract that a check can run against either side, and a stand-in for each side | NFR-10 |
| OC-3 | Given a change to one interface, when a person asks what else must change, then the places are named (the two components, the contract and the stand-ins), and nothing else needs to change | NFR-10 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-CONCEPT.TL (model of the core) | real | The description to be split is the model of the core and its specification |
| Decomposition record, node folders, interface contracts of G-MVP | real | Already hold node specs, interfaces IF-001 to IF-008 and mocks to the extent they exist |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Per component or all components at once | keep together for now | Few components in the core (proposed N-1 to N-4); revisit if the first extraction shows large differences | 2026-12-21 |
| Coder as a replaceable module (adapter) | not in this goal | New component with its own interface; own Explore note first | 2026-12-21 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| FR-2 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| FR-3 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| FR-4 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| FR-5 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| FR-8 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| FR-13 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-1 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-2 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-3 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-4 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-5 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-6 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-7 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-10 |
| NFR-10 | in | Addendum draft: modularity |
| FR-6 | out | Outside the core (proposal, maldun to confirm) |
| FR-7 | out | Outside the core (proposal, maldun to confirm) |
| FR-9 | out | Outside the core (proposal, maldun to confirm) |
| FR-10 | out | Outside the core (proposal, maldun to confirm) |
| FR-11 | out | Outside the core (proposal, maldun to confirm) |
| FR-12 | out | Outside the core (proposal, maldun to confirm) |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Components of the core (proposed N-1 to N-4) | real | Described and delimited by this goal, not rebuilt |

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
