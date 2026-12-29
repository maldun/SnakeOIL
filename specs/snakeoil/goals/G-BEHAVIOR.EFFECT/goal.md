# Goal G-BEHAVIOR.EFFECT – One step changes the data of a model.

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-BEHAVIOR
- Statement: The step "close" of the pomodoro, written as ordinary code, becomes changes that a tool can read; what the step does not mention is unchanged.
- Exit criterion: OC-1 to OC-4 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/behavior.effect
- Subgoals: –
- Status: Agreed
- History: Agreed confirmed in Emacs on 2026-12-28
- Note (2026-12-22): split decided by maldun, text drafted by the agent. Prototype `prototype/effect/` (2026-12-22): works for assignments and conditions.
- Note (2026-12-22, agreed by maldun in chat): also takes fixed choices (`Enum`) and values calculated from others (`@property`), gaps 1 and 9 of `ideas/alarm-clock-gaps.md`.
- Note (2026-12-28): Explore interview with maldun, six topics; decisions in section "Explore". OC-4 was added by the agent for the two items of the note above, which no OC covered; it is agreed together with the goal. Out of scope (other goals): `@on`, `@after` and time (EVENT), lists (LIST), unsafe promises (UNSAFE), example runs (REPLAY). EFFECT cannot merge before G-REDEFINE, whose `default =` (T-88) it changes.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given the step "close", when translated, then the task's new condition and "no current task" are elements of the result in the order written, and no part of the step is only a comment | G-BEHAVIOR OC-1, FR-2 |
| OC-2 | Given a value that a step changes, when translated, then the result states its value at the start, not a fixed value | G-BEHAVIOR OC-3 |
| OC-3 | Given a step that is not marked, or uses something that cannot be checked, or changes something to a value of the wrong kind, when translated, then the user is told, with file and line, and nothing is written | G-BEHAVIOR OC-4 |
| OC-4 | Given the fixed choice open/closed with its values and a value calculated from others, when translated, then the result holds a fixed choice with the same values (or, if the reference tooling refuses values, its names and a warning for each lost value) and the calculated value as a formula over the others; a step that assigns to the calculated value is reported with file and line, and nothing is written | G-BEHAVIOR OC-3, FR-2 (drafted by the agent 2026-12-28) |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| State machines and parts of G-MVP | real | Extended |
| `default =` for every literal value (G-REDEFINE, T-88, A-92) | real, not merged yet | EFFECT writes `default :=` instead; it builds on `goal/redefine` and merges after it |
| Reference tooling (pilot) for `default :=`, fixed choices with values, calls between steps | to be tried | R-22 of `tls-addendum-effect.md`; prototype round 09 before Plan |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| FR-2 | in | Home of this item in G-BEHAVIOR |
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
| NFR-1 | out | Home is G-BEHAVIOR.SELF; it holds for every step |
| NFR-2 | in | Home of this item in G-BEHAVIOR |
| NFR-3 | out | Home is G-BEHAVIOR.UNSAFE; it holds for every step |
| NFR-4 | out | Not part of this step |
| NFR-5 | in | Home of this item in G-BEHAVIOR |
| NFR-6 | out | Home is G-BEHAVIOR.RUNS; it holds for every step |
| NFR-7 | out | Not part of this step |
| NFR-8 | out | Not part of this step |
| NFR-9 | out | Not part of this step |
| NFR-10 | out | Not part of this step |
| NFR-11 | out | Not part of this step |
| STAB-1 | out | Not part of this step |

## Explore (2026-12-28)
Interview of maldun by the agent (Opus), one topic at a time; each decision was the agent's guess and maldun's "yes" unless the row says otherwise. Sources: `prototype/effect/`, `ideas/alarm-clock-gaps.md`, `ideas/alarm-clock-realization.md`, `ideas/pomodoro-sketch.pyoil`, `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil`.

