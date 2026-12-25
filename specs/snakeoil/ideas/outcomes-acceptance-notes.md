# Notes: outcomes and acceptance criteria in a model

Status: question of maldun (2026-12-25), answered by trying it out. **Not planned yet**: no goal, no requirement, no amendment. The recommendations are the agent's, nothing is decided.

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

## Tried (2026-12-25; first two rows with the source of `goal/connect` and `goal/behavior.demand`, the other translations only with the latter; pilot 2026-09.1)
| Tried | Result |
|---|---|
| The model above | translates; warnings that `WakesInTime` has no constraint and that the prose of both is not verified |
| `@requirement` without `subject` | error: "has no subject: write subject = Part" |
| `Derivation` from an outcome to a criterion, both `class X(Requirement)` | translates, pilot accepts; but this form has no ID and no constraint |
| The same with `@requirement(id=...)` at one or both ends, with or without the base `Requirement` | error: "is no requirement definition"; `satisfy` refuses it with the same reason |
| Pilot, by hand: `use case def` with `actor` and `objective`, `verification def` with `verify requirement`, `stakeholder` in a requirement | accepted |

## Gaps
1. **Link or exact condition, not both.** An outcome cannot be linked to a criterion that has an ID and a constraint.
2. **The kind is only a convention.** `OC-` and `AC-` are part of a name; no tool finds an outcome without a criterion.
3. **A subject is mandatory** for `@requirement`, but in an early vision there may be no part yet. An empty `class AlarmClock(Part): ...` gets around it.
4. **How something is checked** (test, demonstration, trial with users) cannot be said.

## Recommendation of the agent
- Until then: outcomes and criteria as `@requirement` with the prefixes `OC-` and `AC-`; the criterion names its outcome in the docstring ("Accepts OC-1").
- First extension: `Derivation` and `satisfy` accept `@requirement` classes. Closes gap 1 without a new word.
- Later: a form for `verification def`. An acceptance check is not just another requirement: the requirement says what must hold, the check says how one finds out.

## Open questions
1. Is an outcome a requirement with a mark of its own, or the `objective` of a `use case`?
2. Is an outcome without a criterion reported, and by whom: the translator or the workflow?
3. May an outcome have no subject, or a person as its subject?
4. Is a derivation the right link from an outcome to its criterion, or only from a requirement to a requirement?
