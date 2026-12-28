"""Own checks of models that import files of their folder (G-IMPORT.PAIR, round 04)."""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.together import check_together, dependency_order
from snakeoil.translate import main

PAIR = Path(__file__).parents[2] / "examples" / "import_pair"
ENGINE = "from snakeoil import Part\n\n\nclass Engine(Part):\n    pass\n"
CAR = "from engine import Engine\nfrom snakeoil import Part\n\n\nclass Car(Part):\n    motor: Engine\n"


def translate(folder: Path, **files: str) -> tuple[int, str, list[str]]:
    """Write the files, translate car.pyoil into out/; (code, messages, results)."""
    folder.mkdir(exist_ok=True)
    for name, text in files.items():
        (folder / f"{name}.pyoil").write_text(text)
    out = folder / "out"
    out.mkdir(exist_ok=True)
    err = io.StringIO()
    argv = [str(folder / "car.pyoil"), "-o", str(out / "car.sysml")]
    code = main(argv, stdout=io.StringIO(), stderr=err)
    return code, err.getvalue(), sorted(p.name for p in out.iterdir())


def copy_and_translate(source: str, folder: Path) -> dict[str, str]:
    shutil.copytree(PAIR / source, folder)
    code, _, _ = translate(folder)
    assert code == 0
    return {p.name: p.read_text() for p in (folder / "out").iterdir()}


def test_both_forms_and_two_folders_give_the_same_results(tmp_path: Path) -> None:
    """FR-14, FR-23, NFR-8: the way of importing and the folder change no result.

    Example: `e.Engine` and `Engine` both give `part motor : Engine;`.
    """
    # Given the example pair, in two folders and in two ways of importing
    # When each is translated / Then the results are equal
    first = copy_and_translate("singly", tmp_path / "a")
    assert first == copy_and_translate("singly", tmp_path / "other place")
    assert first == copy_and_translate("by_module", tmp_path / "b")
    # And the car names the engine of the other file
    assert "private import engine::Engine;" in first["car.sysml"]
    assert "part motor : Engine;" in first["car.sysml"]
    assert "part def Engine" not in first["car.sysml"]


SO = "import snakeoil as so\nimport engine as e\n\n\nclass Car(so.Part):\n    motor: "


@pytest.mark.parametrize(
    ("files", "place", "words"),
    [
        (
            {"car": CAR},
            "car.pyoil:1:",
            ["engine.pyoil", "not found in the folder of", "car.pyoil'"],
        ),
        (
            {
                "car": CAR.replace("Engine", "Valve"),
                "engine": ENGINE.replace("pass", "class Valve(Part):\n        pass"),
            },
            "car.pyoil:1:",
            ["'Valve' stands inside the class 'Engine'", "outside"],
        ),
        (
            {"car": CAR.replace("Engine", "Motor"), "engine": ENGINE},
            "car.pyoil:1:",
            ["no name 'Motor'", "it has: Engine"],
        ),
        (
            {"car": CAR, "engine": "import car\n" + ENGINE},
            "engine.pyoil:1:",
            ["cycle", "car.pyoil (line 1)", "engine.pyoil (line 1)"],
        ),
        ({"car": "import car\n" + ENGINE}, "car.pyoil:1:", ["cycle"]),
        (
            {"car": CAR.replace("engine", "my-engine"), "my-engine": ENGINE},
            "car.pyoil:1:",
            ["'my-engine' cannot be a module name", "rename"],
        ),
        (
            {"car": CAR.replace("engine", "my_engine"), "my-engine": ENGINE},
            "car.pyoil:1:",
            ["not found", "my-engine.pyoil' is there"],
        ),
        (
            {"car": CAR, "engine": "\nfrom fuel import Fuel\n" + ENGINE},
            "engine.pyoil:2:",
            ["fuel.pyoil", "imported by", "car.pyoil line 1"],
        ),
        (
            {"car": CAR, "engine": ENGINE.replace("pass", "x: Nothing")},
            "engine.pyoil:5:",
            ["undefined type 'Nothing'", "imported by", "car.pyoil line 1"],
        ),
        (
            {"car": SO + "e.Motor\n", "engine": ENGINE},
            "car.pyoil:6:",
            ["no name 'Motor'", "it has: Engine"],
        ),
        (
            {"car": SO + "so.Wheel\n", "engine": ENGINE},
            "car.pyoil:6:",
            ["'snakeoil' has no name 'Wheel'"],
        ),
        (
            {"car": CAR + "\n\nengine = Engine()\n", "engine": ENGINE},
            "car.pyoil:9:",
            ["'engine' is also the name of an imported module"],
        ),
        (
            {"car": CAR.replace("engine", "a.engine")},
            "car.pyoil:1:",
            ["'a.engine'", "not supported yet", "same folder"],
        ),
        (
            {"car": "import a.engine\n" + CAR, "engine": ENGINE},
            "car.pyoil:1:",
            ["'a.engine'", "not supported yet", "same folder"],
        ),
        (
            {"car": "import os.path as p\n" + CAR, "engine": ENGINE},
            "car.pyoil:1:",
            ["'os.path' is a module of Python", "needs the overlay"],
        ),
        (
            {"car": CAR.replace("engine", ".engine")},
            "car.pyoil:1:",
            ["'.engine'", "not supported yet", "`from <module> import <name>`"],
        ),
        (
            {"car": CAR.replace("import Engine", "import *"), "engine": ENGINE},
            "car.pyoil:1:",
            ["`from engine import *`", "not supported yet", "one by one"],
        ),
        (
            {"car": CAR.replace("import Engine", "import Engine as E")}
            | {"engine": ENGINE},
            "car.pyoil:1:",
            ["not supported yet", "write `from engine import Engine`"],
        ),
        (
            {
                "car": CAR,
                "engine": ENGINE.replace("import Part", "import Action").replace(
                    "(Part)", "(Action)"
                ),
            },
            "car.pyoil:1:",
            ["cannot be imported"],
        ),
    ],
)
def test_a_wrong_import_stops_and_writes_nothing(
    tmp_path: Path, files: dict[str, str], place: str, words: list[str]
) -> None:
    """FR-19, FR-23: file, line, reason and chain; no result.

    Example: `from engine import Motor`: "it has: Engine".
    """
    # Given a set with one fault / When the car is translated
    code, messages, results = translate(tmp_path, **files)
    # Then nothing is written, and the message has the place and the reason
    assert (code, results) == (1, [])
    assert place in messages
    for word in words:
        assert word in messages, messages


