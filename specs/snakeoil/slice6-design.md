# Slice 6 design sheet: Snake, states, transitions, guards (G-MVP.SNAKE, OC-1 and OC-2)

Status: draft for the review of maldun, 2026-11-28. Not a requirement document: after approval the forms become requirements (N-1, N-2.1, N-3.1, N-5), scenarios and tests, as in slices 4 and 5 (`slice4-design.md`, `slice5-design.md`).

## What exists already
- System requirements REQ-SYN-006, REQ-BEH-001..006, REQ-REF-006 (Approved, Frozen: G-MVP). They fix: `class X(StateMachine)` is `state def X`, nested `State` classes are states, the initial state is the target of `entry; then <state>;`, `@on_entry` and `@on_exit` give entry and exit actions (name only, Python body as comment), `@transition` gives a transition, trigger and guard become one condition joined with `and`, every guard variable is declared in the state definition.
- Round 01 sketch (`prototype/rounds/01/snake_sketch.pyoil`) and its SysML target (`snake_expected.sysml`, accepted by the pilot, PRT-05, output form only). Round 03 findings: guard variables must be declared in the state def; `start` clashes with an inherited name (reserved-name check).
- Slices 1 to 5 supply parts, attributes, ports, requirements with constraints, and the constraint-expression subset (OQ-9).

## Pilot spike (2026-11-28, becomes a prototype test)
Round 01 invented Boolean attributes for guards (`keySpace`, `wallHit`), but a guard such as `g.key_in == 'space'` has no single Boolean behind it. A cleaner form is accepted by the pilot (release 2026-09.1):

```sysml
state def GameFlow {
    ref game : SnakeGame;                 // the subject of the state machine
    entry; then idle;
    state idle;
    state running { entry action resetScore; exit action saveHighscore; }
    state over;
    transition begin first idle if game.keyIn == "space" then running;
    transition crash first running if game.wallHit or game.selfHit then over;
}
```
Guards read the real, typed features of the subject, so no variables are invented. A state definition **nested in the part** (`exhibit state ...` and bare feature names) is rejected. This changes the wording of REQ-BEH-006 (see decision 1).

## The forms (proposal)

```python
from snakeoil import StateMachine, State, transition, on_entry, on_exit

class GameFlow(StateMachine):          # state def GameFlow
    subject = SnakeGame                # ref game : SnakeGame;  (name from the first parameter of the guards, point 2)

    class Idle(State):                 # state idle;
        initial = True                 # entry; then idle;

    class Running(State):
        @on_entry
        def reset_score(g): ...        # entry action resetScore;  (body goes into a comment)
        @on_exit
        def save_highscore(g): ...     # exit action saveHighscore;

    class Over(State): ...

    @transition(Idle, Running, trigger=lambda g: g.key_in == "space")
    def begin(g): return True          # transition begin first idle if game.keyIn == "space" then running;
```
The guard goes through the same expression subset as requirement constraints (no locals, no calls except `implies`, `always` not allowed).

## Decisions of maldun, 2026-11-28 (points 1 to 3 as proposed; 4 to 6 still to confirm)
Points 1 (ref to the subject, REQ-BEH-006 reworded by an amendment), 2 (camel-cased class name) and 3 (transition form) are decided as proposed.

1. **Guard variables (REQ-BEH-006).** Proposal: the state definition declares `ref <subject> : <Part>` and guards read features of it (`game.keyIn`); REQ-BEH-006 is reworded by an amendment ("declare the subject of the state machine; every guard feature path starts there"). Alternative: keep invented Boolean attributes (round 01), which cannot express `key_in == 'space'`.
2. **Subject name.** The SysML reference is named from the parameter of the guard functions (`g` becomes `game`?) or from the class of the subject in camel case (`snakeGame`). Proposal: the camel-cased class name of the subject, and the parameter name is free.
3. **Transition form.** `@transition(Source, Target, trigger=...)` on a function that is the guard (the sketch), the function body `return <expr>` or a lambda. Proposal: the function is the guard, `trigger` is an optional lambda, both joined by `and` (REQ-BEH-005). A function with a body other than one `return` is an error.
4. **Transition name.** Taken from the function name (`begin`; `start` is a reserved-name warning and `begin` was used in round 01).
5. **Scope left out:** actions with bodies, `do`, accept triggers and effects, parallel and composite states, loops (FR-5 repetition), the check of state properties (FR-7). The Snake model uses none.
6. **`satisfy`.** `@satisfy(WallCollisionEndsGame)` on the machine as in the sketch: out of scope here unless the writer for requirements already supports it (to check in the plan).

**Points 4 to 6 confirmed by maldun, 2026-11-28, as proposed:** transition name from the function name; scope left out as listed; `@satisfy` on the machine stays out of slice 6 (unless the requirements writer already supports it, to be checked in the plan). Amendment A-16 (REQ-BEH-006) is drafted in `implementation-log.md`, waiting for maldun.

**Finding while staging the tests (2026-11-28):** a guard `g.key_in == "space"` on a *port* member fails strict mypy (`comparison-overlap`, spike in the scratchpad). The Snake model therefore declares `key_in: attribute[str]` on `SnakeGame` (SysML `attribute keyIn : String;`); the guard text and all approved requirements stay the same. The golden package name is `Snake` (from the file name `snake.pyoil`).

## Plan sketch (to be written after the decisions)
- T-29 vocabulary: `StateMachine`, `State`, `transition`, `on_entry`, `on_exit` (N-1, REQ-LIB-022..).
- T-30 model types IF-002 v4 and reader of machines (N-2.1, REQ-SRD-047..).
- T-31 reader of transitions and guards, problems (N-2.1).
- T-32 writer of state definitions (N-3.1).
- T-33 translate and the Snake model `examples/snake.pyoil`, pilot check (REQ-REF-006, OC-1, OC-2).
Estimated five tasks, one slice (about the size of slice 5), so no split is proposed.
