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
        "        attribute key_in : String;",
        "        attribute wall_hit : Boolean;",
        "        attribute self_hit : Boolean;",
        "    }",
    ]


def behavior_block() -> list[str]:
    """The state definition of the Snake example, written by hand."""
    return [
        "    state def GameFlow {",
        "        doc /* Idle until space is pressed, running until the snake hits a wall or itself. */",
        "        ref _SnakeGame : SnakeGame;",
        "        entry; then Idle;",
        "        state Idle;",
        "        state Running {",
        "            entry action reset_score; // ...",
        "            exit action save_highscore; // ...",
        "        }",
        "        state Over;",
        '        transition begin first Idle if _SnakeGame.key_in == "space" then Running;',
        "        transition crash first Running if _SnakeGame.wall_hit or _SnakeGame.self_hit then Over;",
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
