"""Checks of definitions imported from other model files (G-IMPORT.PAIR, stage 1).

Expected lines are written from the requirements and the SysML v2 forms (TR-IMP-003).
"""

import shutil
from pathlib import Path

import pytest

from tests.helpers.import_models import (
    CAR,
    ENGINE,
    PAIR,
    run,
    translate_set,
    translated,
)

KINDS = {
    "parts": (
        "from snakeoil import Attribute, Out, Part, Port, PortDef\n\n\n"
        "class Wheel(Part): ...\n\n\n"
        "class Colour(Attribute): ...\n\n\n"
        "class Torque(float):\n    pass\n\n\n"
        "class Shaft(PortDef):\n    turning: Port[Out, Torque]\n"
    ),
    "car": (
        "from parts import Colour, Shaft, Torque, Wheel\n"
        "from snakeoil import Part, attribute\n\n\n"
        "class Car(Part):\n"
        "    front: Wheel\n"
        "    paint: attribute[Colour]\n"
        "    pull: attribute[Torque]\n"
        "    drive: Shaft\n"
    ),
}


def lines(text: str) -> list[str]:
    """The lines of a result without their indentation."""
    return [line.strip() for line in text.splitlines()]


def pair(folder: Path) -> Path:
    """A copy of the example pair; the path of its car."""
    shutil.copytree(PAIR, folder)
    return folder / "car.pyoil"


@pytest.mark.req("REQ-IMP-001")
def test_tc_imp_001_a_name_of_another_file(tmp_path: Path) -> None:
    """TC-IMP-001: `from engine import Engine` makes `Engine` the class of engine.pyoil.

    Example: `motor: Engine` becomes `part motor : Engine;`.
    """
    # Given an engine and a car that imports it
    files = {"engine": ENGINE, "car": CAR}

    # When the car is translated
    text = translated(tmp_path, files)

    # Then the member has the imported class as its type
    assert "part motor : Engine;" in lines(text)


@pytest.mark.req("REQ-IMP-002")
def test_tc_imp_002_the_four_kinds(tmp_path: Path) -> None:
    """TC-IMP-002: part classes, attribute and port definitions and unit types.

    Example: `paint: attribute[Colour]` becomes `attribute paint : Colour;`.
    """
    # Given a file with one definition of each kind and a model that uses all four
    # When the model is translated
    result = translate_set(tmp_path, KINDS)

    # Then there is no message, and each use is in the result
    assert (result.code, result.problems) == (0, []), result.err
    found = lines(result.results["car.sysml"])
    assert "part front : Wheel;" in found
    assert "attribute paint : Colour;" in found
    assert "attribute pull : Torque;" in found
    assert "port drive : Shaft;" in found


@pytest.mark.req("REQ-IMP-003")
def test_tc_imp_003_the_origin_is_visible(tmp_path: Path) -> None:
    """TC-IMP-003: each imported definition has one private import from its package.

    Example: `private import engine::Engine;`.
    """
    # Given the example car, which imports Engine and Kilowatt from engine
    car = pair(tmp_path / "pair")
    (tmp_path / "out").mkdir()

    # When it is translated
    result = run(car, tmp_path / "out" / "car.sysml")

    # Then each of the two has exactly one import line
    found = [x for x in lines(result.results["car.sysml"]) if "import engine" in x]
    assert found == [
        "private import engine::Engine;",
        "private import engine::Kilowatt;",
    ]


@pytest.mark.req("REQ-IMP-004")
def test_tc_imp_004_no_copies(tmp_path: Path) -> None:
    """TC-IMP-004: a definition is only in the result of its own file.

    Example: `part def Engine` is in engine.sysml and not in car.sysml.
    """
    # Given the example pair
    car = pair(tmp_path / "pair")
    (tmp_path / "out").mkdir()

    # When the car is translated with -o
    result = run(car, tmp_path / "out" / "car.sysml")

    # Then the engine is defined once in its own result and not in that of the car
    assert result.results["engine.sysml"].count("part def Engine") == 1
    assert "part def Engine" not in result.results["car.sysml"]


