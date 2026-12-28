"""Checks of what a name means in a set of files (G-IMPORT.PAIR, FB-01, stage 1).

Each set holds one fault, beside a set without it that translates (TR-IMP-002).
"""

from pathlib import Path

import pytest

from tests.helpers.import_models import (
    BOATS,
    CARS,
    ENGINE,
    REDEFINED,
    line_of,
    only_error,
    translate_set,
    translated,
)

OWN = "class Engine(Part): ...\n"
USE = "class Car(Part):\n    motor: Engine\n"


@pytest.mark.req("REQ-IMP-017")
@pytest.mark.parametrize("order", [(OWN, USE), (USE, OWN)], ids=["above", "below"])
def test_tc_imp_017_an_own_class_beside_an_import(
    tmp_path: Path, order: tuple[str, str]
) -> None:
    """TC-IMP-017: a file may not define a class with a name that it imports.

    Example: `class Engine(Part)` beside `from engine import Engine`.
    """
    # Given a model that imports Engine and defines it, above or below its use
    head = "from engine import Engine\nfrom snakeoil import Part\n\n\n"
    source = head + "\n\n".join(order)
    good = source.replace("class Engine", "class Spare")
    translated(tmp_path / "good", {"engine": ENGINE, "car": good})

    # When it is translated
    result = translate_set(tmp_path / "bad", {"engine": ENGINE, "car": source})

    # Then the error is at the class and names the class and the module
    message = only_error(result, "car", line_of(source, "class Engine"))
    assert "'Engine'" in message
    assert "engine" in message.replace("Engine", "")


@pytest.mark.req("REQ-IMP-018")
def test_tc_imp_018_a_wrong_redefinition(tmp_path: Path) -> None:
    """TC-IMP-018: `redefines` through a class that only has the right name.

    Example: X derives from the Base of right.pyoil, which has no `eng`; the Base of
    left.pyoil has one.
    """
    # Given the three files of FB-01
    head = "from snakeoil import Part, attribute\n\n\n"
    left = head + "class E(Part):\n    mass: attribute[float]\n\n\n"
    left += "class Base(Part):\n    eng: E\n"
    right = head + "class Base(Part):\n    other: attribute[float]\n\n\n"
    right += "class B(Base):\n    more: attribute[float]\n"
    top = (
        "from left import Base, E\nfrom right import B\n"
        "from snakeoil import redefines\n\n\n"
        "class X(B):\n    eng: E = redefines(Base.eng)\n"
    )

    # When the third is translated
    result = translate_set(tmp_path, {"left": left, "right": right, "top": top}, "top")

    # Then the error is at the line of eng and names it
    message = only_error(result, "top", line_of(top, "eng: E"))
    assert "eng" in message


@pytest.mark.req("REQ-IMP-019")
def test_tc_imp_019_a_valid_redefinition(tmp_path: Path) -> None:
    """TC-IMP-019: another class of the same name does not disturb a valid model.

    Example: X -> B -> Mid of right.pyoil -> Root; left.pyoil has another Mid.
    """
    # Given three files with a class Mid in two of them
    # When the third is translated
    text = translated(tmp_path, REDEFINED, "top")

    # Then the redefinition is in the result
    assert "        part eng : E redefines eng;" in text.splitlines()


CONSTRAINT = (
    '@requirement(id="R-1")\n'
    "def strong(c: Car) -> bool:\n"
    '    """The car is strong."""\n'
    "    return c.engine.{} > 1.0\n"
)
GUARD = (
    "class Flow(StateMachine):\n"
    "    subject = Car\n\n"
    "    class Off(State):\n        initial = True\n\n"
    "    class On(State): ...\n\n"
    "    @transition(Off, On)\n"
    "    @staticmethod\n"
    "    def strong(c: Car) -> bool:\n"
    "        return c.engine.{} > 1.0\n"
)
IMPORTS = ["from boats import Boat\n", "from cars import Car\n"]


