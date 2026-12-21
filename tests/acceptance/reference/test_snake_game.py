"""The Snake game example holds what a builder needs to know of (TC-REF-015, amendment A-33)."""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "snake_game.pyoil"

# what AC-1 of the top-level specification and the rules of the game ask for
DECLARED = [
    "part def Board",
    "part def Snake",
    "part def Food",
    "part board : Board;",
    "part snake : Snake;",
    "part food : Food;",
    "attribute key_in : String;",
    "part body : Segment[*];",
    "action def Tick",
    "state Idle",
    "state Running",
    "state Over",
    "then Running;",
    "transition grow first Running if _SnakeGame.ate then Running;",
    "requirement def <'REQ-SNAKE-001'> WallEndsTheGame",
    "implies g.wall_hit",
    "g.snake.length == 3 + g.score",
    "requirement def <'REQ-SNAKE-003'> NewRound",
    "requirement def <'REQ-SNAKE-004'> Steering",
    "requirement def <'REQ-SNAKE-005'> Highscore",
    "requirement def <'REQ-SNAKE-006'> FullBoard",
]


def translated(tmp_path: Path) -> tuple[Path, str]:
    target = tmp_path / "snake_game.sysml"
    errors = io.StringIO()
    status = translate(
        [str(EXAMPLE), "-o", str(target)], stdout=io.StringIO(), stderr=errors
    )
    assert status == 0, errors.getvalue()
    return target, errors.getvalue()


@pytest.mark.req("REQ-REF-014")
def test_tc_ref_015_the_snake_game_declares_the_game(tmp_path: Path) -> None:
    """TC-REF-015: board, snake, food, key input, rules and states are in the output.

    Example: the requirement that the game ends on hitting a wall.
    """
    # Given the example
    # When it is translated
    target, messages = translated(tmp_path)

    # Then every declaration is there and the prose is flagged as not verified
    text = target.read_text("utf-8")
    assert [d for d in DECLARED if d not in text] == []
    assert "the prose of requirement 'REQ-SNAKE-001' is not verified" in messages


@pytest.mark.large
@pytest.mark.skipif(
    shutil.which("podman") is None and shutil.which("docker") is None,
    reason="no container engine",
)
@pytest.mark.req("REQ-REF-014")
def test_tc_ref_016_the_pilot_accepts_the_snake_game(tmp_path: Path) -> None:
    """TC-REF-016: the reference tooling accepts the output.

    Example: `snake_game.sysml`.
    """
    target, _ = translated(tmp_path)

    out = io.StringIO()

    assert refcheck(["check", str(target)], root=ROOT, stdout=out) == 0, out.getvalue()
