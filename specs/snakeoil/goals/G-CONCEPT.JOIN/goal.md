# Goal G-CONCEPT.JOIN – An architecture says how its parts are joined and what each answers for

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONCEPT
- Statement: In one model a part can be connected and also answer for requirements, and what reaches the edge of a system can be passed on to a part inside it.
- Exit criterion: OC-1 to OC-6 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept.join
- Subgoals: –
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-22
- Agreement confirmed by maldun on 2026-12-22 (chat) for the text as changed afterwards: OC-6, the chosen form, the start before G-BEHAVIOR (`e7a14d6`); recorded by the agent.
- Note (2026-12-22): drafted by the agent at maldun's request, from the first three gaps of `tls-addendum-overall-architecture.md`, section 6. Goes before G-CONCEPT.TL, which cannot mirror the architecture without it. Decided by maldun (2026-12-22): it starts before G-BEHAVIOR is done, the rest of G-CONCEPT still waits; numbers on requirements (the third gap) belong to it.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a system whose parts are connected with each other, when the model also says that one of these parts answers for a requirement, then it is accepted, and the result shows the connection and the responsibility at the same part | FR-3, FR-4, FR-2 |
| OC-2 | Given a system that receives something at its edge and a part inside that needs it, when the model passes it on, then the result shows one unbroken way from the outside to the inner part; and the same for something that leaves the system | FR-3, FR-2 |
| OC-3 | Given a line that passes on the wrong kind of thing, or in the wrong direction, or names a part, port or requirement that does not exist, when it is translated, then the user is told file, line and reason, and no result is written | FR-13, NFR-3 |
| OC-4 | Given the overall architecture of SnakeOIL as a model, when its four missing lines and its 24 responsibilities are added, then it is translated, the reference tooling accepts it without a warning, and the responsibilities are the same as in the written architecture | FR-3, FR-4 |
| OC-5 | Given the new forms, when a Python programmer opens the model, then the usual editor and style checks find no fault; and every model that worked before gives the same result as before | FR-1, FR-2 |
| OC-6 | Given a requirement with a number and only a text, when a part answers for it, then the result shows the number, the text and the part | FR-4, FR-2 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Translator and reference tooling of G-MVP | real | `connect`, `satisfy`, nested parts exist |
| `ideas/overall_architecture.pyoil` | real | The example of OC-4 |

## Tried on 2026-12-22 (for Plan, technology)
| Question | Result |
|---|---|
| SysML for passing on | `bind model = ModelFinding.model;`, `connect ... to ...` and `interface ... connect ... to ...` inside the system are all accepted. The OMG Annex A vehicle model uses `bind` |
| Wrong type or part of `bind` | The reference tooling accepts it with a warning ("Bound features should have conforming types"), so the check of OC-3 is ours |
| SysML for the responsibility | `satisfy requirement r24 : FR24 by Core;` inside the system, and a path from outside (`by s.SnakeOIL.Core`): both accepted, also with the number `<'FR-24'>` |
| Python: `connect(model, ModelFinding.model)` | No: mypy accepts it, ruff (F821) and pyright (unbound) do not |
| Python: `connect("model", ModelFinding.model)` | Clean in ruff, mypy and pyright. The editor does not notice a typing error in the string; the translator reports it |
| Python: after the class, `connect(SnakeOIL.model, SnakeOIL.ModelFinding.model)` | Clean in all three, and names are checked by the editor; but the line stands outside the system it belongs to |
| Python: `satisfy(FR24, by="ModelFinding")` inside the system | Clean in all three |
| Python: the chosen form below, with variables | `connect` clean in ruff, mypy and pyright; a typing error (`SnakeOIL.modle`) is found by mypy and pyright; runs as real Python with the vocabulary of prototype round 05. `satisfy(..., by=SnakeOIL.ModelFinding)` needs a wider type of `by` (a string only today) |
| The same in the translator of today | The variables are errors, but `connect` and `satisfy` outside a class are only warned about and ignored: they must not be lost any more |

