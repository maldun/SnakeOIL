# SPDX-License-Identifier: MPL-2.0
"""`connect` checks the port definitions and directions of its two ends (A-86)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Action, Conjugate, Out, Param, Part, Port, PortDef, connect, flow,\n"
    ")\n\n\n"
)
P = "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
Q = "class Q(PortDef):\n    signal: Port[Out, float]\n\n\n"


def translate(folder: Path, files: dict[str, str]) -> tuple[int, list[str], str]:
    """Exit code, problems and written text for `main.pyoil` of the files."""
    for name, source in files.items():
        (folder / f"{name}.pyoil").write_text(HEADER + source)
    out, err = folder / "out.sysml", io.StringIO()
    call = [str(folder / "main.pyoil"), "-o", str(out)]
    code = main(call, stdout=io.StringIO(), stderr=err)
    said = err.getvalue().splitlines()
    found = [x for x in said if ": error: " in x or ": warning: " in x]
    return code, found, out.read_text() if out.is_file() else ""


def box(first: str, second: str, statement: str) -> str:
    """`Box` with the members `left` and `right`, whose port `socket` is given."""
    return (
        f"class Left(Part):\n    socket: {first}\n\n\n"
        f"class Right(Part):\n    socket: {second}\n\n\n"
        "class Box(Part):\n    left: Left = Left()\n    right: Right = Right()\n"
        f"    {statement}\n"
    )


@pytest.mark.req("REQ-SRD-025")
@pytest.mark.parametrize("port", ["P", "Conjugate[P]"], ids=["plain", "conjugated"])
@pytest.mark.parametrize(
    "second", ["left.socket", "Left.socket"], ids=["by name", "by class"]
)
def test_the_same_port_twice_is_only_the_old_warning(
    tmp_path: Path, port: str, second: str
) -> None:
    """A port connected to itself is not reported as two ports of one direction.

    Example: `connect(left.socket, left.socket)`.
    """
    # Given one port named twice
    statement = f"link = connect(left.socket, {second})"
    source = P + box(port, "P", statement)

    # When it is translated
    code, lines, text = translate(tmp_path, {"main": source})

    # Then only the warning about the same port, and the interface is written
    assert code == 0
    (line,) = lines
    assert "both ends of 'link' are the same port" in line
    assert "interface link connect left.socket to left.socket;" in text


@pytest.mark.req("REQ-DGN-044")
@pytest.mark.parametrize("other", ["P", "Conjugate[P]"], ids=["same", "opposite"])
def test_definitions_of_the_same_name_in_two_files_are_two_definitions(
    tmp_path: Path, other: str
) -> None:
    """Each file defines its own `P`; the warning names the modules.

    Example: `connect(a.link, b.link)` with `P` of `left` and `P` of `right`.
    """
    # Given two files with a port definition `P` each
    part = P + "class {}(Part):\n    link: {}\n"
    files = {
        "left": part.format("A", "P"),
        "right": part.format("B", other),
        "main": "from left import A\nfrom right import B\n\n\n"
        "class Both(Part):\n    a: A = A()\n    b: B = B()\n"
        "    both = connect(a.link, b.link)\n",
    }

    # When connected
    code, lines, text = translate(tmp_path, files)

    # Then one warning that names both ends and both modules
    assert code == 0
    (line,) = lines
    assert ": warning: " in line
    for named in ("'a.link'", "'b.link'", "module 'left'", "module 'right'"):
        assert named in line
    assert "interface both connect a.link to b.link;" in text


@pytest.mark.req("REQ-DGN-043")
def test_one_definition_of_another_file_is_the_same_definition(tmp_path: Path) -> None:
    """A definition imported by two files is one definition.

    Example: `P` of `base`, written `P` in one file and `base.P` in another.
    """
    # Given two parts with a port of the one `P`, both not conjugated
    files = {
        "base": P,
        "left": "from base import P\n\n\nclass A(Part):\n    link: P\n",
        "right": "import base as b\n\n\nclass B(Part):\n    link: b.P\n",
        "main": "from left import A\nfrom right import B\n\n\n"
        "class Both(Part):\n    a: A = A()\n    b: B = B()\n"
        "    both = connect(a.link, b.link)\n",
    }

    # When connected
    code, lines, text = translate(tmp_path, files)

    # Then one error and no output
    assert code == 1
    (line,) = lines
    assert ": error: " in line
    assert "Conjugate[" in line
    assert text == ""


@pytest.mark.req("REQ-DGN-043")
@pytest.mark.parametrize(
    ("port", "conjugation"),
    [("P", "neither"), ("Conjugate[P]", "both")],
    ids=["plain", "conjugated"],
)
def test_an_inherited_port_is_checked(
    tmp_path: Path, port: str, conjugation: str
) -> None:
    """The port of a general class is an end like a declared one.

    Example: `connect(left.socket, right.socket)` with `Right(Left)`.
    """
    # Given two members whose port is declared in one general class
    source = P + (
        f"class Left(Part):\n    socket: {port}\n\n\n"
        "class Right(Left):\n    pass\n\n\n"
        "class Box(Part):\n    left: Left = Left()\n    right: Right = Right()\n"
        "    link = connect(left.socket, right.socket)\n"
    )

    # When connected
    code, lines, _ = translate(tmp_path, {"main": source})

    # Then one error that says the direction and what to write
    assert code == 1
    (line,) = lines
    assert f"{conjugation} conjugated" in line
    assert "exactly one of the two needs Conjugate[P]" in line


ACTIONS = (
    "class Press(Action):\n"
    "    class Send(Action):\n        value: Param[Out, float]\n\n"
    "    class Take(Action):\n        value: Param[Out, float]\n\n"
    "    value_flow = flow(Send.value, Take.value)\n\n\n"
    "press = Press()\n\n\n"
)
PERFORMED = "link = connect(left.socket, right.socket, perform=press.value_flow)"


@pytest.mark.req("REQ-DGN-043")
def test_an_interface_with_perform_needs_opposite_directions(tmp_path: Path) -> None:
    """`perform=` does not change what the ends must be.

    Example: `connect(a.p, b.p, perform=press.value_flow)` with two ports `P`.
    """
    # Given two plain ports of `P` / When connected with a perform
    source = P + ACTIONS + box("P", "P", PERFORMED)
    code, lines, text = translate(tmp_path, {"main": source})

    # Then one error and no output
    assert (code, text) == (1, "")
    (line,) = lines
    assert ": error: " in line


@pytest.mark.req("REQ-DGN-044")
def test_an_interface_with_perform_warns_about_the_definitions(tmp_path: Path) -> None:
    """The warning leaves the perform in the interface.

    Example: `connect(a.p, b.q, perform=press.value_flow)`.
    """
    # Given ports of `P` and `Q` / When connected with a perform
    source = P + Q + ACTIONS + box("P", "Conjugate[Q]", PERFORMED)
    code, lines, text = translate(tmp_path, {"main": source})

    # Then one warning, and the interface keeps its perform
    assert code == 0
    (line,) = lines
    assert (
        "connect joins 'left.socket' of the port definition 'P' and "
        "'right.socket' of the different definition 'Q'" in line
    )
    assert "interface link connect left.socket to right.socket {" in text
    assert "perform press.value_flow" in text


@pytest.mark.req("REQ-DGN-043")
def test_ends_named_by_their_class_are_shown_as_written(tmp_path: Path) -> None:
    """The message repeats the ends of the model.

    Example: `connect(Left.socket, Right.socket)`.
    """
    # Given two plain ports named by class / When connected
    source = P + box("P", "P", "link = connect(Left.socket, Right.socket)")
    code, lines, _ = translate(tmp_path, {"main": source})

    # Then the error names them as written
    assert code == 1
    (line,) = lines
    assert "'Left.socket'" in line
    assert "'Right.socket'" in line


SEVERAL_LINES = "link = connect(\n        left.socket,\n        right.socket,\n    )"


@pytest.mark.req("REQ-DGN-043")
@pytest.mark.req("REQ-DGN-044")
@pytest.mark.parametrize(
    ("second", "kind"), [("P", "error"), ("Q", "warning")], ids=["error", "warning"]
)
def test_a_problem_of_a_connect_is_at_the_line_of_the_statement(
    tmp_path: Path, second: str, kind: str
) -> None:
    """Not at the line of an end, if the call has several lines.

    Example: `connect(` in one line, each end in a line of its own.
    """
    # Given a `connect` written over several lines
    source = P + Q + box("P", second, SEVERAL_LINES)
    lines = (HEADER + source).splitlines()
    wanted = lines.index("    link = connect(") + 1

    # When it is translated
    _, said, _ = translate(tmp_path, {"main": source})

    # Then the problem is placed where the statement starts
    (line,) = said
    assert f"main.pyoil:{wanted}:5: {kind}: " in line
