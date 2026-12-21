"""Stand-in of IF-008: collects blocks of SysML lines in the order they arrive.

Does: keeps the blocks and gives them back.
Does not: assemble a package, add lines or indentation.
"""


class FragmentSink:
    """Blocks of lines, in arrival order."""

    def __init__(self) -> None:
        self._blocks: list[list[str]] = []

    def add(self, block: list[str]) -> None:
        self._blocks.append(list(block))

    @property
    def blocks(self) -> list[list[str]]:
        return [list(b) for b in self._blocks]


def structure_block() -> list[str]:
    """The part definition of the Snake example, written by hand."""
    return [
        "    part def SnakeGame {",
        "        doc /* The game: knows the last key pressed and whether the snake has hit something. */",
        "        attribute keyIn : String;",
        "        attribute wallHit : Boolean;",
        "        attribute selfHit : Boolean;",
        "    }",
    ]


def behavior_block() -> list[str]:
    """The state definition of the Snake example, written by hand."""
    return [
        "    state def GameFlow {",
        "        doc /* Idle until space is pressed, running until the snake hits a wall or itself. */",
        "        ref snakeGame : SnakeGame;",
        "        entry; then idle;",
        "        state idle;",
        "        state running {",
        "            entry action resetScore; // ...",
        "            exit action saveHighscore; // ...",
        "        }",
        "        state over;",
        '        transition begin first idle if snakeGame.keyIn == "space" then running;',
        "        transition crash first running if snakeGame.wallHit or snakeGame.selfHit then over;",
        "    }",
    ]


def requirement_block() -> list[str]:
    """The second requirement definition of the thermostat example, written by hand."""
    return [
        "    requirement def <'REQ-T-002'> HysteresisPositive {",
        "        doc /* Prose hint, not verified: the hysteresis is always greater than zero. */",
        "        subject t : Thermostat;",
        "        // always",
        "        require constraint {",
        "            t.hysteresis > 0.0",
        "        }",
        "    }",
    ]
