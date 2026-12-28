"""The guide `docs/imports.md` says what the translator does (T-87)."""

import re
from pathlib import Path

import pytest

from tests.helpers.import_models import ROOT, translate_set

GUIDE = (ROOT / "docs" / "imports.md").read_text("utf-8")
ENGINE = (
    "from snakeoil import Part\n\n\nclass Engine(Part):\n    class Valve(Part): ...\n"
)
REST = "from snakeoil import Part\n\n\nclass Car(Part):\n    motor: Engine\n"
CAR = "from engine import Engine\n" + REST


def examples() -> dict[str, str]:
    """The model files of the guide, by name."""
    found = re.findall(
        r"^`(\w+)\.pyoil`:\n\n```python\n(.*?)```", GUIDE, re.MULTILINE | re.DOTALL
    )
    return dict(found)


def test_the_two_files_give_the_result_of_the_guide(tmp_path: Path) -> None:
    """The example translates, and the package shown is the start of the result.

    Example: `private import engine::Engine;`.
    """
    # Given the two files of the guide
    files = examples()
    assert sorted(files) == ["car", "engine"]

    # When the car is translated
    result = translate_set(tmp_path, files)

    # Then there is no message, and the result starts as the guide shows
    assert (result.code, result.problems) == (0, []), result.err
    ((shown),) = re.findall(
        r"^```\n(package car .*?)```", GUIDE, re.MULTILINE | re.DOTALL
    )
    assert result.results["car.sysml"].startswith(shown)


MISTAKES = {
    "'motor.pyoil' was not found": {"car": CAR.replace("engine", "motor")},
    "has no name 'Motor'": {"car": CAR.replace("import Engine", "import Motor")},
    "'Valve' stands inside": {"car": CAR.replace("import Engine", "import Valve")},
    "in a cycle": {"engine": "from car import Car\n" + ENGINE, "car": CAR},
    "'my-engine' cannot": {"car": CAR.replace("engine", "my-engine")},
    "comes from both": {"boats": ENGINE, "car": "from boats import Engine\n" + CAR},
    "'Engine' is already taken": {"car": CAR + "\n\nclass Engine(Part): ...\n"},
    "also the name of": {"car": CAR + "\n\nengine = Engine()\n"},
    "the id 'engine'": {
        "car": CAR.replace("import Part", "import Part, requirement")
        + '\n\n@requirement(id="engine")\ndef r(c: Car) -> bool:\n    return True\n'
    },
    "is in another file": {
        "boats": CAR.replace("Car", "Boat"),
        "car": "from boats import Boat\n"
        + REST.replace("import Part", "import Part, Ref")
        .replace("Car(Part)", "Car(Boat)")
        .replace("motor: Engine", "spare: Ref[Engine]"),
    },
}


@pytest.mark.parametrize("words", sorted(MISTAKES))
def test_the_messages_of_the_guide(tmp_path: Path, words: str) -> None:
    """Every message of the table is the one that the translator gives.

    Example: `'Engine' comes from both 'boats' and 'engine'`.
    """
    # Given the message in the table with these words, and a set with that mistake
    rows = re.findall(r"^\| [^|`]+ \| `([^|]+)` \|$", GUIDE, re.MULTILINE)
    assert len(rows) == len(MISTAKES)
    ((message),) = [row for row in rows if words in row]

    # When it is translated / Then the translator gives the message
    result = translate_set(tmp_path, {"engine": ENGINE} | MISTAKES[words])
    assert result.code == 1
    assert message in result.err.replace(f"{tmp_path}/", "")
