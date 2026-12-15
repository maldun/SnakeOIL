"""Wanted: the translation keeps the order of the model file (maldun, 2026-12-15).

No requirement asks for this yet. The writer groups elements by kind (REQ-SWR-062 and
deviation D-16), so the check is an expected failure. It is strict: once the writer keeps
the order, it fails until the mark is removed.
"""

import pytest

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


@pytest.mark.xfail(strict=True, reason="the writer groups by kind (D-16)")
def test_the_translation_keeps_the_order_of_the_model_file() -> None:
    diagnostics = Diagnostics()
    text = write_structure(read_source(SOURCE, "m.pyio", diagnostics), diagnostics)
    assert diagnostics.problems == []
    places = [text.index(mark) for mark in MARKS]
    assert places == sorted(places)
