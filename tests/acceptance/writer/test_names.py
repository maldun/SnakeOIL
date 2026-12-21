"""Checks of name handling in the structure writer (REQ-SWR-013 to REQ-SWR-015).

Found by the slice 2 verification (F-5, F-6). The keyword list is data recorded
from the real pilot (tests/helpers/sysml_keywords.txt); it is provisional (VAL-004).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    PartDef,
    PortDecl,
    SignaturePort,
    StructureModel,
)
from snakeoil.writer import write_structure

KEYWORDS = [
    line
    for line in (Path(__file__).resolve().parents[2] / "helpers" / "sysml_keywords.txt")
    .read_text()
    .splitlines()
    if line and not line.startswith("#")
]


def write(model: StructureModel) -> tuple[str, Diagnostics]:
    diagnostics = Diagnostics()
    return write_structure(model, diagnostics), diagnostics


def with_member(name: str) -> StructureModel:
    return StructureModel(
        "m", [], [PartDef("A", 1, [AttributeDef(name, "int", None, 2)])]
    )


@pytest.mark.req("REQ-SWR-013")
@pytest.mark.parametrize("keyword", KEYWORDS)
def test_tc_swr_013_keywords_are_quoted(keyword: str) -> None:
    """TC-SWR-013: a member named like a SysML keyword is written in single quotes.

    Example: member `in` gives `attribute 'in' : Integer;`.
    """
    # Given a part with a member named like a SysML keyword
    # When it is written
    text, _ = write(with_member(keyword))

    # Then the member name is in single quotes
    assert f"        attribute '{keyword}' : Integer;" in text.splitlines()


@pytest.mark.req("REQ-SWR-013")
def test_tc_swr_016_odd_names_are_quoted_plain_names_are_not() -> None:
    """TC-SWR-016: non-ASCII, digit-first and plain names, and the package name.

    Example: `größe` gives `'größe'`, module `1model` gives package `'1model'`.
    """
    # Given members with a non-ASCII name and a plain name
    model = StructureModel(
        "m",
        [],
        [
            PartDef(
                "Größe",
                1,
                [
                    AttributeDef("größe", "int", None, 2),
                    AttributeDef("plain_x", "int", None, 3),
                ],
            )
        ],
    )

    # When it is written
    lines = write(model)[0].splitlines()

    # Then only the odd names are quoted
    assert "    part def 'Größe' {" in lines
    assert "        attribute 'größe' : Integer;" in lines
    assert "        attribute plain_x : Integer;" in lines

    # And package names from odd module names are quoted, a quote is escaped
    assert write(StructureModel("1model", [], []))[0].startswith("package '1model' {")
    assert write(StructureModel("my-model", [], []))[0].startswith(
        "package 'my-model' {"
    )
    assert write(StructureModel("it's", [], []))[0].startswith("package 'it\\'s' {")


@pytest.mark.req("REQ-SWR-014")
@pytest.mark.parametrize(
    ("python_name", "sysml_name"),
    [
        ("max_safe", "max_safe"),
        ("a__b", "a__b"),
        ("_x", "_x"),
        ("_", "_"),
        ("x_", "x_"),
        ("__x__", "__x__"),
        ("my_2nd", "my_2nd"),
        ("plain", "plain"),
        ("r1_1", "r1_1"),
        ("a1__2", "a1__2"),
        ("v1_2_3", "v1_2_3"),
        ("x1_y", "x1_y"),
        ("a_1", "a_1"),
    ],
)
def test_tc_swr_014_names_are_not_converted(python_name: str, sysml_name: str) -> None:
    """TC-SWR-014: a name with underscores is written as it is (A-57; the camel case rule is gone).

    Example: `a__b` stays `a__b`; `_` stays `_` (it used to become an empty name).
    """
    # Given a member with the Python name
    # When it is written
    text, _ = write(with_member(python_name))

    # Then the SysML name is the expected one
    assert f"        attribute {sysml_name} : Integer;" in text.splitlines()


def errors(model: StructureModel) -> list[str]:
    return [p.message for p in write(model)[1].problems if p.kind == "error"]


@pytest.mark.req("REQ-SWR-015")
def test_tc_swr_015_name_collisions_are_errors_naming_both() -> None:
    """TC-SWR-015: a name used twice is an error, not a silent duplicate.

    Example: `max_safe` twice in one part (A-57: `max_safe` and `maxSafe` are two names).
    """
    # Given members with one name twice
    members = PartDef(
        "A",
        1,
        [
            AttributeDef("max_safe", "int", None, 2),
            AttributeDef("max_safe", "int", None, 3),
        ],
    )
    ports = PartDef(
        "H", 1, [PortDecl("p_q", "in", "bool", 2), PortDecl("p_q", "in", "bool", 3)]
    )
    parameter = PartDef("H", 1, [SignaturePort("s", [("result", "float")], "float", 2)])
    definitions = StructureModel(
        "m",
        [],
        [
            PartDef("H_power_Port", 1, []),
            PartDef("H", 5, [PortDecl("power", "in", "bool", 6)]),
        ],
    )

    # When each is written
    found = {
        "members": errors(StructureModel("m", [], [members])),
        "ports": errors(StructureModel("m", [], [ports])),
        "parameter": errors(StructureModel("m", [], [parameter])),
        "definitions": errors(definitions),
    }

    # Then each reports exactly one error that names both names
    assert [len(v) for v in found.values()] == [1, 1, 1, 1]
    assert "max_safe" in found["members"][0]
    assert "p_q" in found["ports"][0]
    assert "result" in found["parameter"][0]
    assert "H_power_Port" in found["definitions"][0]