@pytest.mark.req("REQ-IMP-005")
def test_tc_imp_005_results_of_all_files(tmp_path: Path) -> None:
    """TC-IMP-005: with -o every imported file gets its result beside the named one.

    Example: `-o out/vehicle.sysml` also gives out/gearbox.sysml and out/engine.sysml.
    """
    # Given car -> gearbox -> engine, and an old engine.sysml in the output folder
    files = {
        "engine": ENGINE,
        "gearbox": CAR.replace("Car", "Gearbox"),
        "car": CAR.replace("engine", "gearbox").replace("Engine", "Gearbox"),
    }
    (tmp_path / "out").mkdir()
    (tmp_path / "out" / "engine.sysml").write_text("old")

    # When the car is translated with -o out/vehicle.sysml
    result = translate_set(tmp_path, files, output="vehicle.sysml")

    # Then the folder holds the three results and nothing else, and the old one is new
    assert result.code == 0, result.err
    assert sorted(result.results) == ["engine.sysml", "gearbox.sysml", "vehicle.sysml"]
    assert result.results["engine.sysml"].startswith("package engine {")


@pytest.mark.req("REQ-IMP-006")
def test_tc_imp_006_without_an_output_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-IMP-006: without -o only the result of the named file is printed.

    Example: car.pyoil prints `package car`, and a note names engine.pyoil.
    """
    # Given the example pair, as the current folder
    car = pair(tmp_path / "pair")
    monkeypatch.chdir(car.parent)

    # When the car is translated without -o
    result = run(car, None)

    # Then only its package is printed, and the note is in the error output
    assert result.code == 0, result.err
    assert result.out.startswith("package car {")
    assert result.out.count("\npackage ") == 0
    assert "engine.pyoil" in result.err

    # And no file is written
    names = sorted(p.name for p in tmp_path.rglob("*") if p.is_file())
    assert names == ["car.pyoil", "engine.pyoil"]


@pytest.mark.req("REQ-IMP-021")
def test_tc_imp_021_a_file_imported_twice(tmp_path: Path) -> None:
    """TC-IMP-021: a file reached on two ways gives one definition.

    Example: `Rpm` of engine.pyoil is one type in the car and in the gearbox, so
    their speeds can be bound.
    """
    # Given car -> engine and car -> gearbox -> engine, both with a value of type Rpm
    head = "from snakeoil import Part, attribute\n\n\n"
    engine = head + "class Rpm(float):\n    pass\n\n\n"
    engine += "class Engine(Part):\n    speed: attribute[Rpm]\n"
    gearbox = "from engine import Rpm\n" + head
    gearbox += "class Gearbox(Part):\n    speed: attribute[Rpm]\n"
    car = (
        "from engine import Engine\nfrom gearbox import Gearbox\n"
        "from snakeoil import Part, bind\n\n\n"
        "class Car(Part):\n"
        "    motor: Engine = Engine()\n"
        "    box: Gearbox = Gearbox()\n"
        "    bind(motor.speed, box.speed)\n"
    )

    # When the car is translated with -o
    files = {"engine": engine, "gearbox": gearbox, "car": car}
    result = translate_set(tmp_path, files)

    # Then the types fit without a message, and there is one result for each file
    assert (result.code, result.problems) == (0, []), result.err
    assert "bind motor.speed = box.speed;" in lines(result.results["car.sysml"])
    assert sorted(result.results) == ["car.sysml", "engine.sysml", "gearbox.sysml"]


@pytest.mark.req("REQ-IMP-022")
def test_tc_imp_022_two_folders(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-IMP-022: the results do not depend on where the files lie.

    Example: the pair in `a` and in `other place` gives the same bytes.
    """
    # Given two copies of the example pair
    first = pair(tmp_path / "a")
    second = pair(tmp_path / "other place")
    for name in ("one", "two"):
        (tmp_path / name).mkdir()

    # When one is translated from inside its folder, the other with its full path
    monkeypatch.chdir(first.parent)
    one = run(Path("car.pyoil"), tmp_path / "one" / "car.sysml")
    two = run(second, tmp_path / "two" / "car.sysml")

    # Then both give the same two results
    assert (one.code, two.code) == (0, 0)
    assert sorted(one.results) == ["car.sysml", "engine.sysml"]
    for name in one.results:
        ours = (tmp_path / "one" / name).read_bytes()
        assert ours == (tmp_path / "two" / name).read_bytes()
