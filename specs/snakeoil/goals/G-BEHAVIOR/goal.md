# Goal G-BEHAVIOR – A model says what happens, not only what exists

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A programmer describes what a system does (events, passing of time, changes of its data) so that nothing is left to guess unless the model marks it as open; the language is developed on the pomodoro app and tried on an app and a simulation that maldun writes.
- Exit criterion: OC-1 to OC-6 hold for the pomodoro model and OC-7 for the simulation; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior
- Subgoals: G-BEHAVIOR.EFFECT, G-BEHAVIOR.EVENT, G-BEHAVIOR.LIST, G-BEHAVIOR.UNSAFE, G-BEHAVIOR.RUNS, G-BEHAVIOR.SELF, G-BEHAVIOR.MINISIM, G-BEHAVIOR.DEMAND, G-BEHAVIOR.REPLAY
- Status: Proposed
- Note (2026-12-22): drafted by the agent at maldun's request, from the discussion of `ideas/pomodoro-sketch.pyoil`. FR-21 is a draft item in `tls-addendum-promises.md`. Order (maldun, 2026-12-22): this iteration goal goes first; G-SNAKE and G-CONCEPT wait. Changed later the same day: G-IMPORT runs in parallel, starting with G-IMPORT.PAIR.
- Note (2026-12-23, decided by maldun in chat): the requirements shared between the subgoals are frozen when the first sibling of G-BEHAVIOR.DEMAND enters Plan, not now; `goal_check` keeps reporting GL5 for them until then. Text drafted by the agent.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the step "close" of the pomodoro (the current task becomes closed, then there is no current task), when the model is translated, then both changes are elements of the result and not text in a comment, and what the step does not mention counts as unchanged | FR-2, FR-5 |
| OC-2 | Given "the work time is over" and "the user chooses close, continue or switch", when the model is translated, then the passing of time and each choice with its data (which task) are elements of the result, and the model needs no hand-made counter or button flag | FR-5 |
| OC-3 | Given the list of tasks, the current task that may be missing, and the two conditions open and closed, when the model is translated, then each appears in the result with its limits, the rule "the task being worked on is open" is stated over them, and other tools accept the result | FR-3, FR-4, NFR-5 |
| OC-4 | Given a step with something the language cannot check, when it is not marked, or marked without its full promise, then the user is told what is missing, with file and line, and nothing is written; with the full promise it is accepted and listed as not proven | FR-21, FR-13, NFR-3 |
| OC-5 | Given the pomodoro model, when a Python programmer opens it, then the usual editor and style checks work on it, and translating it twice gives the same result | FR-1, NFR-1, NFR-2 |
| OC-6 | Given only the pomodoro model with its example runs, when two coding agents that know nothing of each other build the app, then both reproduce every example run, and wherever they differ the model had marked the point as open | FR-9, NFR-6 |
| OC-7 | Given a very simple simulation written in the language, when a program is built from it, then its result agrees with a known answer within the deviation the model allows, and a second run gives the same result | FR-5, FR-9 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator, reference tooling and state machines of G-MVP | real | States, guards and entry actions exist; bodies of actions are written as comments today |
| Target forms in SysML | tried by hand | 2026-12-22: the reference tooling accepted hand-written assignments, `if`, list change, timer, event and foreign code. It also accepted a number assigned to a fixed choice and foreign code that is no valid Python, so those checks are ours |

## Decisions so far
| Decision | By | Date |
|---|---|---|
| Code in a model is allowed, but enclosed and marked | maldun | 2026-12-22 |
| Uncheckable code without a promise is an error (settles question 9 of `ideas/formal-checks-goal-notes.md`, against the recommendation there) | maldun | 2026-12-22 |
| The enclosure is a decorator on a whole function (`@effect`), not a `with` block (question 8) | maldun asked for `@effect` in the sketch; `with` was also offered, to confirm | 2026-12-22 |

