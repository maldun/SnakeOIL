"""Regression tests of the findings F-1, F-2, F-4, F-8 and F-9 of Verify (G-IMPORT.PAIR)."""

from pathlib import Path

import pytest

from tests.helpers.import_models import (
    CAR as PAIR_CAR,
)
from tests.helpers.import_models import (
    ENGINE,
    line_of,
    only_error,
    run,
    translate_set,
    translated,
    write_set,
)

POWER = "from snakeoil import Part, attribute, requirement\n\n\n"
STRONG_ENGINE = POWER + "class Engine(Part):\n    power: attribute[float]\n"
CAR = (
    "\nfrom engine import Engine\n"
    "from snakeoil import Part, requirement\n\n\n"
    "class Car(Part):\n    motor: Engine\n"
)
FUNCTION = (
    '\n\n@requirement(id="{id}")\n'
    "def {name}(c: {subject}) -> bool:\n"
    '    """Strong."""\n'
    "    return c.{path} > 1.0\n"
)
CLASS = (
    '\n\n@requirement(id="{id}")\n'
    "class {name}:\n"
    '    """Strong."""\n\n'
    "    subject = Car\n"
    "    constraint = lambda c: c.motor.power > 1.0\n"
)


def twice(name: str) -> str:
    """An engine file with a requirement named like a class: the writer reports it."""
    return STRONG_ENGINE.replace("Engine", name) + FUNCTION.format(
        id="R-1", name=name, subject=name, path="power"
    )


def test_f_1_an_error_of_the_writer_names_the_chain(tmp_path: Path) -> None:
    """F-1, REQ-IMP-015: the chain is told for errors found after the reading too.

    Example: engine.pyoil, imported by gearbox line 3, by car line 2.
    """
    # Given car (line 2) -> gearbox (line 3) -> engine, where two names become one
    gearbox = (
        "\n\nfrom engine import Engine\nfrom snakeoil import Part\n\n\n"
        "class Gearbox(Part):\n    motor: Engine\n"
    )
    car = "\nfrom gearbox import Gearbox\nfrom snakeoil import Part\n\n\n"
    car += "class Car(Part):\n    box: Gearbox\n"
    files = {"engine": STRONG_ENGINE, "gearbox": gearbox, "car": car}
    translated(tmp_path / "good", files)

    # When the car is translated
    engine = twice("Engine")
    result = translate_set(tmp_path / "bad", files | {"engine": engine})

    # Then the error is in the engine, and both importing files are named
    message = only_error(result, "engine", line_of(engine, "def Engine"))
    assert "both become 'Engine'" in message
    folder = tmp_path / "bad"
    chain = f"imported by {folder / 'gearbox.pyoil'} line 3"
    chain += f", imported by {folder / 'car.pyoil'} line 2"
    ((told),) = [x for x in result.err.splitlines() if chain in x]
    assert str(folder / "engine.pyoil") in told


def test_f_1_each_wrong_file_has_its_own_chain(tmp_path: Path) -> None:
    """F-1: two imported files with such errors give two lines, each with its import.

    Example: engine.pyoil by car line 1, tank.pyoil by car line 2.
    """
    # Given a car that imports two files with an error of the writer
    car = (
        "from engine import Engine\nfrom tank import Tank\nfrom snakeoil import Part\n"
    )
    car += "\n\nclass Car(Part):\n    motor: Engine\n    fuel: Tank\n"
    files = {"engine": twice("Engine"), "tank": twice("Tank"), "car": car}

    # When it is translated
    result = translate_set(tmp_path, files)

    # Then each file is named with the line that imports it
    told = [x for x in result.err.splitlines() if "imported by" in x]
    assert result.code == 1
    assert ["engine.pyoil" in told[0], "line 1)" in told[0]] == [True, True]
    assert ["tank.pyoil" in told[1], "line 2)" in told[1]] == [True, True]


