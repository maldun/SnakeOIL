"""Checks of the scenarios TC-BEH-001 to TC-BEH-005 on the Snake model and a trigger model (slice 6)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[1].parent
SNAKE = ROOT / "examples" / "snake.pyoil"


def translate(path: Path) -> str:
    out, err = io.StringIO(), io.StringIO()
    assert main([str(path)], stdout=out, stderr=err) == 0, err.getvalue()
    return out.getvalue()


def machine_lines(text: str) -> list[str]:
    start = text.index("    state def GameFlow {")
    return text[start:].split("\n    }\n")[0].split("\n")


@pytest.mark.req("REQ-BEH-001")
def test_tc_beh_001_a_machine_and_its_states_are_a_state_definition() -> None:
    """TC-BEH-001: the machine and its three states are one state definition.

    Example: `state def GameFlow` with `state idle;`, `state running {` and `state over;`.
    """
    # Given the Snake model, when it is translated
    lines = machine_lines(translate(SNAKE))

    # Then the state definition holds exactly the three states
    states = [s.strip() for s in lines if s.strip().startswith("state ")]
    assert states[0] == "state def GameFlow {"
    assert states[1:] == ["state Idle;", "state Running {", "state Over;"]


@pytest.mark.req("REQ-BEH-002")
def test_tc_beh_002_the_initial_state_is_the_target_of_the_entry_transition() -> None:
    """TC-BEH-002: the initial state is the target of the entry transition.

    Example: `entry; then idle;` before `state idle;`.
    """
    # Given the Snake model, when it is translated
    lines = [s.strip() for s in machine_lines(translate(SNAKE))]

    # Then the entry transition comes after the reference and before the states
    start = next(i for i, line in enumerate(lines) if line.startswith("ref "))
    assert lines[start + 1] == "entry; then Idle;"
    assert lines[start + 2].startswith("state Idle")


@pytest.mark.req("REQ-BEH-003")
def test_tc_beh_003_entry_and_exit_actions() -> None:
    """TC-BEH-003: entry and exit actions are written only in the state that has them.

    Example: `entry action resetScore; // ...` in `state running`.
    """
    # Given the Snake model, when it is translated
    text = translate(SNAKE)

    # Then only the state running has the two action lines
    assert (
        "        state Running {\n"
        "            entry action reset_score; // ...\n"
        "            exit action save_highscore; // ...\n"
        "        }\n"
    ) in text
    assert text.count("action ") == 2


@pytest.mark.req("REQ-BEH-004")
def test_tc_beh_004_transitions() -> None:
    """TC-BEH-004: the two transitions follow the states in source order.

    Example: `transition begin first idle if snakeGame.keyIn == "space" then running;`.
    """
    # Given the Snake model, when it is translated
    lines = [s.strip() for s in machine_lines(translate(SNAKE))]

    # Then the two transitions follow the states, in this order
    transitions = [s for s in lines if s.startswith("transition ")]
    assert transitions == [
        'transition begin first Idle if _SnakeGame.key_in == "space" then Running;',
        "transition crash first Running if _SnakeGame.wall_hit or _SnakeGame.self_hit then Over;",
    ]
    assert lines.index(transitions[0]) > lines.index("state Over;")


@pytest.mark.req("REQ-BEH-005")
def test_tc_beh_005_trigger_and_guard_are_one_condition(tmp_path: Path) -> None:
    """TC-BEH-005: trigger and guard are one condition joined with `and`.

    Example: `snakeGame.keyIn == "space" and not snakeGame.over`.
    """
    # Given a machine with a trigger and a guard, and one transition with a guard only
    model = tmp_path / "game.pyoil"
    model.write_text(
        "from snakeoil import Part, State, StateMachine, attribute, transition\n\n\n"
        "class SnakeGame(Part):\n    key_in: attribute[str]\n    over: attribute[bool]\n\n\n"
        "class GameFlow(StateMachine):\n"
        "    subject = SnakeGame\n\n"
        "    class Idle(State):\n        initial = True\n\n"
        "    class Running(State): ...\n\n"
        "    class Over(State): ...\n\n"
        '    @transition(Idle, Running, trigger=lambda g: g.key_in == "space")\n'
        "    @staticmethod\n"
        "    def begin(g: SnakeGame) -> bool:\n        return not g.over\n\n"
        "    @transition(Running, Over)\n"
        "    @staticmethod\n"
        "    def crash(g: SnakeGame) -> bool:\n        return g.over\n"
    )

    # When it is translated
    text = translate(model)

    # Then the first condition joins both with `and`, the second is the guard alone
    assert (
        'transition begin first Idle if _SnakeGame.key_in == "space" '
        "and not _SnakeGame.over then Running;"
    ) in text
    assert "transition crash first Running if _SnakeGame.over then Over;" in text