## Open questions (Explore)
| Question | Proposal |
|---|---|
| What does silence in a model mean? | "Unchanged" for data, an error for a missing step; freedom only where marked, e.g. `any_of(...)` |
| How large is the checkable part? | Layers 0 and 1 of `ideas/formal-checks-goal-notes.md`, plus lists as far as the pomodoro needs them. That note keeps lists without a fixed bound out of the checkable part: to settle |
| What happens to an event that arrives in a state that does not name it, or whose precondition fails? | Ignored and not offered to the user; to decide, the sketch does not say |
| Does the pause wait for "ok"? Where does "close" lead? Does "switch" start the timer at once? May "add" and "save" be used in every state? | The lines marked GUESS in the sketch |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| SELF: maldun describes a different app by model and by prompt, weak builders, blind comparison | split, after EFFECT to UNSAFE | maldun: a double blind experiment; the structure must help a weak builder more than a prompt does | 2026-12-22 |
| Fully blind test with a fresh example, no name yet | later subgoal, after the language is specified more clearly | maldun: the alarm clock of SELF is used openly to develop the language, so it can no longer be blind | 2026-12-22 |
| DEMAND: how a requirement states its demand (function, class, `if` and `assert`), for parts only | split, before EFFECT | maldun: signed in `draft-rule-forms.md`, decision 2; needs no states and no events | 2026-12-22 |
| REPLAY: example runs are read and agree with the model | split, after EVENT, before RUNS | maldun, in chat: no goal owned it, and the alarm clock needs it | 2026-12-22 |
| MINISIM: maldun writes a very simple simulation, all steps slowly and together | split, alongside the others | maldun: the deeper experiment; numbers, time steps and repetition are not covered by the pomodoro | 2026-12-22 |
| 1. EFFECT: the step "close" alone, with the current task and the fixed choice open/closed (OC-1, part of OC-3) | split, first | The central risk in its smallest form | 2026-12-22 |
| 2. EVENT: the whole flow of the pomodoro with timers and choices (OC-2) | split | Builds on 1; needs no list yet if one task is given | 2026-12-22 |
| 3. LIST: many tasks, add, switch (rest of OC-3) | split | Own risk: how much of a list can be checked | 2026-12-22 |
| 4. UNSAFE: save to a file with a promise (OC-4) | split | Needed by G-IMPORT.PROMISE | 2026-12-22 |
| 5. RUNS: example runs in the model, two independent builds (OC-6) | split, last | Shows whether 1 to 4 were enough | 2026-12-22 |

## Relation to other goals
- **G-SNAKE** claimed events, time and effects too (its OC-3 to OC-5). maldun, 2026-12-22: the forms are built here, G-SNAKE uses them for the game.
- **G-CHECK** proves rules such as `always(...)`; this goal only delivers something a checker can read.
- **G-IMPORT.PROMISE** needs subgoal 4.
- **G-CONCEPT.OWN** asks whether the documentation alone is enough to write a valid model, without any help. SELF asks whether the finished model is enough to build from, and allows help with the language. They stay separate.

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Every new form stays Python |
| FR-2 | in | Every new form has a SysML meaning |
| FR-3 | in | Only what the example needs: lists, fixed choices, "none or one" |
| FR-4 | in | Rules over the states are stated; checking them is G-CHECK |
| FR-5 | in | Events, time and effects: the core of this goal |
| FR-6 | out | G-CHECK |
| FR-7 | out | G-CHECK; this goal delivers what a checker can read |
| FR-8 | out | G-REVERSE |
| FR-9 | in | Shown on the pomodoro (OC-6); the game demonstrator stays with G-SNAKE |
| FR-10 | out | G-MVP; its checks stay green |
| FR-11 | out | G-SNAKE, G-SELF, G-SKETCH |
| FR-12 | out | G-SNAKE |
| FR-13 | in | New forms need their messages |
| FR-14 | out | G-IMPORT |
| FR-15 | out | G-IMPORT |
| FR-16 | out | G-IMPORT |
| FR-17 | out | G-IMPORT |
| FR-18 | out | G-IMPORT |
| FR-19 | out | G-IMPORT |
| FR-20 | out | G-SNAKELIB |
| FR-21 | in | Code that cannot be checked, with its promise; draft in `tls-addendum-promises.md` |
| FR-22 | out | G-IMPORT.PROMISE |
| FR-23 | out | G-IMPORT |
| FR-24 | out | G-OVERLAY |
| FR-25 | out | G-OVERLAY |
| FR-26 | out | G-OVERLAY |
| FR-27 | out | G-OVERLAY |
| FR-28 | out | G-CHECK |
| NFR-13 | out | G-OVERLAY |
| NFR-14 | out | Belongs to G-CHECK |
| NFR-1 | in | New forms must be readable for a Python programmer |
| NFR-2 | in | Holds for every new form |
| NFR-3 | in | Nothing is turned silently into a comment any more |
| NFR-4 | out | Unchanged, held by G-MVP |
| NFR-5 | in | The results stay usable by other tools |
| NFR-6 | in | Regular enough for a coding agent |
| NFR-7 | out | Unchanged, held by G-MVP |
| NFR-8 | out | G-IMPORT |
| NFR-9 | out | G-IMPORT |
| NFR-10 | out | G-CONCEPT.SPLIT |
| NFR-11 | out | G-CONCEPT.PROOF |
| STAB-1 | out | G-IMPORT |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Language library, reader, writer, messages | real | Extended by this goal |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|
| G-BEHAVIOR.EFFECT |Mal'Dun Finsterschreck |2026-12-28 |
| G-BEHAVIOR.EVENT | | |
| G-BEHAVIOR.LIST | | |
| G-BEHAVIOR.UNSAFE | | |
| G-BEHAVIOR.RUNS | | |
| G-BEHAVIOR.SELF | | |
| G-BEHAVIOR.MINISIM | | |
| G-BEHAVIOR.DEMAND | | |
| G-BEHAVIOR.REPLAY | | |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | `prototype/effect/README.md`, `ideas/pomodoro-sketch.pyoil`, `tls-addendum-promises.md`, `ideas/formal-checks-goal-notes.md`, `ideas/snake-goal-notes.md` |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
