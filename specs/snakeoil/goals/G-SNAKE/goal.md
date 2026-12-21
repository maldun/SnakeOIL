# Goal G-SNAKE – The Snake game is built from its model alone

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: The Snake model says enough that coding agents build the game from it without further questions; the language grows where the game needs it.
- Exit criterion: OC-1 to OC-5 hold (VAL-nnn to be set in Plan).
- Supervision: supervised
- Accepted by: –
- Line of work: goal/snake
- Subgoals: – (split to be checked after Explore)
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-20

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given only the model of the game, when a coding agent implements it, then the program passes the acceptance scenarios of the game without a further question | FR-9, FR-11 |
| OC-2 | Given the same model, the same scenarios and a fixed seed for every random choice (such as the place of the food), when the game is run again, then it gives the same sequence of states and the same result; the scenarios and the recorded runs are written so that a second implementation in another language can be checked against them | FR-12 |
| OC-3 | Given a rule of the game that says what happens (an effect, a key press, the passing of time), when it is written in the language and translated, then the result states it as a checkable element, not only as prose | FR-4, FR-5 |
| OC-4 | Given a Python programmer new to the new forms, when they write them in a model, then the file is checked like Python, the result means the same in SysML, and other SysML tools accept it | FR-1, FR-2, FR-3, NFR-1, NFR-5, NFR-6, NFR-7 |
| OC-5 | Given a new form used wrongly or left incomplete, when translated, then the user sees the place and name, no output is presented as valid, and the same model gives the same result again | FR-13, NFR-2, NFR-3 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, reference tooling and model comparison of G-MVP | real | |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| language extensions and demonstrator as two subgoals | open | to be counted after Explore | 2026-12-16 |
| termination proof as a follow-up subgoal | split (follow-up) | show both directions of behavioural proof: (1) claim that every game ends; (2) the search fails with a counterexample (the snake circles in a free area forever), a hole of the model; (3) close it with a rule, a counter that ends the game after W*H steps without food; (4) the proof now holds (a variant, the pair of free fields and steps left, decreases on every step; a bounded search on small boards confirms it); (5) the scenarios of this goal still pass, except that a long wander ends the game | 2026-12-20 |
| second implementation in another language (Rust first, Rattle later) | later goal | this goal builds the Python implementation and the language-neutral scenarios and recorded runs; the second implementation then checks that the model alone is enough (reproducibility) | 2026-12-20 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | every new form stays Python |
| FR-2 | in | every new form has a SysML meaning |
| FR-3 | partly | only what the game needs, such as collections of values |
| FR-4 | in | rules of the game as checkable statements |
| FR-5 | in | events, time, effects |
| FR-6 | out | G-CHECK |
| FR-7 | out | G-CHECK |
| FR-8 | out | G-REVERSE |
| FR-9 | in | |
| FR-10 | out | G-MVP; its checks stay green |
| FR-11 | partly | the game; compiler and sketch tool are other goals |
| FR-12 | in | |
| FR-13 | in | new forms need their diagnostics |
| NFR-1 | in | |
| NFR-2 | in | |
| NFR-3 | in | |
| NFR-4 | out | unchanged, held by G-MVP |
| NFR-5 | in | |
| NFR-6 | in | |
| NFR-7 | in | |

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
