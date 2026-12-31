# Roadmap

What SnakeOIL is expected to become, as of 2026-12-31. **Nothing on this page is part of version
0.2.1 unless it says so.** The previews show the intended direction; names and syntax may still
change. There are no dates, only an order. The goal records under `specs/snakeoil/goals/` say in detail
what each step has to achieve.

| Mark | Meaning |
|---|---|
| released | in version 0.2.1 |
| built | code exists on a branch, its verification is not finished |
| planned | requirements and tests are written, the code is not |
| explored | being discussed or tried in a throwaway prototype |
| proposed | an idea with a goal record, not started |

## Overview

| Topic | Step | State |
|---|---|---|
| Behavior | Requirements in plain Python | released |
| | Steps: what an action changes | built |
| | Events, time and choices | proposed |
| | Lists and rules over them | proposed |
| | Example runs as part of the model | proposed |
| | Unchecked code with a stated promise | proposed |
| Connections | Equal and related values, ports handed on | released |
| | Flows, links, the arrow between ports | planned |
| Several files | Two files in one folder | released |
| | Folders as packages, with licence and evidence | explored |
| | Private definitions, imports by promise | proposed |
| Python as a generator | The overlay | explored (a prototype is included) |
| Formal checks | Claims about an algorithm, proved by machine | explored |
| | Contradictions between requirements, properties of state machines | proposed |
| Agents | Programs built from the model alone | proposed |
| Later | From SysML v2 back to `.pyoil`, a library of parts, a graphical editor | proposed |
| | Co-simulation | idea, no goal yet |

## Behavior: what a system does

Today a state machine says *when* a system changes its state, but not what happens to its data. This is
the largest gap, and it is being closed first.

### Steps (built, not released)

A method marked `@effect` says what changes. What it does not mention stays the same.

```python
class Pomodoro(Part):
    current: Task | None = None
    rounds: attribute[int] = 0

    @effect
    def close(self) -> None:
        assert self.current is not None
        self.current.status = Status.CLOSED
        self.current = None
```

The development version translates this into:

```sysml
part def Pomodoro {
    ref part current : Task[0..1];
    attribute rounds : Integer default := 0;
    action close {
        first start;
        then action needs { assert constraint { Pomodoro::current != null } }
        then assign Pomodoro::current.status := Status::CLOSED;
        then assign Pomodoro::current := null;
        then done;
    }
}
```

The `assert` at the start is a precondition. Fixed choices (`Enum`) and calculated values (`@property`)
come with the same step. The first verification found mistakes; they are being corrected before the
release.

### Events and time (proposed)

An excerpt from the sketch of an alarm clock. It does not translate yet.

```python
class Usage(so.StateMachine):
    subject = AlarmClock

    @so.on("start", Idle, CountDown)
    @so.effect
    def start(ac: AlarmClock, time: so.seconds) -> None:
        assert time >= 0
        ac.clock = Status.OPEN
        ac.run_time = time

    @so.after(AlarmClock.run_time, CountDown, Alarm)
    @so.effect
    def sound(ac: AlarmClock) -> None:
        ac.clock = Status.CLOSED
        ac.alarm = Status.OPEN
```

The whole sketch, with its requirements, is
[alarm_clock.pyoil](../specs/snakeoil/goals/G-BEHAVIOR.SELF/alarm_clock.pyoil).

### After that (proposed)

- **Lists**: a list of tasks that grows, and rules over all of its members.
- **Example runs**: "start with 5 seconds, wait, it rings, close" becomes part of the model, and the
  translator says where the example and the model disagree.
- **Unchecked code**: a step may hold any code if it is marked and promises what it changes and what
  holds afterwards. The result lists it as not proven.

Goal: [G-BEHAVIOR](../specs/snakeoil/goals/G-BEHAVIOR/goal.md)

## Connections: flows and links (planned)

Version 0.2.1 can say that two values are equal or related. Next, a model can say that a value is
*passed on*, or that two values are *only linked*:

| In a part class | SysML v2 |
|---|---|
| `torque: Param[Out, float]` | `out attribute torque : Real;` |
| `torque_flow = flow(motor.torque, gearbox.input_torque)` | `flow torque_flow from motor.torque to gearbox.input_torque;` |
| `speed_link = connect(motor.speed, gearbox.input_speed)` | `connection speed_link connect motor.speed to gearbox.input_speed;` |
| `shaft_link = motor.shaft >> gearbox.shaft` | `interface shaft_link connect motor.shaft to gearbox.shaft;` |

You will also be able to define kinds of links and interfaces of your own, with named ends. A flow
against the stated directions will be an error; the reference tool accepts it without a word.

Goal: [G-CONNECT](../specs/snakeoil/goals/G-CONNECT/goal.md)

## Several files: packages and reuse

- **Folders as packages** (explored): as in Python, with `from parts.piston import Piston` and an
  optional front page. A package can describe itself: name, version, licence, where its code lies and
  where the evidence for its requirements is. A package under a licence that you do not accept is
  refused.
- **Private definitions** (proposed): other models cannot name them, but every check still sees them.
- **Imports by promise** (proposed): a model relies on what another module promises, and you see
  whether that promise was checked or only stated.
- **A library of parts** (later): find a part by what it does and how mature it is, and import it.

