"""Checks of the translate command on the Snake model (slice 6) (system level, stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "snake.pyoil"
GOLDEN = ROOT / "tests" / "helpers" / "golden" / "snake.sysml"


@pytest.mark.req("REQ-BEH-001")
@pytest.mark.req("REQ-BEH-002")
@pytest.mark.req("REQ-BEH-003")
@pytest.mark.req("REQ-BEH-004")
@pytest.mark.req("REQ-BEH-005")
@pytest.mark.req("REQ-BEH-006")
def test_tc_trn_006_the_snake_example_is_translated_to_the_golden_text() -> None:
    """TC-TRN-006: `translate` on the Snake model gives exit 0 and the golden text.

    Example: a state definition with a ref, states, actions and two transitions.
    """
    # Given the Snake model
    out, err = io.StringIO(), io.StringIO()

    # When translate is run on it
    code = main([str(EXAMPLE)], stdout=out, stderr=err)

    # Then the exit code is 0, nothing is reported and the text equals the golden file
    assert code == 0
    assert err.getvalue() == ""
    assert out.getvalue() == GOLDEN.read_text()


@pytest.mark.req("REQ-BEH-006")
def test_tc_beh_006_the_subject_is_declared_and_guards_read_from_it(
    tmp_path: Path,
) -> None:
    """TC-BEH-006: the state definition declares the subject; a trigger reads its features.

    Example: `ref snakeGame : SnakeGame;` and `snakeGame.keyIn == "space"`.
    """
    # Given a model with a part and a machine whose transition has a trigger lambda
    model = tmp_path / "game.pyoil"
    model.write_text(
        "from snakeoil import Part, State, StateMachine, attribute, transition\n\n\n"
        "class SnakeGame(Part):\n    key_in: attribute[str]\n    over: attribute[bool]\n\n\n"
        "class GameFlow(StateMachine):\n"
        "    subject = SnakeGame\n\n"
        "    class Idle(State):\n        initial = True\n\n"
        "    class Running(State): ...\n\n"
        '    @transition(Idle, Running, trigger=lambda g: g.key_in == "space")\n'
        "    @staticmethod\n"
        "    def begin(g: SnakeGame) -> bool:\n        return not g.over\n"
    )
    out, err = io.StringIO(), io.StringIO()

    # When translate is run on it
    code = main([str(model)], stdout=out, stderr=err)

    # Then the exit code is 0, the subject is the first line of the state definition,
    # the transition reads from it, and no feature is declared for the guard
    text = out.getvalue()
    assert code == 0
    assert "    state def GameFlow {\n        ref _SnakeGame : SnakeGame;\n" in text
    assert (
        'transition begin first Idle if _SnakeGame.key_in == "space" '
        "and not _SnakeGame.over then Running;"
    ) in text
    body = text[text.index("state def GameFlow") :]
    assert "attribute" not in body
