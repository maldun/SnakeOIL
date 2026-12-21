# Goal G-CONCEPT.OWN – A person writes a small model from scratch

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONCEPT
- Statement: maldun writes the model of a small system they know, from scratch, using only the documentation and the examples, and translates it; what goes wrong is recorded, so that it becomes feedback for the language.
- Exit criterion: OC-1 and OC-2 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept.own
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-22): this is test M-E of `manual-tests.md` (VAL-003, VAL-004), deferred out of the validation of G-MVP into a goal of its own. The agent does not write the model and does not help while it is written, only the findings are worked on afterwards (feedback items FB-nn in a later iteration). Limit, stated up front: maldun designed the language, so the result is weaker evidence for NFR-1 than a programmer from the project group who did not; a second person is welcome and would be a separate run. The system to model is maldun's choice.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the documentation and the examples of a release and no help from the agent, when maldun writes the model of a small system of their choice and translates it, then the translation succeeds and the reference check accepts the SysML text, or every obstacle on the way is in the record | NFR-1 |
| OC-2 | Given that attempt, when maldun lists what happened, then the record names every warning about a reserved name, every rejection by the pilot, every construct that was missing and every message that was not understood, each with the place in the model, so that each can become a feedback item | NFR-1 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, documentation, examples and reference check of G-MVP (`v0.1.0`) | real | Used as released |
| Test M-E of `manual-tests.md` (table "Model / What happened") | real | The record is kept there or in a file next to the model |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Writing the model and recording the findings | keep together | One sitting; the record is the result | 2026-12-22 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-2 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-3 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-4 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-5 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-8 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-13 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| NFR-1 | in | Usability: a Python programmer writes a small model from the documentation and examples alone |
| NFR-2 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| NFR-3 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| NFR-4 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| NFR-5 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| NFR-6 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| NFR-7 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-1 from the user's side |
| FR-6 | out | Outside the core (proposal, maldun to confirm) |
| FR-7 | out | Outside the core (proposal, maldun to confirm) |
| FR-9 | out | Outside the core (proposal, maldun to confirm) |
| FR-10 | out | Outside the core (proposal, maldun to confirm) |
| FR-11 | out | Outside the core (proposal, maldun to confirm) |
| FR-12 | out | Outside the core (proposal, maldun to confirm) |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| The released translator and reference check | real | `v0.1.0` |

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
