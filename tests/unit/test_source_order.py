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
    diagnostics = Diagnostics()
    text = write_structure(read_source(SOURCE, "m.pyio", diagnostics), diagnostics)
    assert diagnostics.problems == []
    places = [text.index(mark) for mark in MARKS]
    assert places == sorted(places)
