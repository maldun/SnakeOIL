# Goal G-SNAKE – The Snake game is built from its model alone

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: The Snake model says enough that coding agents build the game from it without further questions; it uses the language forms that G-BEHAVIOR builds.
- Exit criterion: OC-1 and OC-2 hold (VAL-nnn to be set in Plan).
- Supervision: supervised
- Accepted by: –
- Line of work: goal/snake
- Subgoals: – (split to be checked after Explore)
- Status: Proposed
- History: Agreed confirmed in Emacs on 2026-12-20; 2026-12-22 (maldun, in chat): the language forms (former OC-3 to OC-5 with their scope items) moved to G-BEHAVIOR, which goes first; this goal waits for it; set back to Proposed by maldun on 2026-12-22 (Verified and Validated were passed through while cycling back to Proposed, not verified or validated)
- Order (maldun, 2026-12-22): set back to Proposed; to be revisited after G-BEHAVIOR.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given only the model of the game, when a coding agent implements it, then the program passes the acceptance scenarios of the game without a further question | FR-9, FR-11 |
| OC-2 | Given the same model, the same scenarios and a fixed seed for every random choice (such as the place of the food), when the game is run again, then it gives the same sequence of states and the same result; the scenarios and the recorded runs are written so that a second implementation in another language can be checked against them | FR-12 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, reference tooling and model comparison of G-MVP | real | |
| Language forms for events, time and effects (G-BEHAVIOR) | not built | Must exist first |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| language extensions and demonstrator as two subgoals | split: the extensions are the goal G-BEHAVIOR | maldun: one place for the language forms, the game uses them | 2026-12-22 |
| termination proof as a follow-up subgoal | split (follow-up) | show both directions of behavioural proof: (1) claim that every game ends; (2) the search fails with a counterexample (the snake circles in a free area forever), a hole of the model; (3) close it with a rule, a counter that ends the game after W*H steps without food; (4) the proof now holds (a variant, the pair of free fields and steps left, decreases on every step; a bounded search on small boards confirms it); (5) the scenarios of this goal still pass, except that a long wander ends the game | 2026-12-20 |
| second implementation in another language (Rust first, Rattle later) | later goal | this goal builds the Python implementation and the language-neutral scenarios and recorded runs; the second implementation then checks that the model alone is enough (reproducibility) | 2026-12-20 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | G-BEHAVIOR builds the forms, this goal uses them |
| FR-2 | out | G-BEHAVIOR builds the forms, this goal uses them |
| FR-3 | out | G-BEHAVIOR builds the forms, this goal uses them |
| FR-4 | out | G-BEHAVIOR builds the forms, this goal uses them |
| FR-5 | out | G-BEHAVIOR builds the forms, this goal uses them |
| FR-6 | out | G-CHECK |
| FR-7 | out | G-CHECK |
| FR-8 | out | G-REVERSE |
| FR-9 | in | |
| FR-10 | out | G-MVP; its checks stay green |
| FR-11 | partly | the game; compiler and sketch tool are other goals |
| FR-12 | in | |
| FR-13 | out | G-BEHAVIOR builds the forms, this goal uses them |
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
| NFR-1 | out | G-BEHAVIOR builds the forms, this goal uses them |
| NFR-2 | out | G-BEHAVIOR builds the forms, this goal uses them |
| NFR-3 | out | G-BEHAVIOR builds the forms, this goal uses them |
| NFR-4 | out | unchanged, held by G-MVP |
| NFR-5 | out | G-BEHAVIOR builds the forms, this goal uses them |
| NFR-6 | out | G-BEHAVIOR builds the forms, this goal uses them |
| NFR-7 | out | Unchanged, held by G-MVP |

## What the goal starts from
- Model `examples/snake_game.pyoil` (REQ-REF-014, amendment A-33). It was added while G-MVP was open and is developed further only here.
- Prototype and its decision table: `../../prototype/snake/` (played and accepted by maldun, 2026-12-16).
- Explore notes with the candidate extensions: `../../ideas/snake-goal-notes.md`.
- Proof of termination: a follow-up subgoal (see the split check, maldun 2026-12-20). It needs the full-board transition named in the faults below.
- Known faults of the model, left in place until this goal changes it: `grow` has no purpose and reads as firing repeatedly; keys are conditions, not presses; a full board has no transition to `over`; `Eat` places food "at once" although the step order cannot do that.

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
