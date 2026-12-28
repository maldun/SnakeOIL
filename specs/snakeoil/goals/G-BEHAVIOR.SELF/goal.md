# Goal G-BEHAVIOR.SELF – maldun describes a different app, tested blind

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: maldun writes the model of an app of their own choice, not the pomodoro, and an ordinary prompt for the same app; weak coding agents build it from one or the other, and a blind comparison shows whether the structure of the model leads them closer to what was meant.
- Exit criterion: OC-1 to OC-5 hold; VAL-nnn to be set in Plan. The goal is met when the comparison is done and recorded, whichever way it ends.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.self
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-22): corrected from a first draft that used the pomodoro again; a different app makes it a double blind experiment. The language is developed on the pomodoro, so this app cannot have shaped it. The agent does not write into maldun's model file. Proposed place: `input/self/`. Not to be confused with the candidate goal G-SELF (the compiler described in its own language).

- Note (maldun, 2026-12-22): the alarm clock is **not a blind test**. The language needs a clearer specification first, so the helping agent may see, discuss and extend this model. Results of builds from it count as experiments on the language, not as evidence for OC-1 to OC-3 and OC-5. A fully blind test follows as a later subgoal with a fresh example.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the finished model, when a person asks what the app was meant to do, then maldun had written that down, with example runs, before the first build, and no builder and no helping agent has seen it | G-BEHAVIOR OC-6 |
| OC-2 | Given only the model, or only the prompt, when weak agents that know nothing of the discussion build the app, then all builds had the same tools, limits and number of attempts, and each guess they reported is recorded | G-BEHAVIOR OC-6 |
| OC-3 | Given the finished builds without a hint which is which, when maldun judges them against the sealed intention, then every deviation is recorded as a gap of the model, a gap of the language, or a mistake of the builder; only then are the builds named | G-BEHAVIOR OC-6 |
| OC-4 | Given the writing of the model, when it ends, then the record says what maldun could not express or did not understand, and which form of the language was changed for it | G-BEHAVIOR OC-5, FR-1, NFR-1 |
| OC-5 | Given the builds of both ways, when the sealed example runs and further inputs are tried on each, then a report says by the definition of "better" below, fixed before the first build, how close each way came to the intention, how often its builds behaved the same, and whether the model did better | G-BEHAVIOR OC-6 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| G-BEHAVIOR.EFFECT, EVENT, LIST, UNSAFE | not built | The forms as developed on the pomodoro |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## What "better" means
maldun, 2026-12-22: the goal is to give the builder a structured way to the program, in contrast to a prompt. It shows with a weak builder (a local model or a small one such as Haiku), because a strong one fills the gaps of a poor description by itself.

maldun, 2026-12-22: outcomes must also be reproducible: building the app again from the model gives an app that behaves the same. Same behaviour is meant, not the same code.

The measures (text by the agent; the margin of 20 points and the writing of both descriptions confirmed by maldun, 2026-12-22):

| Measure | Role | How |
|---|---|---|
| Hits: share of the sealed example runs a build passes | decides | The same runs for every build, tried by a script |
| Same behaviour: how often the builds of one way do the same | decides together with the hits (maldun, 2026-12-22) | Every pair of builds of one way gets the same inputs: the sealed runs and further inputs without a given answer. Counted is the share on which both do the same, right or wrong |
| Guesses, size of the description, cost of the build | reported only | Counted, never used to decide afterwards |

- The model is **better** if its builds pass clearly more sealed runs than those of the prompt; the margin is 20 percentage points between the middle values of both ways. Its builds must also behave the same at least as often as those of the prompt (proposal of the agent).
- It is **not better** in every other case, also if the prompt wins. That result is recorded in the same way.
- Same behaviour alone proves little: five builds can agree and all be wrong. So it is always reported next to the hits. Where builds differ on a point the model marked as open, the difference is listed but not counted against it.
- Five builds per way and builder. A single weak build is luck, good or bad.
- One app shows it for this app only.

## Procedure (proposal of the agent, maldun to confirm)
1. maldun writes the intention and the example runs into a sealed file and shows it to no agent. The runs say what goes in and what must come out, so that a script can try them on every build.
2. maldun writes the model. The helping agent answers questions on the language and reports what the translation says; it does not comment on what the app should do.
3. maldun writes the prompt, the way they would normally do, **after** the model. By then the app is thought through, which helps the prompt: if the model still wins, the order was not the reason.
4. Weak agents build, five times per way: one group gets the model and a short guide to the language (they have never seen it), the other gets the prompt. Exact model versions are recorded.
5. The builds get neutral names in random order. A script tries the sealed runs, maldun judges the rest, and only then are the names opened.
6. The deviations are sorted into gaps of the model, of the language, of the prompt, and mistakes of the builder.

## Open questions
| Question | Proposal |
|---|---|
| Which weak builders? | One local model and Haiku, both ways each; a strong model once as a check that the app can be built at all |
| Do builders get the model as written or its translation? | As written; the translation as a later variant |
| How do all builds offer the same way in for the example runs? | Model and prompt both name the same simple command-line use |
| Do builders see any example runs? | No in both groups, although runs in the model are a feature of the language (G-BEHAVIOR.RUNS); otherwise the comparison would measure the runs and not the structure |
| Relation to G-CONCEPT.PROOF | PROOF measures development time (NFR-11), SELF measures hits with a weak builder; "better" here does not say "faster" |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | Home of this item in G-BEHAVIOR |
| FR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| FR-3 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-4 | out | Home is G-BEHAVIOR.LIST; it holds for every step |
| FR-5 | out | Home is G-BEHAVIOR.EVENT; it holds for every step |
| FR-6 | out | Not part of this step |
| FR-7 | out | Not part of this step |
| FR-8 | out | Not part of this step |
| FR-9 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| FR-10 | out | Not part of this step |
| FR-11 | out | Not part of this step |
| FR-12 | out | Not part of this step |
| FR-13 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| FR-14 | out | Not part of this step |
| FR-15 | out | Not part of this step |
| FR-16 | out | Not part of this step |
| FR-17 | out | Not part of this step |
| FR-18 | out | Not part of this step |
| FR-19 | out | Not part of this step |
| FR-20 | out | Not part of this step |
| FR-21 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| FR-22 | out | Not part of this step |
| NFR-1 | in | Home of this item in G-BEHAVIOR |
| NFR-2 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-3 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| NFR-4 | out | Not part of this step |
| NFR-5 | out | Home is G-BEHAVIOR.EFFECT; it holds for every step |
| NFR-6 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| NFR-7 | out | Not part of this step |
| NFR-8 | out | Not part of this step |
| NFR-9 | out | Not part of this step |
| NFR-10 | out | Not part of this step |
| NFR-11 | out | Not part of this step |
| STAB-1 | out | Not part of this step |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Language library, reader, writer, messages | real | Changed where the step needs it |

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
