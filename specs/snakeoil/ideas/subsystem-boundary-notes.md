# Notes: closed subsystems (ports at the boundary of a part)

Status: both gaps were taken into G-CONNECT.VALUE by maldun (2026-12-25, questions 8 and 9 of `goals/G-CONNECT/goal.md`); no requirement yet. The text below is from before that decision.

## What maldun wants
A part is a closed subsystem: others see only its own ports, and what arrives there goes to parts inside. Found in `concept/development_workflow.pyoil` of the repository SnakeOILSalesmanSkill, where `VerificationSkill` takes in a specification (`reader`) and gives back a verdict (`feedback`).

**The block must be reusable (maldun, 2026-12-25):** `VerificationSkill` stays a class of its own at the top level and is not nested in the architecture that uses it, so that other architectures can use the same block. Today's design does not allow this together with connections (gap 2).

Two forms are missing for it. The spellings below are proposals of the agent.

## Gap 1: hand an own port on to a part inside
```python
class VerificationSkill(Part):
    reader: Conjugate[SnakeOILPort]
    feedback: Verdict

    class AnalyseWorkflow(Part):
        pipeline: Conjugate[SnakeOILPort]

    class QASkill(Part):
        feedback: Verdict

    bind(reader, AnalyseWorkflow.pipeline)
    bind(feedback, QASkill.feedback)
```
SysML v2 meant by it:
```
bind reader = AnalyseWorkflow.pipeline;
bind feedback = QASkill.feedback;
```
Both ends have the same direction (in to in, out to out), so it is no `connect` between two partners.

## Gap 2: connect a part that is defined elsewhere
```python
class SkillArchitecture(Part):
    verifier: VerificationSkill

    class ExploreSkill(Part):
        out_code: SnakeOILPort

    check = connect(ExploreSkill.out_code, verifier.reader)
```
SysML v2 meant by it: `part verifier : VerificationSkill;` and `interface check connect ExploreSkill.out_code to verifier.reader;`. The subsystem can then stand on its own and be used more than once.

## Tried (2026-12-25, source of `goal/connect`, `b45229d`; pilot 2026-09.1)
| Tried | Result |
|---|---|
| `connect(pipeline, AnalyseWorkflow.pipeline)`, own port by its name | "an end of connect must be Part.port" |
| `connect(VerificationSkill.pipeline, ...)` inside `VerificationSkill` | "is no port of a nested part" |
| `connect(Ex.out, verifier.reader)` with `verifier: Ver` | "'verifier.reader' is no port of a nested part" |
| `class Verifier(Ver)` nested in a part | "nested class 'Verifier' must derive from Part only" |
| The subsystem as a class nested in the architecture, `connect` to its own port | translates, pilot accepts |
| Pilot, `bind` of an own port to a port inside, in and out | accepted |
| Pilot, `interface connect` of an own port to a port inside | accepted too |
| Pilot, `part verifier : Ver;` connected at its ports | accepted |
| Whole model with `verifier: VerificationSkill`, without the connections to it | translates, pilot accepts |
| The same SysML with both `bind` and both `interface ... verifier.reader` / `verifier.feedback` added by hand | pilot accepts and draws it |

The check is in `interface_end`, `src/snakeoil/reader/structure.py`.

## Spelling of gap 2
The model of maldun now says `connect(ExploreSkill.out_code, VerificationSkill.reader)`, with the class and without a member. If the block is used twice, the class does not say which one is meant; the member (`verifier.reader`) does. Proposal of the agent: the member. For the class, the error message should name the member form.

## Until then
- Reusable: declare `verifier: VerificationSkill`, leave out the connections to it and the handover inside, and add them to the SysML by hand.
- Not wanted by maldun, because the block cannot be reused: nest the subsystem in the part that uses it. The connections from outside then translate, the handover inside does not.

## Relation to G-CONNECT
- `bind(a, b)` is decided there for attributes. Its scope table says that ports keep the form they have, so gap 1 needs a change of scope or a goal of its own.
- Gap 2 is its open question 1 (`motor.speed` or `Motor.speed`), here for ports.

## Open questions (from the agent, not decided)
1. Do both gaps go into G-CONNECT, or into a goal of their own? **Decided:** into G-CONNECT.VALUE.
2. Is a `bind` between ports of different direction or type an error? The pilot does not check this reliably (G-CONNECT, question 3). **Decided for the type:** an error. An error for the direction too is drafted in OC-4 of G-CONNECT.VALUE.
3. Is an own port that is handed on to nothing inside reported, for example as a warning?
