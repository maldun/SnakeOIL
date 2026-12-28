# SPDX-License-Identifier: MPL-2.0
"""Finding M-1 of verification-report-g-mvp-3.md: a default of a parameter of a `@port`
method and the value of a member typed by a port definition were dropped silently."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, In, Interface, Out, Part, Port, PortDef, connect, port,\n"
    ")\n\n\n"
    "class P(PortDef):\n    x: Port[Out, int]\n\n\n"
)


def _errors(source: str) -> list[tuple[int, str, str]]:
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)
    return [
        (p.line, p.name, p.message) for p in diagnostics.problems if p.kind == "error"
    ]


def _line_of(source: str, text: str) -> int:
    return next(i for i, line in enumerate(source.splitlines(), 1) if text in line)


@pytest.mark.req("REQ-DGN-003")
@pytest.mark.parametrize(
    ("member", "name"),
    [
        ("a: P = 5", "a"),
        ("a: P = P(1)", "a"),  # the plain P() is a value since REQ-SYN-071
        ("b: Conjugate[P] = 5", "b"),
        ("b: Conjugate[P] = ...", "b"),
    ],
)
def test_the_value_of_a_port_usage_is_an_error(member: str, name: str) -> None:
    """Given a member typed by a port definition that has a value,
    When the model is read,
    Then there is one error naming the member.

    Example:
        a: P = 5
    """
    # Given a part with that member
    source = HEADER + f"class Box(Part):\n    {member}\n"
    # When it is read, then exactly one error names the member
    message = f"unsupported default value of '{name}'"
    assert _errors(source) == [(_line_of(source, member), name, message)]


@pytest.mark.req("REQ-DGN-003")
@pytest.mark.parametrize(
    ("parameters", "names"),
    [
        ("self, x: int = 5", ["x"]),
        ("self, x: int, y: int = 5", ["y"]),
        ("self, x: int = 1, y: int = 2", ["x", "y"]),
        ("self=None, x: int = 1", ["self", "x"]),
    ],
)
def test_the_default_of_a_port_method_parameter_is_an_error(
    parameters: str, names: list[str]
) -> None:
    """Given a `@port` method with parameter defaults,
    When the model is read,
    Then there is one error per default, naming the parameter and the port.

    Example:
        def f(self, x: int = 5)
    """
    # Given a part with that method
    source = HEADER + (
        f"class Box(Part):\n    @port\n    def f({parameters}) -> int:\n        ...\n"
    )
    line = _line_of(source, "def f(")
    # When it is read, then each default is reported once
    assert _errors(source) == [
        (line, n, f"unsupported default value of '{n}' of the port 'f'") for n in names
    ]


@pytest.mark.req("REQ-DGN-003")
def test_a_port_with_a_value_is_still_there_for_connect() -> None:
    """Given a connect to a port usage that has a value,
    When the model is read,
    Then the value is the only error.

    Example:
        connect(a.p, b.q)
    """
    # Given two nested parts, one port with a value, and their connection
    source = HEADER + (
        "class Box(Part):\n"
        "    class a(Part):\n        p: P = 5\n\n"
        "    class b(Part):\n        q: Conjugate[P]\n\n"
        "    link = connect(a.p, b.q)\n"
    )
    # When it is read
    errors = _errors(source)
    # Then nothing follows from the reported value
    assert [name for _, name, _ in errors] == ["p"], errors
