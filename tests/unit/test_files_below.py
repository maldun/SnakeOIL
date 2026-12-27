# SPDX-License-Identifier: MPL-2.0
"""Names in a part of a file further down mean what that file says (F-16).

Each model has a second class of the same name nearer to the translated file, so a
look-up by name alone finds the wrong one.
"""

from pathlib import Path

import pytest

from tests.helpers.connect_models import translate

HEADER = "from snakeoil import Part, attribute, requirement\n\n\n"


def part(head: str, member: str = "pass") -> str:
    """One class with one member line."""
    return f"class {head}:\n    {member}\n\n\n"


def write(folder: Path, **files: str) -> None:
    """The files the translated model imports, each with the header."""
    for name, source in files.items():
        (folder / f"{name}.pyoil").write_text(HEADER + source)


USE = "class Box(Part):\n    a: Top = Top()\n    total: attribute[float] = a.x\n"


@pytest.mark.req("REQ-SRD-133")
def test_the_general_types_of_a_file_two_below_are_kept(tmp_path: Path) -> None:
    """`Mid(Base)` of `low` means the `Base` of `low`, also seen through `middle`.

    Example: the translated file has a `Base` of its own without `x`.
    """
    # Given `Top(Mid)` over `Mid(Base)` two files below, and another `Base` here
    write(
        tmp_path,
        low=part("Base(Part)", "x: attribute[float]") + part("Mid(Base)"),
        middle="from low import Mid\n\n\n" + part("Top(Mid)"),
    )
    source = HEADER + "from middle import Top\n\n\n" + part("Base(Part)") + USE

    # When translated
    result = translate(tmp_path, source)

    # Then `x` is found
    assert result.code == 0, result.err


@pytest.mark.req("REQ-SRD-133")
def test_an_own_part_goes_before_one_from_below(tmp_path: Path) -> None:
    """`Top(Base)` of `middle` means the `Base` of `middle`, not that of `low`.

    Example: `low` has a `Base` without `x`; `middle` imports another part of `low`.
    """
    # Given a `Base` in `middle` and one in `low`, which `middle` can reach
    write(
        tmp_path,
        low=part("Base(Part)") + part("Other(Part)"),
        middle="from low import Other\n\n\n"
        + part("Base(Part)", "x: attribute[float]")
        + part("Top(Base)"),
    )
    source = HEADER + "from middle import Top\n\n\n" + USE

    # When translated
    result = translate(tmp_path, source)

    # Then `x` is found
    assert result.code == 0, result.err


@pytest.mark.req("REQ-SYN-075")
def test_the_member_classes_of_a_file_two_below_are_kept(tmp_path: Path) -> None:
    """The class of `engine` is the `Engine` of `low`, also seen through `middle`.

    Example: the translated file has an `Engine` of its own without `speed`.
    """
    # Given `G` with an engine two files below, and another `Engine` here
    write(
        tmp_path,
        low=part("Engine(Part)", "speed: attribute[float]")
        + part("G(Part)", "engine: Engine = Engine()"),
        middle="from low import G\n\n\n" + part("H(G)"),
    )
    source = HEADER + "from middle import H\n\n\n" + part("Engine(Part)")
    source += part("A(H)") + (
        '@requirement(id="R1")\n'
        "def slow(a: A) -> bool:\n"
        '    """The engine is slow."""\n'
        "    assert a.engine.speed < 9.0\n"
        "    return True\n"
    )

    # When translated
    result = translate(tmp_path, source)

    # Then `speed` is found
    assert result.code == 0, result.err
