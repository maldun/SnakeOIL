"""Checks of the structure reader for slice 6 (N-2, N-2.1, stage 1): state machines.

Sources are small complete files; the expected line numbers are found with `line_of`,
which returns the line of a unique snippet, so the scenarios do not depend on counting
(TR-SL6-002).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    BoolOp,
    Compare,
    Const,
    StateAction,
    StateDef,
    StateMachineDef,
    StructureModel,
)
from snakeoil.model import (
    Path as ExprPath,
)
from snakeoil.reader import read_model, read_source

HEADER = (
    "from snakeoil import (\n"
    "    Part, State, StateMachine, attribute, on_entry, on_exit, transition\n"
    ")\n\n\n"
    "class SnakeGame(Part):\n"
    "    key_in: attribute[str]\n"
    "    ok: attribute[bool]\n"
    "    wall_hit: attribute[bool]\n"
    "    self_hit: attribute[bool]\n\n\n"
)
SNAKE = Path(__file__).resolve().parents[3] / "examples" / "snake.pyoil"
STATES = (
    "    class Idle(State):\n        initial = True\n\n"
    "    class Running(State): ...\n\n"
    "    class Over(State): ...\n\n"
)


def machine(body: str, states: str = STATES) -> str:
    return "class GameFlow(StateMachine):\n    subject = SnakeGame\n\n" + states + body


def read(body: str) -> tuple[StructureModel, Diagnostics, str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


def only(model: StructureModel) -> StateMachineDef:
    assert len(model.state_machines) == 1
    return model.state_machines[0]


@pytest.mark.req("REQ-SRD-047")
def test_tc_srd_047_a_state_machine_class_is_read() -> None:
    """TC-SRD-047: a class with the base StateMachine and a subject gives one machine.

    Example: GameFlow with the subject SnakeGame and its line.
    """
    # Given a machine class with a subject
    # When it is read
    model, diagnostics, source = read(machine(""))

    # Then there is one machine with name, subject and line, and no problem
    assert diagnostics.problems == []
    found = only(model)
    assert (found.name, found.subject) == ("GameFlow", "SnakeGame")
    assert found.line == line_of(source, "class GameFlow")


@pytest.mark.req("REQ-SRD-048")
def test_tc_srd_048_states_and_the_initial_state_are_read() -> None:
    """TC-SRD-048: nested State classes are states in source order; `initial = True` marks one.

    Example: Idle (initial), Running, Over.
    """
    # Given a machine with three states
    # When it is read
    model, diagnostics, source = read(machine(""))

    # Then the states are in source order and only Idle is initial
    assert diagnostics.problems == []
    states = only(model).states
    assert [s.name for s in states] == ["Idle", "Running", "Over"]
    assert [s.initial for s in states] == [True, False, False]
    assert states[0].line == line_of(source, "class Idle")


@pytest.mark.req("REQ-SRD-049")
def test_tc_srd_049_entry_and_exit_actions_are_read() -> None:
    """TC-SRD-049: on_entry and on_exit methods give actions with name, kind, body and line.

    Example: reset_score (entry, body `g.score = 0`) and save_highscore (exit, body `...`).
    """
    # Given a state with an entry and an exit action
    states = (
        "    class Idle(State):\n        initial = True\n\n"
        "    class Running(State):\n"
        "        @on_entry\n"
        "        @staticmethod\n"
        "        def reset_score(g: SnakeGame) -> None:\n"
        "            g.score = 0\n\n"
        "        @on_exit\n"
        "        @staticmethod\n"
        "        def save_highscore(g: SnakeGame) -> None: ...\n\n"
    )

    # When it is read
    model, diagnostics, source = read(machine("", states))

    # Then the actions are in source order with the body text and the line of the def
    assert diagnostics.problems == []
    running = only(model).states[1]
    assert running.actions == [
        StateAction(
            "reset_score", "entry", "g.score = 0", line_of(source, "def reset_score")
        ),
        StateAction(
            "save_highscore", "exit", "...", line_of(source, "def save_highscore")
        ),
    ]


TRANSITIONS = (
    "    @transition(Idle, Running)\n"
    "    @staticmethod\n"
    "    def begin(g: SnakeGame) -> bool:\n"
    "        return g.ok\n\n"
    "    @transition(Running, Over)\n"
    "    @staticmethod\n"
    "    def crash(g: SnakeGame) -> bool:\n"
    "        return g.wall_hit or g.self_hit\n"
)


@pytest.mark.req("REQ-SRD-050")
def test_tc_srd_050_transitions_are_read() -> None:
    """TC-SRD-050: a method under `@transition(Source, Target)` gives a named transition.

    Example: begin from Idle to Running and crash from Running to Over.
    """
    # Given a machine with two transitions
    # When it is read
    model, diagnostics, source = read(machine(TRANSITIONS))

    # Then name, source, target and line of the def are as written
    assert diagnostics.problems == []
    found = [(t.name, t.source, t.target, t.line) for t in only(model).transitions]
    assert found == [
        ("begin", "Idle", "Running", line_of(source, "def begin")),
        ("crash", "Running", "Over", line_of(source, "def crash")),
    ]


@pytest.mark.req("REQ-SRD-051")
def test_tc_srd_051_guards_and_triggers_are_read() -> None:
    """TC-SRD-051: the single return is the guard, the lambda the trigger; paths start at the subject.

    Example: `g.key_in == "space"` is the path key_in compared with "space".
    """
    # Given transitions with a trigger and a guard, and with a guard only
    body = (
        "    @transition(Idle, Running, trigger=lambda g: g.key_in == 'space')\n"
        "    @staticmethod\n"
        "    def begin(g: SnakeGame) -> bool:\n"
        "        return g.ok\n\n"
        "    @transition(Running, Over)\n"
        "    @staticmethod\n"
        "    def crash(g: SnakeGame) -> bool:\n"
        "        return g.wall_hit or g.self_hit\n"
    )

    # When it is read
    model, diagnostics, _ = read(machine(body))

    # Then the guard and the trigger are expressions without the parameter name
    assert diagnostics.problems == []
    begin, crash = only(model).transitions
    assert begin.guard == ExprPath(["ok"])
    assert begin.trigger == Compare("==", ExprPath(["key_in"]), Const("space"))
    assert crash.guard == BoolOp("or", [ExprPath(["wall_hit"]), ExprPath(["self_hit"])])
    assert crash.trigger is None


@pytest.mark.req("REQ-SRD-052")
def test_tc_srd_052_a_missing_or_wrong_subject_is_an_error() -> None:
    """TC-SRD-052: a machine without `subject`, or with a subject that is no part class.

    Example: A without subject, B with `subject = int`.
    """
    # Given the two machines
    body = (
        "class A(StateMachine):\n"
        "    class Idle(State):\n        initial = True\n\n\n"
        "class B(StateMachine):\n"
        "    subject = int\n\n"
        "    class Idle(State):\n        initial = True\n"
    )

    # When it is read
    _, diagnostics, source = read(body)

    # Then there is one error each, naming the machine at its line
    assert {(p.name, p.line) for p in errors(diagnostics)} == {
        ("A", line_of(source, "class A")),
        ("B", line_of(source, "class B")),
    }


@pytest.mark.req("REQ-SRD-053")
def test_tc_srd_053_not_exactly_one_initial_state_is_an_error() -> None:
    """TC-SRD-053: no initial state, or two, is an error naming the machine (and the states).

    Example: A without initial, B with S and T both initial.
    """
    # Given a machine without an initial state and one with two
    body = (
        "class A(StateMachine):\n"
        "    subject = SnakeGame\n\n"
        "    class Idle(State): ...\n\n\n"
        "class B(StateMachine):\n"
        "    subject = SnakeGame\n\n"
        "    class S(State):\n        initial = True\n\n"
        "    class T(State):\n        initial = True\n"
    )

    # When it is read
    _, diagnostics, source = read(body)

    # Then there is one error each; the one for B names both states
    found = {p.name: p for p in errors(diagnostics)}
    assert set(found) == {"A", "B"}
    assert found["A"].line == line_of(source, "class A")
    assert found["B"].line == line_of(source, "class B")
    assert "S" in found["B"].message and "T" in found["B"].message


@pytest.mark.req("REQ-SRD-054")
def test_tc_srd_054_an_unknown_source_or_target_is_an_error() -> None:
    """TC-SRD-054: a transition whose source or target is no state of its machine.

    Example: go to Elsewhere (a state of another machine), back from Nowhere (no class).
    """
    # Given a machine with the two transitions and another machine with the state Elsewhere
    body = (
        "class Other(StateMachine):\n"
        "    subject = SnakeGame\n\n"
        "    class Elsewhere(State):\n        initial = True\n\n\n"
        + machine(
            "    @transition(Idle, Elsewhere)\n"
            "    @staticmethod\n"
            "    def go(g: SnakeGame) -> bool:\n"
            "        return g.ok\n\n"
            "    @transition(Nowhere, Idle)\n"
            "    @staticmethod\n"
            "    def back(g: SnakeGame) -> bool:\n"
            "        return g.ok\n"
        )
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then there is one error each, naming the transition, at its line, with the state
    found = {p.name: p for p in errors(diagnostics)}
    assert set(found) == {"go", "back"}
    assert found["go"].line == line_of(source, "def go")
    assert "Elsewhere" in found["go"].message
    assert found["back"].line == line_of(source, "def back")
    assert "Nowhere" in found["back"].message
    # And no transition is read from them
    flow = next(m for m in model.state_machines if m.name == "GameFlow")
    assert flow.transitions == []


@pytest.mark.req("REQ-SRD-055")
def test_tc_srd_055_a_guard_outside_the_subset_or_off_the_subject_is_an_error() -> None:
    """TC-SRD-055: two statements, a comprehension, a foreign name and an unknown feature.

    Example: `return g.nothing` is no feature of SnakeGame.
    """
    # Given four transitions with bad guards
    body = (
        "    @transition(Idle, Running)\n"
        "    @staticmethod\n"
        "    def a(g: SnakeGame) -> bool:\n"
        "        x = g.ok\n"
        "        return x\n\n"
        "    @transition(Idle, Over)\n"
        "    @staticmethod\n"
        "    def b(g: SnakeGame) -> bool:\n"
        "        return [x for x in g.items]\n\n"
        "    @transition(Running, Over)\n"
        "    @staticmethod\n"
        "    def c(g: SnakeGame) -> bool:\n"
        "        return h.key_in == 'a'\n\n"
        "    @transition(Over, Idle)\n"
        "    @staticmethod\n"
        "    def d(g: SnakeGame) -> bool:\n"
        "        return g.nothing\n"
    )

    # When it is read
    model, diagnostics, source = read(machine(body))

    # Then there is one error each, naming the transition, at its line
    assert {(p.name, p.line) for p in errors(diagnostics)} == {
        ("a", line_of(source, "def a(")),
        ("b", line_of(source, "def b(")),
        ("c", line_of(source, "def c(")),
        ("d", line_of(source, "def d(")),
    }
    # And no guard is read from them
    assert only(model).transitions == []


@pytest.mark.req("REQ-SRD-056")
def test_tc_srd_056_a_malformed_state_machine_class_is_an_error() -> None:
    """TC-SRD-056: extra bases, a nested class that is no State, repeated state names, wrong decorators.

    Example: `A(StateMachine, Part)`, `E(Part)` in a machine, `F(State, Part)`, `Idle` twice.
    """
    # Given the malformed classes
    body = (
        "class A(StateMachine, Part):\n"
        "    subject = SnakeGame\n\n\n"
        "class M(StateMachine):\n"
        "    subject = SnakeGame\n\n"
        "    class E(Part): ...\n\n"
        "    class F(State, Part): ...\n\n"
        "    class Idle(State):\n        initial = True\n\n"
        "    class Idle(State): ...\n\n"
        "    @transition(Idle)\n"
        "    @staticmethod\n"
        "    def bad(g: SnakeGame) -> bool:\n"
        "        return g.ok\n"
    )

    # When it is read
    _, diagnostics, source = read(body)

    # Then there is one error each, with the name and the line
    found = {(p.name, p.line) for p in errors(diagnostics)}
    assert found == {
        ("A", line_of(source, "class A")),
        ("E", line_of(source, "class E")),
        ("F", line_of(source, "class F")),
        ("Idle", line_of(source, "class Idle(State): ...")),
        ("bad", line_of(source, "def bad")),
    }


@pytest.mark.req("REQ-RDR-013")
def test_tc_rdr_013_the_snake_example_is_read_as_a_whole() -> None:
    """TC-RDR-013: examples/snake.pyoil gives the machine, states, actions and transitions.

    Example: GameFlow of SnakeGame, begin and crash with guards, no problem.
    """
    # Given the Snake model
    diagnostics = Diagnostics()

    # When it is read
    model = read_model(SNAKE, diagnostics)

    # Then it holds the part, the machine with its content, and no problem
    assert diagnostics.problems == []
    assert [p.name for p in model.parts] == ["SnakeGame"]
    found = only(model)
    assert (found.name, found.subject) == ("GameFlow", "SnakeGame")
    assert [(s.name, s.initial) for s in found.states] == [
        ("Idle", True),
        ("Running", False),
        ("Over", False),
    ]
    running: StateDef = found.states[1]
    assert [(a.name, a.kind) for a in running.actions] == [
        ("reset_score", "entry"),
        ("save_highscore", "exit"),
    ]
    assert [(t.name, t.source, t.target) for t in found.transitions] == [
        ("begin", "Idle", "Running"),
        ("crash", "Running", "Over"),
    ]
    assert found.transitions[0].guard == Compare(
        "==", ExprPath(["key_in"]), Const("space")
    )
    assert found.transitions[1].guard == BoolOp(
        "or", [ExprPath(["wall_hit"]), ExprPath(["self_hit"])]
    )
    assert all(t.trigger is None for t in found.transitions)
