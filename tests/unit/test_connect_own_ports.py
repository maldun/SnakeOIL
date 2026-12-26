# SPDX-License-Identifier: MPL-2.0
"""An own port as an end of `bind` (T-68)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, In, Out, Part, Port, PortDef, attribute, bind, port, usage,\n"
    ")\n\n\n"
)
PORTS = (
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Inner(Part):\n    pipe: P\n\n\n"
)


def translate(folder: Path, source: str) -> tuple[int, str, str]:
    """Exit code, standard error and output of the translation of the source."""
    model = folder / "model.pyoil"
    model.write_text(source)
    output = folder / "model.sysml"
    err = io.StringIO()
    code = main([str(model), "-o", str(output)], stdout=io.StringIO(), stderr=err)
    text = output.read_text("utf-8") if output.exists() else ""
    return code, err.getvalue(), text


def own_port(declaration: str) -> str:
    """A box with the own port `reader` bound to the port of a part inside."""
    return (
        HEADER
        + PORTS
        + "class Box(Part):\n"
        + declaration
        + "    inner: Inner = Inner()\n"
        + "    bind(reader, inner.pipe)\n"
    )


def test_a_typed_own_port_is_an_end(tmp_path: Path) -> None:
    """An own port typed by a port definition is written by its name (REQ-SYN-069).

    Example: `bind(reader, inner.pipe)`.
    """
    # Given a box with an own port / When it is translated
    code, err, text = translate(tmp_path, own_port("    reader: P = P()\n"))

    # Then the end is the plain name
    assert (code, err) == (0, "")
    assert "        bind reader = inner.pipe;" in text.splitlines()


@pytest.mark.parametrize(
    "declaration",
    [
        "    reader: Port[Out, float]\n",
        "    @port\n    def reader(self, value: float) -> None: ...\n",
    ],
    ids=["declarative", "signature"],
)
def test_an_own_direct_port_is_no_end(tmp_path: Path, declaration: str) -> None:
    """A port without a definition is refused (REQ-DGN-042, A-84).

    Example: `bind(reader, inner.pipe)` with `reader: Port[Out, float]`.
    """
    # Given a box with an own direct port / When it is translated
    code, err, _ = translate(tmp_path, own_port(declaration))

    # Then one error that says what to write
    assert code == 1
    (line,) = err.splitlines()
    assert "PortDef" in line


def test_a_port_name_that_needs_quotes_is_quoted(tmp_path: Path) -> None:
    """An own port is quoted like any other end (REQ-SWR-068).

    Example: a port named `flow`, a SysML keyword.
    """
    # Given an own port with a reserved name
    source = (
        HEADER
        + PORTS
        + "class Box(Part):\n    flow: P = P()\n    inner: Inner = Inner()\n"
        + "    bind(flow, inner.pipe)\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then the name is quoted
    assert (code, err) == (0, "")
    assert "        bind 'flow' = inner.pipe;" in text.splitlines()


@pytest.mark.parametrize(
    "members",
    [
        "    inner: Inner = Inner()\n    bind(reader, inner.pipe)\n    reader: P\n",
        "    inner: Inner = Inner()\n    bind(inner, inner.pipe)\n",
    ],
    ids=["declared after", "a part member"],
)
def test_only_a_port_member_declared_before_is_an_own_end(
    tmp_path: Path, members: str
) -> None:
    """A later port and a part member are no own ends (REQ-SYN-067, 069).

    Example: `bind(inner, inner.pipe)`.
    """
    # Given a name that is no own port at that place
    source = HEADER + PORTS + "class Box(Part):\n" + members

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then one error
    assert code == 1
    assert len([line for line in err.splitlines() if ": error: " in line]) == 1


def test_the_own_port_of_a_usage_context_is_an_end(tmp_path: Path) -> None:
    """In a `@usage` context the ports declared in it are own ports.

    Example: `bind(reader, inner.pipe)` in `bench`.
    """
    # Given a usage context with its own port
    source = (
        HEADER
        + PORTS
        + "@usage\nclass bench(Part):\n    reader: P = P()\n    inner: Inner = Inner()\n"
        + "    bind(reader, inner.pipe)\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then the binding is written
    assert (code, err) == (0, "")
    assert "bind reader = inner.pipe;" in text