@pytest.mark.req("REQ-IMP-020")
@pytest.mark.parametrize("order", [IMPORTS, IMPORTS[::-1]], ids=["boats", "cars"])
@pytest.mark.parametrize("place", [CONSTRAINT, GUARD], ids=["constraint", "guard"])
def test_tc_imp_020_paths_through_parts(
    tmp_path: Path, place: str, order: list[str]
) -> None:
    """TC-IMP-020: a path looks into the class that the file of the part means.

    Example: the Engine of cars.pyoil has `power`, that of boats.pyoil has `mass`.
    """
    # Given two files with a class Engine, and a path through the car
    names = "Part, State, StateMachine, requirement, transition"
    head = "".join(order) + f"from snakeoil import {names}\n\n\n"
    head += "class Pair(Part):\n    car: Car\n    boat: Boat\n\n\n"
    files = {"cars": CARS, "boats": BOATS}

    # When the path names the member of the right class
    text = translated(
        tmp_path / "good", files | {"m": head + place.format("power")}, "m"
    )

    # Then it is in the result
    assert "engine.power > 1.0" in text

    # And the member of the other class is an error in the function that names it
    source = head + place.format("mass")
    result = translate_set(tmp_path / "bad", files | {"m": source}, "m")
    ((problem),) = [p for p in result.problems if p.kind == "error"]
    first = line_of(source, "def strong")
    only_error(result, "m", problem.line)
    assert first <= problem.line <= source.count("\n")
    assert "'mass'" in problem.message


USES = {
    "parameter": '@requirement(id="R-1")\ndef r(e: Engine) -> bool:\n'
    '    """Strong."""\n    return e.power > 1.0\n',
    "requirement subject": '@requirement(id="R-1")\nclass Strong:\n'
    '    """Strong."""\n\n    subject = Engine\n'
    "    constraint = lambda e: e.power > 1.0\n",
    "machine subject": "class Flow(StateMachine):\n    subject = Engine\n\n"
    "    class Off(State):\n        initial = True\n",
    "member": "class Garage(Part):\n    spare: Engine\n",
    "base class": "class Diesel(Engine): ...\n",
}
NAMES = "from snakeoil import Part, State, StateMachine, requirement\n\n\n"
OTHER = "class Truck(Car): ...\n\n\n"


@pytest.mark.req("REQ-IMP-025")
@pytest.mark.parametrize("use", sorted(USES))
def test_tc_imp_027_a_name_that_is_not_imported(tmp_path: Path, use: str) -> None:
    """TC-IMP-027: a definition of another file has to be imported to be named.

    Example: `def r(e: Engine)` with only `from cars import Car`.
    """
    # Given a model that imports Car and Engine and uses both, which translates
    rest = NAMES + OTHER + USES[use]
    good = "from cars import Car, Engine\n" + rest
    translated(tmp_path / "good", {"cars": CARS, "m": good}, "m")

    # When only Car is imported
    source = "from cars import Car\n" + rest
    result = translate_set(tmp_path / "bad", {"cars": CARS, "m": source}, "m")

    # Then the error is at the line of the use and names Engine
    message = only_error(result, "m", line_of(source, "Engine"))
    assert "'Engine'" in message


@pytest.mark.req("REQ-IMP-025")
def test_tc_imp_027_a_path_needs_no_import(tmp_path: Path) -> None:
    """TC-IMP-027: a member reached by a path is not named, so it needs no import.

    Example: `c.engine.power` with only `from cars import Car`.
    """
    # Given a model that imports only Car
    head = "from cars import Car\nfrom snakeoil import requirement\n\n\n"

    # When it names the power of the engine by a path
    files = {"cars": CARS, "m": head + CONSTRAINT.format("power")}
    text = translated(tmp_path, files, "m")

    # Then it is translated
    assert "c.engine.power > 1.0" in text


@pytest.mark.req("REQ-IMP-017")
@pytest.mark.parametrize(
    ("requirement_id", "name"),
    [("R-1", "Engine"), ("Engine", "strong")],
    ids=["name", "id"],
)
def test_tc_imp_017_a_requirement_named_like_an_import(
    tmp_path: Path, requirement_id: str, name: str
) -> None:
    """TC-IMP-017: a requirement and its id may not have an imported name.

    Example: `@requirement(id="Engine")` beside `from engine import Engine`.
    """
    # Given a car with an imported engine and a requirement, which translates
    source = (
        "from engine import Engine\nfrom snakeoil import Part, requirement\n\n\n"
        "class Car(Part):\n    motor: Engine\n\n\n"
        '@requirement(id="{}")\ndef {}(c: Car) -> bool:\n'
        "    return c.motor.power > 1.0\n"
    )
    engine = "from snakeoil import Part, attribute\n\n\n"
    engine += "class Engine(Part):\n    power: attribute[float]\n"
    good = source.format("R-1", "strong")
    translated(tmp_path / "good", {"engine": engine, "car": good})

    # When the requirement has the imported name as name or as id
    bad = source.format(requirement_id, name)
    result = translate_set(tmp_path / "bad", {"engine": engine, "car": bad})

    # Then the error is at the requirement and names the name and the module
    message = only_error(result, "car", line_of(bad, f"def {name}"))
    assert "'Engine'" in message
    assert "engine" in message.replace("Engine", "")