Goal: [G-IMPORT](../specs/snakeoil/goals/G-IMPORT/goal.md)

## Python as a generator: the overlay (explored)

The translator never runs a model. That keeps it safe and predictable, but it also rules out loops, data
files and other ways to generate parts. The overlay closes this gap: it runs such a model once, in a
box without network, and writes a plain `.pyoil` file that people can read and the translator accepts.

A prototype is included, for Linux only: `examples/overlay_sensors/` builds a part and a requirement for
each sensor in a JSON file. How to run it is described in [Writing requirements](requirements.md).

Goal: [G-OVERLAY](../specs/snakeoil/goals/G-OVERLAY/goal.md)

## Formal checks: evidence before code

"Build integrity in" is a pillar of Lean Development. The checks are therefore planned in two stages:

1. **With the translation:** checks that are cheap. They need only the model, give the same answer every time
   without an AI model, and finish within a time limit. If the time is not enough, the answer is "undecided",
   which must never look like "passed".
2. **With specific tools:** everything that needs an AI model, a prover or other tools, such as finding out which
   requirements are missing, proving theorems, or generating verified code. The language only provides the forms
   that a user needs for this.

| Check | Stage | Today |
|---|---|---|
| Form of the model, such as exactly one initial state | 1 | in the translator |
| Contradictions between requirements | 1 | in a skill outside this repository |
| Rules of a state machine, for every order of events | 1 | in a skill outside this repository |
| Proofs of theorems | 2 | experiments |

The plan is to check more of the content:

- **Requirements** (proposed): two requirements that contradict each other are both named.
- **State machines** (proposed): each rule is proved, or you get an example of how it is broken.
- **Algorithms** (explored): a method states what it guarantees, and a proof checked by a machine
  shows it.

An excerpt from a sketch of the last one, the square root by Newton's method. It does not translate
yet.

```python
class NewtonRoot(so.VerifiedSystem):
    """Square root of `a` by Newton's method."""

    a: so.Input[float]
    first_guess: so.Input[float]

    def next_guess(self, x: float) -> float:
        return (x + self.a / x) / 2

    @so.theorem
    def converges(self) -> bool:
        for n, x in enumerate(self.guesses()):
            assert (x * x - self.a) * 4**n <= self.first_guess * self.first_guess - self.a
        return True
```

In an experiment, claims like this one were proved with Lean, for exact numbers; rounding is a
separate question. The full sketch is in
[newton_method.pyoil](../specs/snakeoil/prototype/newton/newton_method.pyoil). A claim without a valid
proof must never look proved.

A theorem is part of the language because it specifies *what* to prove. Newton's method is a basic example of
this. Which guarantees a project needs, and how they are checked in stage 2, is left to skills outside the
language. More complex examples ship side by side with what they need for their check: Newton's method, and
maybe later a small simulation.

Goal: [G-CHECK](../specs/snakeoil/goals/G-CHECK/goal.md)

## Agents: does it work? (proposed)

The purpose of the language is that an agent can build the right program from a model. These
experiments are to show whether it can:

| Experiment | Question |
|---|---|
| [Two builds](../specs/snakeoil/goals/G-BEHAVIOR.RUNS/goal.md) | Do two agents that know nothing of each other build the same app from one model? |
| [Model or prompt](../specs/snakeoil/goals/G-BEHAVIOR.SELF/goal.md) | Do weak models come closer to what was meant with a SnakeOIL model than with an ordinary prompt? The judging is blind. |
| [The Snake game](../specs/snakeoil/goals/G-SNAKE/goal.md) | Can an agent build the game from its model without further questions? |
| [Tetris, built twice](../specs/snakeoil/goals/G-CONCEPT.PROOF/goal.md) | Does SnakeOIL save development time, counting the time to write the model? |

A first skill that teaches an agent to read `.pyoil` files is in
[skills/read-pyoil](../skills/read-pyoil/SKILL.md). More basic skills, based on open models and open
tools, may follow as a proof of concept. They will be examples; SnakeOIL prescribes no workflow.

## Later

- **SnakeOIL in SnakeOIL** ([G-CONCEPT](../specs/snakeoil/goals/G-CONCEPT/goal.md)): the
  specification of the translator is written in the language itself.
- **The way back**: SysML v2 text is translated into `.pyoil`.
- **A graphical editor**: models are sketched as a picture. The Emacs mode under development already
  draws parts and connects their ports by mouse.
- **Co-simulation** (an idea, no goal yet): a co-simulation is a system, so a model can describe it: simulators
  are parts, their inputs and outputs are directed attributes, and the exchange of values is a flow. An SSP file
  could be generated from such a model and run in an existing tool. This needs the flows of
  [G-CONNECT](../specs/snakeoil/goals/G-CONNECT/goal.md) first. What a co-simulation must *guarantee* (step size, order of
  the exchange, error) depends on the user: it can be stated as a requirement like any other, and how it is
  checked belongs to skills outside this repository, not to the language. What exists elsewhere is in
  [Related work](related-work.md#co-simulation).
- **An installable release**: today the translator runs from the source folder.

## Known limits of version 0.2.1

Known mistakes are listed in [known issues](../specs/snakeoil/known-issues.md), what is new in each
version in the [changelog](../CHANGELOG.md).