def test_f_9_a_correct_file_after_a_wrong_one_has_no_chain(tmp_path: Path) -> None:
    """F-9, REQ-IMP-015: only the wrong file is told, not a correct one written later.

    Example: engine.pyoil has an error, tank.pyoil has none; the car imports both.
    """
    # Given a car that imports a wrong engine, then a correct tank
    car = (
        "from engine import Engine\nfrom tank import Tank\nfrom snakeoil import Part\n"
    )
    car += "\n\nclass Car(Part):\n    motor: Engine\n    fuel: Tank\n"
    tank = STRONG_ENGINE.replace("Engine", "Tank")

    # When it is translated
    files = {"engine": twice("Engine"), "tank": tank, "car": car}
    result = translate_set(tmp_path, files)

    # Then the only line about an import is that of the engine
    assert result.code == 1
    (told,) = [x for x in result.err.splitlines() if "imported by" in x]
    assert "engine.pyoil" in told


def test_f_9_a_warning_in_an_imported_file_has_no_chain(tmp_path: Path) -> None:
    """F-9: a warning of the writer is no error, so nothing is told about an import.

    Example: the prose of a requirement in engine.pyoil, which is not verified.
    """
    # Given a car that imports an engine with a requirement that has a docstring
    engine = STRONG_ENGINE + FUNCTION.format(
        id="R-1", name="strong", subject="Engine", path="power"
    )

    # When it is translated
    result = translate_set(tmp_path, {"engine": engine, "car": CAR})

    # Then it succeeds with the warning, and no message calls the engine wrong
    assert result.code == 0
    assert [(p.file, p.kind) for p in result.problems] == [("engine.pyoil", "warning")]
    assert "imported" not in result.err


def test_f_1_the_named_file_has_no_chain(tmp_path: Path) -> None:
    """F-1: an error of the writer in the translated file itself names no import.

    Example: car.pyoil alone, with a class and a requirement `Car`.
    """
    # Given a file that imports nothing and has two names that become one
    # When it is translated
    result = translate_set(tmp_path, {"car": twice("Car")})

    # Then the error is told, and nothing about imports
    assert result.code == 1
    assert "both become 'Car'" in result.err
    assert "imported" not in result.err


@pytest.mark.parametrize(
    ("text", "requirement_id", "name", "taken", "place"),
    [
        (FUNCTION, "R-1", "Engine", "Engine", "def Engine"),
        (FUNCTION, "Engine", "strong", "Engine", "def strong"),
        (FUNCTION, "engine", "strong", "engine", "def strong"),
        (CLASS, "Engine", "Strong", "Engine", "class Strong"),
        (CLASS, "engine", "Strong", "engine", "class Strong"),
    ],
    ids=["name", "id", "id of module", "class id", "class id of module"],
)
def test_f_2_a_requirement_that_hides_an_import(
    tmp_path: Path, text: str, requirement_id: str, name: str, taken: str, place: str
) -> None:
    """F-2: a requirement may not have the name or id of an import or of its module.

    Example: `@requirement(id="engine")` beside `from engine import Engine`: the pilot
    would look for `Engine` in the requirement.
    """
    # Given a requirement with a free name and id, which translates
    values = {"subject": "Car", "path": "motor.power"}
    good = CAR + text.format(id="R-1", name="strong", **values)
    translated(tmp_path / "good", {"engine": STRONG_ENGINE, "car": good})

    # When its name or id is that of the import
    bad = CAR + text.format(id=requirement_id, name=name, **values)
    result = translate_set(tmp_path / "bad", {"engine": STRONG_ENGINE, "car": bad})

    # Then the error is at the requirement and names it and the line of the import
    message = only_error(result, "car", line_of(bad, place))
    assert f"'{taken}'" in message
    assert "import of engine::Engine (line 2)" in message


def test_f_2_a_file_without_that_import_may_use_the_id(tmp_path: Path) -> None:
    """F-2: only the names a file imports are taken, not those of files further down.

    Example: `id="engine"` in a car that imports only `gearbox`.
    """
    # Given car -> gearbox -> engine, and a requirement of the car with the id engine
    gearbox = "from engine import Engine\nfrom snakeoil import Part, attribute\n\n\n"
    gearbox += "class Gearbox(Part):\n    motor: Engine\n    power: attribute[float]\n"
    car = CAR.replace("engine", "gearbox").replace("Engine", "Gearbox")
    car += FUNCTION.format(id="engine", name="q", subject="Car", path="motor.power")

    # When it is translated / Then there is no error
    files = {"engine": ENGINE, "gearbox": gearbox, "car": car}
    text = translated(tmp_path, files)
    assert "requirement def <'engine'> q" in text or "<engine> q" in text


