"""Checks of the language library for slice 7 (N-1, stage 1): structure forms."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
EXAMPLES = [
    ROOT / "examples" / f"corpus_{name}.pyoil"
    for name in ("parts", "generalization", "subsetting", "redefinition")
]


def run_tool(*argv: str) -> subprocess.CompletedProcess[str]:
    """Run a tool of the locked version from the repository root."""
    return subprocess.run(
        [sys.executable, "-m", *argv],
        cwd=ROOT,
        env={**os.environ},
        check=False,
        capture_output=True,
        text=True,
    )


@pytest.mark.req("REQ-LIB-025")
def test_tc_lib_025_ref_and_many_are_valid_annotations() -> None:
    """TC-LIB-025: Ref and Many can annotate part members, with zero, one or two bounds.

    Example: `Many[Cylinder, Literal[4], Literal[6]]`.
    """
    # Given the library
    from typing import Literal

    from snakeoil import Many, Ref

    # When a class uses the annotations
    class Person: ...

    class Wheel: ...

    class Cylinder: ...

    class Vehicle:
        driver: Ref[Person]
        wheels: Many[Wheel]
        four: Many[Wheel, Literal[4]]
        cyl: Many[Cylinder, Literal[4], Literal[6]]

    # Then the class exists and keeps the annotations
    assert set(Vehicle.__annotations__) == {"driver", "wheels", "four", "cyl"}


@pytest.mark.req("REQ-LIB-026")
def test_tc_lib_026_abstract_returns_its_class() -> None:
    """TC-LIB-026: the decorator abstract returns the same class.

    Example: `@abstract class Vehicle(Part)`.
    """
    # Given the library
    from snakeoil import Part, abstract

    # When a part class is decorated
    class Vehicle(Part): ...

    decorated = abstract(Vehicle)

    # Then it is the same class and still a part
    assert decorated is Vehicle
    assert issubclass(decorated, Part)


@pytest.mark.req("REQ-LIB-027")
def test_tc_lib_027_subsets_and_redefines_can_mark_members() -> None:
    """TC-LIB-027: subsets("name") and redefines(Class.member) are values of a member.

    Example: `eng: Engine = subsets("parts")`.
    """
    # Given the library
    from snakeoil import Many, Part, redefines, subsets

    # When classes use both markers as values
    class Engine(Part): ...

    class Vehicle(Part):
        parts: Many[Part]
        eng: Engine = subsets("parts")

    class Truck(Vehicle):
        big: Engine = redefines(Vehicle.eng)

    # Then the module runs; the markers are callable names of the library
    assert issubclass(Truck, Vehicle)


@pytest.mark.req("REQ-LIB-028")
def test_tc_lib_028_the_structure_forms_pass_the_strict_type_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-028: Ref, Many, abstract, subsets and a narrower redefinition pass strict mypy and ruff.

    Example: `small_eng: SmallEngine = redefines(Vehicle.eng)` with SmallEngine below Engine.
    """
    # Given a model that uses every form
    source = (
        "from typing import Literal\n\n"
        "from snakeoil import Many, Part, Ref, abstract, redefines, subsets\n\n\n"
        "class Person(Part): ...\n\n\n"
        "class Engine(Part): ...\n\n\n"
        "class SmallEngine(Engine): ...\n\n\n"
        "class Wheel(Part): ...\n\n\n"
        "@abstract\n"
        "class Vehicle(Part):\n"
        "    driver: Ref[Person]\n"
        "    parts: Many[Part]\n"
        "    eng: Engine = subsets('parts')\n"
        "    wheels: Many[Wheel, Literal[4]] = subsets('parts')\n\n\n"
        "class Small(Vehicle):\n"
        "    small_eng: SmallEngine = redefines(Vehicle.eng)\n\n\n"
        "class Both(Small, Vehicle): ...\n"
    )
    target = tmp_path / "forms.py"
    target.write_text(source)

    # When strict mypy and ruff run on it
    typed = run_tool("mypy", "--strict", str(target))
    styled = run_tool(
        "ruff", "check", "--config", str(ROOT / "pyproject.toml"), str(target)
    )

    # Then both report no findings
    assert typed.returncode == 0, typed.stdout
    assert styled.returncode == 0, styled.stdout


@pytest.mark.req("REQ-LIB-029")
@pytest.mark.parametrize("example", EXAMPLES, ids=[e.stem for e in EXAMPLES])
def test_tc_lib_029_the_corpus_examples_pass_the_checks(
    example: Path, tmp_path: Path
) -> None:
    """TC-LIB-029: each corpus structure example, copied to a .py file, passes mypy and ruff.

    Example: `examples/corpus_subsetting.pyoil` (OC-2, FR-1).
    """
    # Given the example copied to a .py file
    copy = tmp_path / f"{example.stem}.py"
    shutil.copy(example, copy)

    # When the strict type checker and the style checker run on the copy
    typed = run_tool("mypy", "--strict", str(copy))
    styled = run_tool(
        "ruff", "check", "--config", str(ROOT / "pyproject.toml"), str(copy)
    )

    # Then both report no findings
    assert typed.returncode == 0, typed.stdout
    assert styled.returncode == 0, styled.stdout
