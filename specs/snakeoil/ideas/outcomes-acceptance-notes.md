# Notes: outcomes and acceptance criteria in a model

Status: question of maldun (2026-12-25), answered by trying it out. **Not planned yet**: no goal, no requirement, no amendment. The recommendations are the agent's. Decided by maldun (2026-12-25): a run keeps its `assert` lines, and the link from a run to a requirement belongs to G-BEHAVIOR.REPLAY.

## The question
How can the language handle outcomes and acceptance criteria today, and can they be written as requirements? It comes from the workflow sketched in `concept/development_workflow.pyoil` of the repository SnakeOILSalesmanSkill: from the vision to top-level requirements, acceptance criteria, outcomes and architecture.

| Term | Says | As a requirement |
|---|---|---|
| Outcome | what a person gets out of it, independent of technology | mostly prose |
| Requirement | what the system must do | exact, with a `constraint` |
| Acceptance criterion | how one decides that it is met | exact if it is about values of the model, otherwise a test or an observation |

## What works today
```python
@requirement(id="OC-1")
class WakesInTime:
    """Given a set alarm, when its time comes, then the person is woken."""

    subject = AlarmClock


@requirement(id="AC-1")
class RingsWhenDue:
    """Accepted when it rings within one second."""

    subject = AlarmClock
    constraint = lambda c: always(implies(c.alarm_due, c.ringing and c.delay <= 1.0))
```

**A criterion that names a result is an exact requirement (maldun, 2026-12-25):** "for this input the system gives this output", like a specified test.

```python
@requirement(id="REQ-1")
class Converts:
    subject = Converter
    constraint = lambda c: always(c.fahrenheit == c.celsius * 1.8 + 32.0)


@requirement(id="AC-1")
class BoilingPoint:
    subject = Converter
    constraint = lambda c: always(implies(c.celsius == 100.0, c.fahrenheit == 212.0))
```

`REQ-1` is the rule, `AC-1` one test case of it. Such a criterion should follow from the rule, which a solver could check before there is code, and it can be turned into a test directly. Only what cannot be said in values stays prose.

## Tried (2026-12-25; first two rows with the source of `goal/connect` and `goal/behavior.demand`, the other translations only with the latter; pilot 2026-09.1)
| Tried | Result |
|---|---|
| The model above | translates; warnings that `WakesInTime` has no constraint and that the prose of both is not verified |
| `@requirement` without `subject` | error: "has no subject: write subject = Part" |
| `Derivation` from an outcome to a criterion, both `class X(Requirement)` | translates, pilot accepts; but this form has no ID and no constraint |
| The same with `@requirement(id=...)` at one or both ends, with or without the base `Requirement` | error: "is no requirement definition"; `satisfy` refuses it with the same reason |
| The converter above | translates without a warning, pilot accepts |
| A state machine that watches the expected sequence, with a `bool` that the requirement checks (next section) | translates, pilot accepts, but nothing in the model sets the `bool` |
| A function with the sequence that returns `bool`, called in a `constraint` | two errors: "example runs are not supported yet", "unsupported call in a constraint: only implies and always" |
| Pilot, by hand: `verification def` with steps and `return verdict : VerdictKind = PassIf(...)` | accepted |
| Pilot, by hand: `use case def` with `actor` and `objective`, `verification def` with `verify requirement`, `stakeholder` in a requirement | accepted |

## Criteria about a sequence (idea of maldun, 2026-12-25)
"After pressing the button the alarm stops": `always` and `implies` compare values of one moment, not of several steps. The idea: a state machine describes the steps, a function runs through the expected sequence and returns a `bool`, and the requirement checks that.

| Form | Today | Remark |
|---|---|---|
| Function with the sequence | refused (A-66) | This is an example run like `one_use` of the alarm clock, with a result. Reading and replaying runs is G-BEHAVIOR.REPLAY (Agreed, not built) |
| Observer: a part with `finished` and `passed`, and a state machine with the states Passed and Failed; the requirement says `implies(t.finished, t.passed)` | translates | Entering Passed does not set `passed`: `@on_entry` keeps only a name. It needs the effects of G-BEHAVIOR.EFFECT. If the run never finishes, the requirement holds although nothing was shown |

The function form with `assert` instead of the `bool` (decided by maldun, it also shows where the run failed). Sketch, does not translate; `verifies` is a proposal of the agent:
```python
@verifies(RingsWhenDue)
def one_use(use: Usage) -> None:
    use.start(so.seconds(5))
    use.wait(so.seconds(5))
    assert use.state is Usage.Alarm
```
SysML v2 has the same thing: a `verification def` with steps, the requirement it verifies, and a verdict (`PassIf`). So the run belongs next to the requirement and points to it, instead of being called inside the `constraint`:
- A `constraint` holds always; a run shows one course of events. Passed means "it works in this case", not "it always works".
- `@requirement` on a function is taken: there the `return` is a condition that always holds (`ideas/alarm-clock-gaps.md`, gap 14, on the goal branches).

## Gaps
1. **Link or exact condition, not both.** An outcome cannot be linked to a criterion that has an ID and a constraint.
2. **The kind is only a convention.** `OC-` and `AC-` are part of a name; no tool finds an outcome without a criterion.
3. **A subject is mandatory** for `@requirement`, but in an early vision there may be no part yet. An empty `class AlarmClock(Part): ...` gets around it.
4. **How something is checked** (test, demonstration, trial with users) cannot be said.
5. **A criterion about a sequence** cannot be written, see above.

## Recommendation of the agent
- Until then: outcomes and criteria as `@requirement` with the prefixes `OC-` and `AC-`; the criterion names its outcome in the docstring ("Accepts OC-1").
- First extension: `Derivation` and `satisfy` accept `@requirement` classes. Closes gap 1 without a new word.
- Criteria about a sequence: an example run that names the requirement it verifies, written to SysML as `verification def`. Part of G-BEHAVIOR.REPLAY, section "Addition" of its goal. This also closes gap 4 for tests.
- A criterion is a requirement (what must hold); running the test is its verification (how one finds out).

## Open questions
1. Is an outcome a requirement with a mark of its own, or the `objective` of a `use case`?
2. Is an outcome without a criterion reported, and by whom: the translator or the workflow?
3. May an outcome have no subject, or a person as its subject?
4. Is a derivation the right link from an outcome to its criterion, or only from a requirement to a requirement?
5. RESOLVED 2026-12-25 (maldun): an example run keeps its `assert` lines, no `bool`.
6. RESOLVED 2026-12-25 (maldun): it belongs to G-BEHAVIOR.REPLAY.