SUM = "    return " + " + ".join(["c.power"] * 500) + " > 1.0\n"
NAMES = "    n0 = c.power\n"
NAMES += "".join(f"    n{i} = n{i - 1} + 1.0\n" for i in range(1, 400))
NAMES += "    return n399 > 1.0\n"


@pytest.mark.parametrize("body", [SUM, NAMES], ids=["reader", "writer"])
def test_f_8_a_too_deep_file_names_the_chain(tmp_path: Path, body: str) -> None:
    """F-8, REQ-IMP-015: the chain is told when the recursion limit is reached too.

    Example: a sum of 500 terms (the reader stops) or 400 local names that each add 1
    to the one before (the writer stops) in engine.pyoil, imported by gearbox, by car.
    """
    # Given car (line 2) -> gearbox (line 3) -> engine with a formula that is too deep
    gearbox = (
        "\n\nfrom engine import Engine\nfrom snakeoil import Part\n\n\n"
        "class Gearbox(Part):\n    motor: Engine\n"
    )
    car = "\nfrom gearbox import Gearbox\nfrom snakeoil import Part\n\n\n"
    car += "class Car(Part):\n    box: Gearbox\n"
    engine = STRONG_ENGINE
    engine += '\n\n@requirement(id="R-1")\ndef strong(c: Engine) -> bool:\n' + body

    # When the car is translated
    files = {"engine": engine, "gearbox": gearbox, "car": car}
    result = translate_set(tmp_path, files)

    # Then the message names the engine and both importing files with their lines
    (told,) = [x for x in result.err.splitlines() if "nested too deeply" in x]
    assert (result.code, result.results) == (2, {})
    assert str(tmp_path / "engine.pyoil") in told
    chain = f"imported by {tmp_path / 'gearbox.pyoil'} line 3"
    chain += f", imported by {tmp_path / 'car.pyoil'} line 2"
    assert chain in told


def test_f_4_a_private_definition_cannot_be_imported(tmp_path: Path) -> None:
    """F-4: the error stands at the import and names the definition and its module.

    Example: `from engine import Engine` where the engine is marked `@private`.
    """
    # Given a car whose engine is private in its file
    private = ENGINE.replace("import Part", "import Part, private")
    private = private.replace("class Engine", "@private\nclass Engine")
    translated(tmp_path / "good", {"engine": ENGINE, "car": PAIR_CAR})

    # When the car is translated
    result = translate_set(tmp_path / "bad", {"engine": private, "car": PAIR_CAR})

    # Then the import is the error, and nothing is written
    message = only_error(result, "car", line_of(PAIR_CAR, "from engine"))
    assert "'Engine' is private in the module 'engine'" in message


def test_f_4_the_output_is_not_the_result_of_an_imported_file(tmp_path: Path) -> None:
    """F-4: one result may not replace the other.

    Example: `translate car.pyoil -o out/engine.sysml`, the car imports engine.pyoil.
    """
    # Given a car that imports an engine / When its output has the engine's name
    files = {"engine": ENGINE, "car": PAIR_CAR}
    result = translate_set(tmp_path, files, output="engine.sysml")

    # Then the run stops with a message about that file, and nothing is written
    assert (result.code, result.results) == (2, {})
    told = f"{tmp_path / 'out' / 'engine.sysml'} is also the result of an imported file"
    assert told in result.err


def test_f_4_the_output_does_not_replace_an_imported_model(tmp_path: Path) -> None:
    """F-4: an imported model file is never overwritten.

    Example: `translate car.pyoil -o engine.pyoil`, the car imports engine.pyoil.
    """
    # Given a car that imports an engine
    write_set(tmp_path, {"engine": ENGINE, "car": PAIR_CAR})
    engine = tmp_path / "engine.pyoil"

    # When the output is the engine's model file
    result = run(tmp_path / "car.pyoil", engine)

    # Then the run stops with a message about that file, and both models are untouched
    assert result.code == 2
    assert f"the output is the same file as the model: {engine}" in result.err
    assert result.results == {"engine.pyoil": ENGINE, "car.pyoil": PAIR_CAR}