def test_a_file_in_another_folder_is_not_read(tmp_path: Path) -> None:
    """FR-17: a file in another folder is not found.

    Example: elsewhere/engine.pyoil is no valid Python, reading it would show.
    """
    # Given an engine only in another folder
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "engine.pyoil").write_text("class (:\n")
    # When the car is translated
    code, messages, results = translate(tmp_path, car=CAR)
    # Then it is not found, and its syntax error is not reported
    assert (code, results) == (1, [])
    assert "not found" in messages and "syntax" not in messages


def test_a_module_reached_twice_is_read_once(tmp_path: Path) -> None:
    """OQ-8: a file reached on two ways gives one result.

    Example: the diamond car -> gearbox -> engine, car -> engine.
    """
    # Given the diamond / When the car is translated
    gearbox = CAR.replace("Car", "Gearbox")
    car = "import gearbox\n" + CAR + "    box: gearbox.Gearbox\n"
    code, messages, results = translate(
        tmp_path, car=car, gearbox=gearbox, engine=ENGINE
    )
    # Then there is one result for each file
    assert (code, results) == (0, ["car.sysml", "engine.sysml", "gearbox.sysml"])
    assert messages.count("engine.sysml") == 1


def test_a_parameter_hides_a_module_name(tmp_path: Path) -> None:
    """A parameter with the name of a module is the parameter.

    Example: `lambda e: e.power` beside `import engine as e`.
    """
    # Given a constraint whose parameter has the name of the module
    engine = ENGINE.replace("Part\n", "Part, attribute\n", 1)
    engine = engine.replace("pass", "power: attribute[float]")
    car = (
        "import engine as e\nimport snakeoil as so\n\n\nclass Car(so.Part):\n"
        '    motor: e.Engine\n\n\n@so.requirement(id="R")\nclass Strong:\n'
        "    subject = Car\n    constraint = lambda e: e.motor.power > 1.0\n"
    )
    # When the car is translated / Then the path is that of the parameter
    code, messages, _ = translate(tmp_path, car=car, engine=engine)
    assert code == 0, messages
    assert "e.motor.power > 1.0" in (tmp_path / "out" / "car.sysml").read_text()


class Session:
    """A pilot that accepts everything and keeps the order it was given."""

    def run_set(self, paths: list[Path], tag: str) -> str:
        self.paths = [p.name for p in paths]
        return "".join(f"== /input/{p.name} -> ACCEPTED\n" for p in paths)


def test_the_set_is_checked_imported_files_first(tmp_path: Path) -> None:
    """FR-14: the pilot gets a file after those it imports.

    Example: engine.sysml before car.sysml.
    """
    # Given the results of the example pair, the car first
    results = copy_and_translate("singly", tmp_path / "a")
    files = [tmp_path / "a" / "out" / n for n in sorted(results)]
    assert [f.name for f in files] == ["car.sysml", "engine.sysml"]
    # When they are ordered and checked / Then the engine comes first
    assert [f.name for f in dependency_order(files)] == ["engine.sysml", "car.sysml"]
    session, out = Session(), io.StringIO()
    assert check_together(files, session, "T", out) == 0
    assert session.paths == ["engine.sysml", "car.sysml"]
