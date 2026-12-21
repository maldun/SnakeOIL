"""Stand-in of IF-007: the state machines of examples/snake.pyoil (lines counted by hand).

Does: gives the writer checks the Snake machine and the structure it belongs to.
Does not: parse state machine classes, report problems, know any other model.
"""

from snakeoil.model import (
    AttributeDef,
    BoolOp,
    Compare,
    Const,
    PartDef,
    Path,
    StateAction,
    StateDef,
    StateMachineDef,
    StructureModel,
    TransitionDef,
)

MODULE_DOC = [
    "The Snake game, structure and states: an original example model of SnakeOIL.",
    "",
    "It uses every state machine construct of the language: a machine with a subject, an",
    "initial state, entry and exit actions, and transitions with a guard on the subject.",
]


def example_machines() -> list[StateMachineDef]:
    """The one machine of the example, GameFlow at line 27."""
    running = StateDef(
        "Running",
        False,
        [
            StateAction("reset_score", "entry", "...", 38),
            StateAction("save_highscore", "exit", "...", 42),
        ],
        35,
    )
    return [
        StateMachineDef(
            "GameFlow",
            "SnakeGame",
            [StateDef("Idle", True, [], 32), running, StateDef("Over", False, [], 44)],
            [
                TransitionDef(
                    "begin",
                    "Idle",
                    "Running",
                    Compare("==", Path(["key_in"]), Const("space")),
                    None,
                    48,
                ),
                TransitionDef(
                    "crash",
                    "Running",
                    "Over",
                    BoolOp("or", [Path(["wall_hit"]), Path(["self_hit"])]),
                    None,
                    53,
                ),
            ],
            27,
            doc=[
                "Idle until space is pressed, running until the snake hits a wall or itself."
            ],
        )
    ]


def snake_model() -> StructureModel:
    """The structure model of the example with the machine in it."""
    return StructureModel(
        module="snake",
        parts=[
            PartDef(
                "SnakeGame",
                19,
                [
                    AttributeDef("key_in", "str", None, 22),
                    AttributeDef("wall_hit", "bool", None, 23),
                    AttributeDef("self_hit", "bool", None, 24),
                ],
                doc=[
                    "The game: knows the last key pressed and whether the snake has hit something."
                ],
            )
        ],
        state_machines=example_machines(),
        doc=list(MODULE_DOC),
    )
