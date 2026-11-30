"""Checks of the structure writer for slice 6 (N-3, N-3.1, stage 1): state machines.

The writer is built against hand-made structure models (IF-002 v4), not against the reader.
Expected SysML lines are asserted as exact strings (TR-SL6-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    BoolOp,
    Compare,
    Const,
    PartDef,
    PortDecl,
    PortDefinition,
    StateAction,
    StateDef,
    StateMachineDef,
    StructureModel,
    TransitionDef,
)
from snakeoil.model import (
    Path as ExprPath,
)
from snakeoil.writer import write_structure

GOLDEN = Path(__file__).resolve().parents[2] / "helpers" / "golden" / "snake.sysml"

SPACE = Compare("==", ExprPath(["key_in"]), Const("space"))
HIT = BoolOp("or", [ExprPath(["wall_hit"]), ExprPath(["self_hit"])])


def snake_game(line: int = 1) -> PartDef:
    return PartDef(
        "SnakeGame",
        line,
        [
            AttributeDef("key_in", "str", None, line + 1),
            AttributeDef("wall_hit", "bool", None, line + 2),
            AttributeDef("self_hit", "bool", None, line + 3),
        ],
    )


def write(model: StructureModel) -> str:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text


def with_machine(machine: StateMachineDef, module: str = "m") -> StructureModel:
    return StructureModel(module, parts=[snake_game()], state_machines=[machine])


def three_states() -> list[StateDef]:
    return [
        StateDef("Idle", True, [], 12),
        StateDef("Running", False, [], 14),
        StateDef("Over", False, [], 16),
    ]


def snake_model() -> StructureModel:
    """The structure model of examples/snake.pyio, written by hand."""
    running = StateDef(
        "Running",
        False,
        [
            StateAction("reset_score", "entry", "...", 28),
            StateAction("save_highscore", "exit", "...", 31),
        ],
        27,
    )
    machine = StateMachineDef(
        "GameFlow",
        "SnakeGame",
        [StateDef("Idle", True, [], 24), running, StateDef("Over", False, [], 33)],
        [
            TransitionDef("begin", "Idle", "Running", SPACE, None, 36),
            TransitionDef("crash", "Running", "Over", HIT, None, 40),
        ],
        20,
        doc=[
            "Idle until space is pressed, running until the snake hits a wall or itself."
        ],
    )
    model = with_machine(machine, "snake")
    model.doc = [
        "The Snake game, structure and states: an original example model of SnakeOIL.",
        "",
        "It uses every state machine construct of the language: a machine with a subject, an",
        "initial state, entry and exit actions, and transitions with a guard on the subject.",
    ]
    model.parts[0].doc = [
        "The game: knows the last key pressed and whether the snake has hit something."
    ]
    return model


@pytest.mark.req("REQ-SWR-030")
def test_tc_swr_034_a_state_definition_declares_the_subject() -> None:
    """TC-SWR-034: a machine gives a state definition with a ref to its subject.

    Example: `state def GameFlow {` with `ref snakeGame : SnakeGame;`.
    """
    # Given a machine with a subject and no states
    model = with_machine(StateMachineDef("GameFlow", "SnakeGame", [], [], 10))

    # When it is written
    text = write(model)

    # Then the state definition has the reference one step deeper
    assert (
        "    state def GameFlow {\n        ref snakeGame : SnakeGame;\n    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-031")
def test_tc_swr_035_states_follow_the_entry_transition() -> None:
    """TC-SWR-035: the initial state is the target of `entry; then ...;`, then the states.

    Example: `entry; then idle;` before `state idle;`, `state running;`, `state over;`.
    """
    # Given a machine with three states, Idle initial
    model = with_machine(
        StateMachineDef("GameFlow", "SnakeGame", three_states(), [], 10)
    )

    # When it is written
    text = write(model)

    # Then the lines are in this order, one step deeper than the state definition
    assert (
        "    state def GameFlow {\n"
        "        ref snakeGame : SnakeGame;\n"
        "        entry; then idle;\n"
        "        state idle;\n"
        "        state running;\n"
        "        state over;\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-032")
def test_tc_swr_036_entry_and_exit_actions_carry_the_body_as_a_comment() -> None:
    """TC-SWR-036: entry and exit actions are written with the body text as a comment.

    Example: `entry action resetScore; // g.score = 0` and `exit action saveHighscore; // ...`.
    """
    # Given a state with an entry action (body `g.score = 0`) and an exit action (body `...`)
    states = [
        StateDef("Idle", True, [], 12),
        StateDef(
            "Running",
            False,
            [
                StateAction("reset_score", "entry", "g.score = 0", 14),
                StateAction("save_highscore", "exit", "...", 17),
            ],
            13,
        ),
    ]
    model = with_machine(StateMachineDef("GameFlow", "SnakeGame", states, [], 10))

    # When it is written
    text = write(model)

    # Then the state has a block with the two actions one step deeper
    assert (
        "        state running {\n"
        "            entry action resetScore; // g.score = 0\n"
        "            exit action saveHighscore; // ...\n"
        "        }\n"
    ) in text


@pytest.mark.req("REQ-SWR-033")
def test_tc_swr_037_transitions_have_one_condition() -> None:
    """TC-SWR-037: trigger and guard are joined with `and`; one alone stands as it is.

    Example: `if snakeGame.keyIn == "space" and snakeGame.wallHit`.
    """
    # Given a transition with a trigger only, one with a guard only and one with both
    transitions = [
        TransitionDef("begin", "Idle", "Running", None, SPACE, 20),
        TransitionDef("crash", "Running", "Over", HIT, None, 22),
        TransitionDef(
            "both",
            "Idle",
            "Over",
            ExprPath(["wall_hit"]),
            Compare("==", ExprPath(["key_in"]), Const("q")),
            24,
        ),
    ]
    model = with_machine(
        StateMachineDef("GameFlow", "SnakeGame", three_states(), transitions, 10)
    )

    # When it is written
    text = write(model)

    # Then each transition is one line with its condition
    assert (
        '        transition begin first idle if snakeGame.keyIn == "space" then running;\n'
        "        transition crash first running if snakeGame.wallHit or snakeGame.selfHit then over;\n"
        '        transition both first idle if snakeGame.keyIn == "q" and snakeGame.wallHit then over;\n'
    ) in text


@pytest.mark.req("REQ-SWR-034")
def test_tc_swr_038_state_definitions_come_after_the_parts() -> None:
    """TC-SWR-038: the order of definitions puts state definitions after the part definitions.

    Example: `port def KeyPort` before `part def SnakeGame` before `state def GameFlow`.
    """
    # Given a model whose source has the machine first, then the part, then the port definition
    model = StructureModel(
        "m",
        parts=[snake_game(10)],
        port_defs=[PortDefinition("KeyPort", [PortDecl("key", "in", "str", 21)], 20)],
        state_machines=[StateMachineDef("GameFlow", "SnakeGame", [], [], 1)],
    )

    # When it is written
    text = write(model)

    # Then the order is fixed
    assert (
        text.index("port def KeyPort")
        < text.index("part def SnakeGame")
        < text.index("state def GameFlow")
    )


@pytest.mark.req("REQ-SWR-035")
def test_tc_swr_039_names_in_state_machines() -> None:
    """TC-SWR-039: colliding names are errors; a reserved transition name is a warning.

    Example: states my_state and myState; a machine named like the part SnakeGame; `start`.
    """
    # Given a machine with colliding states and a transition named start, and a second machine
    # named like the part
    states = [
        StateDef("Idle", True, [], 3),
        StateDef("my_state", False, [], 4),
        StateDef("myState", False, [], 5),
    ]
    first = StateMachineDef(
        "GameFlow",
        "SnakeGame",
        states,
        [TransitionDef("start", "Idle", "Idle", SPACE, None, 9)],
        2,
    )
    same_name = StateMachineDef("SnakeGame", "SnakeGame", [], [], 20)
    model = StructureModel(
        "m", parts=[snake_game(30)], state_machines=[first, same_name]
    )

    # When it is written
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)

    # Then there are two errors naming both and one warning for the reserved name
    errors = [p for p in diagnostics.problems if p.kind == "error"]
    warnings = [p for p in diagnostics.problems if p.kind == "warning"]
    texts = [p.message for p in errors]
    assert len(errors) == 2
    assert any("my_state" in t and "myState" in t for t in texts)
    assert any("SnakeGame" in t for t in texts)
    assert [(w.name, w.line) for w in warnings] == [("start", 9)]


@pytest.mark.req("REQ-WRT-008")
def test_tc_wrt_008_the_snake_model_is_written_as_the_golden_text() -> None:
    """TC-WRT-008: the hand-made model of the Snake example gives the golden text.

    Example: byte for byte the text of TC-TRN-006.
    """
    # Given the hand-made model
    # When it is written
    text = write(snake_model())

    # Then it equals the golden file
    assert text == GOLDEN.read_text()