## Chosen form (maldun, 2026-12-22)
"Option 3 is the solution one would do in actual Python. It is clean and explicit. Everything else is not consistent and needs guessing." So: real names, no strings, after the class; variables keep the lines short.

```python
@requirement(id="FR-14")
class UseOtherFiles(Requirement):
    """A model uses definitions of another file."""


class SnakeOIL(Part):
    model: Conjugate[ModelPort]

    class ModelFinding(Part):
        model: Conjugate[ModelPort]


so_model = SnakeOIL.model
finding_model = SnakeOIL.ModelFinding.model
connect(so_model, finding_model)

satisfy(UseOtherFiles, by=SnakeOIL.ModelFinding)
```

## Open questions (Plan)
| Question | Proposal |
|---|---|
| Where does the line stand in the result, although it is written outside the class? | In the innermost part that holds both ends, here `SnakeOIL` |
| Do the variables appear in the result? | No, they are only short names: the same model without them gives the same result. (`Car = Automobile` for a class stays an alias, as today) |
| Do the forms of today stay valid (`connect` inside the class, `satisfy(..., by="system.sub1")`)? | Yes; `connect(Vocabulary.words, Core.words)` inside the class uses real names already. New examples use names, not strings |
| How deep may a path be (limit D-6)? | As deep as the classes are nested, because the names exist anyway; to confirm in Plan |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Responsibility, passing on and numbers as subgoals of their own | | Proposed: keep together; all are small, and OC-4 needs the first two | |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | in | The new forms pass the usual editor and style checks |
| FR-2 | in | Same meaning in the result |
| FR-3 | in | Own item: ports passed on, parts connected and named |
| FR-4 | in | Own item: which part answers for a requirement |
| FR-5 | out | Not part of this subgoal |
| FR-6 | out | Not part of this subgoal |
| FR-7 | out | Not part of this subgoal |
| FR-8 | out | Not part of this subgoal |
| FR-9 | out | Not part of this subgoal |
| FR-10 | out | Not part of this subgoal |
| FR-11 | out | Not part of this subgoal |
| FR-12 | out | Not part of this subgoal |
| FR-13 | in | A wrong line names the place |
| FR-14 | out | Not part of this subgoal |
| FR-15 | out | Not part of this subgoal |
| FR-16 | out | Not part of this subgoal |
| FR-17 | out | Not part of this subgoal |
| FR-18 | out | Not part of this subgoal |
| FR-19 | out | Not part of this subgoal |
| FR-20 | out | Not part of this subgoal |
| FR-21 | out | Not part of this subgoal |
| FR-22 | out | Not part of this subgoal |
| FR-23 | out | Not part of this subgoal |
| FR-24 | out | Not part of this subgoal |
| FR-25 | out | Not part of this subgoal |
| FR-26 | out | Not part of this subgoal |
| FR-27 | out | Not part of this subgoal |
| FR-28 | out | G-CHECK |
| NFR-1 | out | Not part of this subgoal |
| NFR-2 | out | Not part of this subgoal |
| NFR-3 | in | Wrong ports are refused; the reference tooling only warns |
| NFR-4 | out | Not part of this subgoal |
| NFR-5 | out | Not part of this subgoal |
| NFR-6 | out | Not part of this subgoal |
| NFR-7 | out | Not part of this subgoal |
| NFR-8 | out | Not part of this subgoal |
| NFR-9 | out | Not part of this subgoal |
| NFR-10 | out | Not part of this subgoal |
| NFR-11 | out | Not part of this subgoal |
| NFR-13 | out | Not part of this subgoal |
| NFR-14 | out | Belongs to G-CHECK |
| STAB-1 | out | Not part of this subgoal |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Vocabulary, Core | real | Reading and writing of the two forms |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | in progress | Probes above; `tls-addendum-overall-architecture.md`, section 6 |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
