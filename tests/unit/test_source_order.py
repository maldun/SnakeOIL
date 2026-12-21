"""The translation keeps the order of the model file (REQ-STR-042, maldun 2026-12-15)."""

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

SOURCE = """from snakeoil import Attribute, Part, comment

comment("first")


class Engine(Part): ...


comment("second", about=Engine)

Motor = Engine


class Mass(Attribute): ...


comment("third")


class Wheel(Part): ...
"""

# one mark per element of SOURCE, in its order
MARKS = [
    "first",
    "part def Engine",
    "second",
    "alias Motor",
    "attribute def Mass",
    "third",
    "part def Wheel",
]


def test_the_translation_keeps_the_order_of_the_model_file() -> None:
    """REQ-STR-042: comments, definitions and the alias come out in the order of the file.

    Example: a model with comment `first`, `Engine`, comment `second`, the alias `Motor`, `Mass`,
    comment `third` and `Wheel` is written in exactly that order.
    """
    # Given a model file that mixes comments, definitions and an alias
    diagnostics = Diagnostics()

    # When it is read and written
    text = write_structure(read_source(SOURCE, "m.pyoil", diagnostics), diagnostics)

    # Then no problem is reported and the elements stand in the order of the file
    assert diagnostics.problems == []
    places = [text.index(mark) for mark in MARKS]
    assert places == sorted(places)