### Decisions
| # | Topic | Decision | By | Date |
|---|---|---|---|---|
| E-1 | Where a step lives | Two forms with the same meaning: a method of the part (`def close(self)`), and a function in the machine. SysML: `action close` inside the `part def`; in the machine also `action close` (a usage, not `action def`) with `inout ref part` parameters inside the `state def`; an `action def` there cannot assign a value of the machine (round 09). The Python does not change | maldun | 2026-12-28 |
| E-2 | A step in the machine | Written `def close(self, p: Pomodoro)`, where `self` is the machine (as `self` in a requirement written as a class), or `@staticmethod def close(p: Pomodoro)` (D-10). For steps D-10 becomes a choice, not a rule. Accepted without `@on` until EVENT exists | maldun (the `self` form is maldun's addition) | 2026-12-28 |
| E-3 | Values of a machine | A machine may have values of its own; a step reads and changes them by the rules of a part's values | maldun | 2026-12-28 |
| E-4 | Start values (OC-2) | Every literal value of an attribute is written `default :=` (initial value, a subclass may redefine it), not `default =`; one rule, like the FB-04 decision, and it covers a step in another file. A value that no step changes stays unchanged by the rule "not mentioned is unchanged". The approved expected files change through staging | maldun | 2026-12-28 |
| E-5 | An attribute without a value that a step changes | Allowed; no start value is written, it is given when the part is created | maldun | 2026-12-28 |
| E-6 | A value that is calculated | Assigning to a formula, a bound end or a `@property` is an error | agent, no objection | 2026-12-28 |
| E-7 | `assert` in a step | A precondition: a promise that whoever calls the step must keep; a step called while it is false is a mistake in the model, which a checker (G-CHECK) reports. Not a guard; a guard on the transition is EVENT | maldun | 2026-12-28 |
| E-8 | Where an `assert` may stand | Only at the start, before the first change; several are allowed and all must hold; a later one is an error. Promises about the result are UNSAFE (`ensures`) | maldun | 2026-12-28 |
| E-9 | What a precondition may contain | The forms of a requirement of DEMAND (comparisons, `and`, `or`, `not`, `is None`, `is Status.OPEN`, `if a: assert b`) over the parameters of the step and the values of the part or the machine. SysML: a first step `action needs { assert constraint { ... } }` (prototype) | agent, no objection | 2026-12-28 |
| E-10 | A step calls another (gap 7) | Allowed for `@effect` steps of the part or the machine; not in a circle, directly or through others; a circle is an error naming every step in it | maldun | 2026-12-28 |
| E-11 | Meaning of a call | The called step happens at that place, in the order written, also inside an `if`; its precondition is a promise of the caller at that place | maldun | 2026-12-28 |
| E-12 | Other calls | A call to anything that is not an `@effect` step (`len`, `print`, a helper) is an error; the message points to the later goal or to the overlay. Reading a `@property` is not a call | agent, no objection | 2026-12-28 |
| E-13 | Fixed choice (`Enum`) in SysML | The values are written: `enum def Status :> String { enum OPEN = "active"; ... }`, if the pilot accepts it; otherwise the names alone and a warning for each value that is lost | maldun | 2026-12-28 |
| E-14 | Values of a fixed choice | All texts, all whole numbers or all `auto()` (then the names alone). Mixed kinds, a calculated value or two members with the same value are errors | maldun | 2026-12-28 |
| E-15 | Kinds of `Enum` | `Enum`, `StrEnum`, `IntEnum`. `Flag`, `IntFlag` and a method in the class are errors; the docstring becomes `doc` | maldun | 2026-12-28 |
| E-16 | Small points of a fixed choice | A start value of the wrong kind is an error, no silent conversion; `==` and `is` mean the same and are written `==`; a fixed choice may be the type of a step's parameter | agent, no objection | 2026-12-28 |
| E-17 | Getter (`@property`, decided 2026-12-22) | Written `attribute remaining : T = expr;` (`=`, as formulas). The one `return` may use the expressions of a step and `a if c else b`; its return type is required | agent, follows from earlier decisions | 2026-12-28 |
| E-18 | Principle for data types | A kind of data with a counterpart in SysML v2 belongs to the core and is translated into it; any other kind is left to the overlay, which turns it into such forms by a transformation of its own (e.g. a helper calculation is worked out, guided by its type hints, and only the number is written). Added to FR-2 by `tls-addendum-effect.md` | maldun | 2026-12-28 |
| E-19 | A function without a mark | Every function in a part or a machine carries a known mark (`@effect`, `@property`, `@transition`, `@on_entry`, `@on_exit`, a requirement), or it is an error, also if it changes nothing (NFR-3, as A-66). Plan checks what the translator does today; models that relied on a silent drop then get an error | maldun | 2026-12-28 |
| E-20 | What a step may contain | Allowed: assignment to a value of the part, the machine or a part reached through them; `+=`, `-=`, `*=` on numbers; `if`/`elif`/`else`; `assert` at the start; a call of an `@effect` step; a docstring; `pass`. Everything else is an error naming the form (`for`, `while`, a local variable, `try`, `with`, a returned value, `del`, `lambda`, a comprehension, other calls, assigning to a parameter), with the goal where it may come (LIST, UNSAFE, overlay) | maldun | 2026-12-28 |
| E-21 | A value of the wrong kind | The translator checks each assigned value itself, without relying on mypy: an Enum member only to that Enum; a whole number also to a decimal; `None` only to a part that may be missing; a part only to a member of its type. mypy stays recommended (it also finds the swapped lines of "close") | maldun | 2026-12-28 |
| E-22 | Errors | As today, the translator stops at its first error; not changed by EFFECT | agent | 2026-12-28 |

### Open points
| # | Question | State | Owner |
|---|---|---|---|
| EO-1 | Does the pilot accept `default :=` together with `attribute :>> x = 100;` in a subclass, a fixed choice with values, which SysML form of a call means "do that action here" (e.g. `then perform ac.set { in time = time; }`), and a step in the `state def` that changes a value of the machine itself (E-2, E-3)? | Answered by round 09 (2026-12-28/29, commit aa8322e on `prototype/effect`): `default :=` works, also in subclasses and over three levels; `enum def Status :> String { enum OPEN = "active"; ... }` is accepted (the pilot also accepts a wrong kind and duplicate values, so the translator checks them, E-14, E-16); a call is `perform action <name> references ac.set { in time = go::time; }` (`go` = calling step; plain `in time = time` is accepted but wrong, it reads the called step's own parameter; tests check resolved names); a step in the `state def` that changes a machine value must be an `action` usage (E-1) | maldun decided E-1, round closed |
| EO-2 | How a transition refers to a step of each form (E-1), especially a method of the part | Not tried | G-BEHAVIOR.EVENT |
| EO-3 | The `self` form (E-2) also for guards and entry and exit actions | Open, OQ-23 | not EFFECT |
| EO-4 | Kinds of data without a counterpart (dict, set, tuple, dataclass, helper functions) | OQ-22 | G-OVERLAY; lists G-BEHAVIOR.LIST |
| EO-5 | What the translator does today with an unmarked function in a part (E-19) | Answered 2026-12-29: an error in a part, a state and a machine, nothing is dropped silently; details in `plan-notes.md` | Plan |
| EO-6 | Gap 5 (the time of a timer changes while it runs) | Not part of EFFECT | G-BEHAVIOR.EVENT |

### Prototype
`prototype/effect/` (2026-12-22) answered: assignments, `+=`, `if`/`else` and a precondition become SysML that the pilot accepts. Round 09 (EO-1) ran and is closed (aa8322e on `prototype/effect`); validated by maldun.

### Reading of the two forms (2026-12-29, for `validation.md` rows "a SysML reader")
Round 09 left two questions for a SysML reader. The agent (Opus) answered them from the library of the pinned pilot (2026-09.1: `Actions.sysml`, `Parts.sysml`, `Objects.kerml`, `Performances.kerml`) and from the pilot's resolved model. A throwaway probe (not committed) printed `isComposite`, `isReference`, the multiplicity and all supertypes of each action usage of a small model with `perform action s1 references ac.set { in time = go::time; }` inside `action go` of a `state def`, and `action close` plus `perform action p references close` in a `part def`. What follows is the reading; maldun decides whether it settles the two rows.

1. **Is the report's reading of `perform` right (Q-3, ASM-D)?** Yes, with one correction. The report says `s1` is an action usage owned by the calling action whose performance is a performance of `ac.set`. The pilot shows that `s1` is a reference, not a composite subaction (`isComposite=false`, `isReference=true`). Its supertypes are the chain `go::ac.set`, and through it `Part::ownedActions` and `Object::ownedPerformances`, but not `Action::subactions` (`go` itself has those). So the performance of `set` is owned by the part `ac`, and its `this` is `ac` (`Parts.sysml`: "The this reference of an ownedAction is always its owning Part"). `go` only points to it. The succession `first start; then s1; then done;` places that performance after the start of `go` and before its end. This is the meaning that E-11 wants: the step of `ac` happens at that place, in the written order, and its assignments change `ac`'s values. It also explains why the arguments must be qualified: `s1` specializes `ac.set`, so inside its body a plain `time` finds `set`'s own parameter first. Not checked: the binding of the arguments when the model runs (the pilot does not run models).
2. **Does a declared `action` outside any succession say when it is performed?** No, it does not say when. It does say where.
   - `action close` in a `part def` is composite and specializes `Part::ownedActions` (`0..*`) and `Occurrence::timeEnclosedOccurrences`: each performance belongs to the part and lies within the part's lifetime.
   - `action go` in a `state def` specializes `Action::subactions` and `Performance::subperformances`: each performance lies within a performance of the machine.
   - No order and no trigger come from the declaration; order comes only from a succession or a `perform` (as above), and a trigger only from a transition (EVENT).
   - "How often" is not fixed either. The pilot gives neither an implied multiplicity (`mult=none`), unlike the attribute `alarm` next to them, so the `0..*` of the library feature applies. This agrees with the specification (SysML v2.0, formal/2025-09-03, read here only as quoted by webel.com.au, not from the document itself): an implied `[1..1]` is given only to attribute, item (including part) and port usages owned by a definition or a usage, not to action usages. The OMG issue SYSML21-172 ("Default multiplicities are not managed correctly") is open; if it changes this rule, recheck here.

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
| Explore | in progress | Interview done 2026-12-28; goal agreed and `tls-addendum-effect.md` signed and merged the same day; round 09 (EO-1) closed and validated by maldun (checks 1 to 4 agree with the report). `prototype/effect/README.md`, section "Explore" above, `tls-addendum-effect.md` |
| Plan | in progress | Take-over mode: review as usual (2026-12-29). EO-5 answered, notes in `plan-notes.md` |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
