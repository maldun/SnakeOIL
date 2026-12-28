"""Checks of wrong imports (G-IMPORT.PAIR, stage 1).

Each set holds one fault, beside a set without it that translates (TR-IMP-002).
"""

from pathlib import Path

import pytest

from tests.helpers.import_models import (
    CAR,
    ENGINE,
    line_of,
    only_error,
    run,
    translate_set,
    translated,
    write_set,
)

GOOD = {"engine": ENGINE, "car": CAR}


def plain(statement: str) -> str:
    """A model with an import in line 1 that it does not use."""
    return f"{statement}\nfrom snakeoil import Part\n\n\nclass Car(Part): ...\n"


@pytest.mark.req("REQ-IMP-007")
def test_tc_imp_007_only_the_folder_of_the_model(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-IMP-007: a file in another folder is not found and not read.

    Example: elsewhere/engine.pyoil is no valid Python; reading it would show.
    """
    # Given a car whose engine lies only in the folder below, broken
    write_set(tmp_path, {"car": CAR, "elsewhere/engine": "class (:\n"})
    (tmp_path / "out").mkdir()

    for current in (tmp_path, tmp_path / "elsewhere"):
        # When the car is translated from its own folder and from the other one
        monkeypatch.chdir(current)
        result = run(tmp_path / "car.pyoil", tmp_path / "out" / "car.sysml")

        # Then the engine is not found, and its syntax error is not reported
        message = only_error(result, "car", 1)
        assert "engine.pyoil" in message
        assert "syntax" not in result.err


@pytest.mark.req("REQ-IMP-008")
def test_tc_imp_008_a_missing_file(tmp_path: Path) -> None:
    """TC-IMP-008: a missing model file is an error, a module of Python a warning.

    Example: `from engine import Engine` in line 3 without engine.pyoil.
    """
    # Given a model that imports a file that does not exist, in line 3
    missing = plain("from engine import Engine").replace("from", "\n\nfrom", 1)

    # When it is translated
    result = translate_set(tmp_path / "a", {"car": missing})

    # Then the error names the file, at line 3
    assert "engine.pyoil" in only_error(result, "car", 3)

    # And `import os` in its place is a warning that names os
    foreign = missing.replace("from engine import Engine", "import os")
    other = translate_set(tmp_path / "b", {"car": foreign})
    assert other.code == 0, other.err
    ((warning),) = other.problems
    assert (warning.line, warning.kind) == (3, "warning")
    assert "os" in warning.message


@pytest.mark.req("REQ-IMP-009")
@pytest.mark.parametrize(
    ("name", "hint"),
    [("Motor", "Engine"), ("Valve", "'Engine'"), ("Start", "cannot be imported")],
)
def test_tc_imp_009_a_missing_name(tmp_path: Path, name: str, hint: str) -> None:
    """TC-IMP-009: a name that is no importable definition of the module.

    Example: `from engine import Motor`: the message lists `Engine`.
    """
    # Given an engine with a class inside it and an action
    engine = (
        "from snakeoil import Action, Part\n\n\n"
        "class Engine(Part):\n    class Valve(Part): ...\n\n\n"
        "class Start(Action): ...\n"
    )
    translated(tmp_path / "good", {"engine": engine, "car": CAR})

    # When a car imports another name than Engine
    files = {"engine": engine, "car": plain(f"from engine import {name}")}
    result = translate_set(tmp_path / "bad", files)

    # Then the error names the module and the name
    message = only_error(result, "car", 1)
    assert "'engine'" in message
    assert f"'{name}'" in message

    # And it says what the module has, where the class stands, or that the kind is wrong
    assert hint in message


CYCLES = {
    "two files": {
        "car": CAR,
        "engine": "\nfrom car import Car\n" + ENGINE,
    },
    "three files": {
        "car": CAR,
        "engine": "\nfrom valve import Valve\n" + ENGINE,
        "valve": "\n\nfrom car import Car\n" + ENGINE.replace("Engine", "Valve"),
    },
    "one file": {"car": "from car import Car\n" + ENGINE.replace("Engine", "Car")},
}


@pytest.mark.req("REQ-IMP-010")
@pytest.mark.parametrize("case", sorted(CYCLES))
def test_tc_imp_010_cycles(tmp_path: Path, case: str) -> None:
    """TC-IMP-010: files that import each other are an error naming all of them.

    Example: car.pyoil line 1 -> engine.pyoil line 2 -> car.pyoil.
    """
    # Given a cycle; the n-th file has its import in line n
    files = CYCLES[case]

    # When the car is translated
    result = translate_set(tmp_path, files)

    # Then one error names every file with the line of its import
    last = list(files)[-1]
    message = only_error(result, last, len(files))
    for number, name in enumerate(files, start=1):
        assert f"{name}.pyoil (line {number})" in message


@pytest.mark.req("REQ-IMP-011")
@pytest.mark.parametrize("module", ["my-engine", "class"])
def test_tc_imp_011_no_module_name(tmp_path: Path, module: str) -> None:
    """TC-IMP-011: a file name that Python cannot import is explained.

    Example: `from my-engine import Engine` beside my-engine.pyoil.
    """
    # Given a file whose name is no module name, and an import of it
    files = {module: ENGINE, "car": CAR.replace("engine", module)}

    # When the car is translated
    result = translate_set(tmp_path, files)

    # Then the error names the module and the characters that are allowed
    message = only_error(result, "car", 1)
    assert f"'{module}'" in message
    assert "letters, digits and underscores" in message


@pytest.mark.req("REQ-IMP-012")
def test_tc_imp_012_one_name_from_two_modules(tmp_path: Path) -> None:
    """TC-IMP-012: the same name from two files is an error, twice from one is not.

    Example: `from cars import Engine` and `from boats import Engine`.
    """
    # Given two files with a class Engine, imported by one model
    first, second = "from cars import Engine\n", "from boats import Engine\n"
    rest = CAR.partition("\n")[2]
    files = {"cars": ENGINE, "boats": ENGINE, "car": first + second + rest}

    # When it is translated
    result = translate_set(tmp_path / "bad", files)

    # Then the error at the second import names Engine and both modules
    message = only_error(result, "car", 2)
    for name in ("Engine", "cars", "boats"):
        assert f"'{name}'" in message

    # And the same import written twice translates
    translated(tmp_path / "good", {"cars": ENGINE, "car": first + first + rest})


@pytest.mark.req("REQ-IMP-013")
@pytest.mark.parametrize("statement", ["{} = Engine()", "class {}(Part): ..."])
def test_tc_imp_013_the_name_of_a_module_again(tmp_path: Path, statement: str) -> None:
    """TC-IMP-013: a class or usage may not have the name of an imported module.

    Example: `engine = Engine()` beside `from engine import Engine`.
    """
    # Given the same model with a free name, which translates
    good = CAR + "\n\n" + statement.format("spare") + "\n"
    translated(tmp_path / "good", {"engine": ENGINE, "car": good})

    # When the name is that of the imported module
    line = statement.format("engine")
    bad = CAR + "\n\n" + line + "\n"
    result = translate_set(tmp_path / "bad", {"engine": ENGINE, "car": bad})

    # Then the error is at that line and names it
    assert "'engine'" in only_error(result, "car", line_of(bad, line))


@pytest.mark.req("REQ-IMP-014")
@pytest.mark.parametrize(
    "statement",
    [
        "from engine import *",
        "from engine import Engine as E",
        "from parts.engine import Engine",
        "from .engine import Engine",
    ],
)
def test_tc_imp_014_forms_that_come_later(tmp_path: Path, statement: str) -> None:
    """TC-IMP-014: wanted forms of later goals say that they are not supported yet.

    Example: `from engine import *`.
    """
    # Given a file to import, also in the folder parts, and the form in line 3
    source = plain(statement).replace("from", "\n\nfrom", 1)
    files = {"engine": ENGINE, "parts/engine": ENGINE, "car": source}

    # When the car is translated
    result = translate_set(tmp_path, files)

    # Then the error is at line 3 and says so
    assert "not supported yet" in only_error(result, "car", 3)


@pytest.mark.req("REQ-IMP-015")
@pytest.mark.parametrize(
    ("engine", "line"),
    [
        ("\n\n\n\nfrom fuel import Fuel\n" + ENGINE, 5),
        (ENGINE.replace("): ...", "):\n    x: Nothing"), 5),
    ],
    ids=["missing import", "unknown type"],
)
def test_tc_imp_015_the_chain(tmp_path: Path, engine: str, line: int) -> None:
    """TC-IMP-015: an error in an imported file names the files that led to it.

    Example: engine.pyoil line 5, imported by gearbox line 4, by car line 2.
    """
    # Given car (line 2) -> gearbox (line 4) -> engine, which has a fault
    gearbox = "\n\n\n" + CAR.replace("Car", "Gearbox")
    car = "\n" + CAR.replace("engine", "gearbox").replace("Engine", "Gearbox")
    files = {"engine": ENGINE, "gearbox": gearbox, "car": car}
    translated(tmp_path / "good", files)

    # When the car is translated
    result = translate_set(tmp_path / "bad", files | {"engine": engine})

    # Then the error names the engine and its line
    only_error(result, "engine", line)

    # And the messages name both importing files with their lines
    assert "gearbox.pyoil line 4" in result.err
    assert "car.pyoil line 2" in result.err


@pytest.mark.req("REQ-IMP-016")
@pytest.mark.parametrize("faulty", ["car", "engine"])
def test_tc_imp_016_nothing_is_written(tmp_path: Path, faulty: str) -> None:
    """TC-IMP-016: after an error in any file no result is written.

    Example: the engine is wrong: neither engine.sysml nor a new car.sysml.
    """
    # Given a set with a fault in one file, and an old car.sysml
    files = GOOD | {faulty: GOOD[faulty] + "\n\nclass Bad(Part):\n    x: Nothing\n"}
    (tmp_path / "out").mkdir()
    (tmp_path / "out" / "car.sysml").write_text("old")

    # When the car is translated with -o
    result = translate_set(tmp_path, files)

    # Then the run fails, the old file is unchanged and there is no new one
    assert result.code == 1, result.err
    assert result.results == {"car.sysml": "old"}


@pytest.mark.req("REQ-IMP-013")
@pytest.mark.parametrize(
    ("requirement_id", "name"),
    [("R-1", "engine"), ("engine", "strong")],
    ids=["name", "id"],
)
def test_tc_imp_013_a_requirement_named_like_a_module(
    tmp_path: Path, requirement_id: str, name: str
) -> None:
    """TC-IMP-013: a requirement and its id may not have the name of a module.

    Example: `@requirement(id="engine")` beside `from engine import Engine`.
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

    # When the requirement has the name of the module as name or as id
    bad = source.format(requirement_id, name)
    result = translate_set(tmp_path / "bad", {"engine": engine, "car": bad})

    # Then the error is at the requirement and names it
    message = only_error(result, "car", line_of(bad, f"def {name}"))
    assert "'engine'" in message
