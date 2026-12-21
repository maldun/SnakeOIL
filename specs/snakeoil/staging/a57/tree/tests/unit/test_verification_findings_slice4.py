"""Regression tests for the slice 4 verification findings F-1, F-2, F-3, F-7 and F-8.

Written first and seen red; each names the finding it covers.
"""

import re

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_requirements, read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import Attribute, Conjugate, In, Out, Part, Port, PortDef, "
    "connect, port, requirement\n\n\n"
)


def translate(body: str) -> tuple[str, list[Problem]]:
    """Read and write a model; the text is empty if the reader found an error."""
    diagnostics = Diagnostics()
    source = HEADER + body
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    text = "" if diagnostics.has_errors else write_structure(model, diagnostics)
    return text, diagnostics.problems


def summary(problems: list[Problem]) -> list[tuple[str, str, int]]:
    return [(p.kind, p.name, p.line) for p in problems]


@pytest.mark.req("REQ-SWR-008")
def test_f1_ports_declared_in_a_nested_part_get_their_port_definitions() -> None:
    """F-1: every `port x : T;` of the text has a `port def T`, also in a nested part.

    Example: `Port[In, bool]` and a `@port` function inside the nested part A.
    """
    # Given a nested part with a declarative port and a signature port
    body = (
        "class Ctx(Part):\n"
        "    class A(Part):\n"
        "        r: Port[In, bool]\n"
        "        @port\n"
        "        def sig(self, x: int) -> int:\n"
        "            raise NotImplementedError\n"
    )

    # When it is translated
    text, problems = translate(body)

    # Then no problem is reported and each used port type is defined
    assert problems == []
    used = set(re.findall(r"port \w+ : ~?(\w+);", text))
    defined = set(re.findall(r"port def (\w+) \{", text))
    assert len(used) == 2
    assert used <= defined


@pytest.mark.req("REQ-SWR-015")
def test_f2_colliding_features_of_a_port_definition_are_an_error() -> None:
    """F-2: two features of a port definition with the same SysML name are an error.

    Example: `my_x` at line 5 and `myX` at line 6 of the model.
    """
    # Given a port definition with two features that become myX
    body = (
        "class Pp(PortDef):\n    my_x: Port[Out, float]\n    my_x: Port[Out, float]\n"
    )

    # When it is translated
    _, problems = translate(body)

    # Then one error names both features
    (problem,) = problems
    assert (problem.kind, problem.line) == ("error", 6)
    assert "Pp.my_x" in problem.message and "my_x" in problem.message


@pytest.mark.req("REQ-SWR-012")
def test_f3_a_reserved_name_in_a_nested_part_gives_a_warning() -> None:
    """F-3: the reserved-name warning also covers the members of nested parts.

    Example: `start` in the nested part at line 6.
    """
    # Given a nested part with a member named start
    body = "class Con(Part):\n    class Inner(Part):\n        start: Port[In, float]\n"

    # When it is translated
    _, problems = translate(body)

    # Then one warning names it at its line
    assert summary(problems) == [("warning", "start", 6)]


@pytest.mark.req("REQ-SRD-024")
def test_f7a_a_connect_with_a_tuple_target_is_an_error() -> None:
    """F-7a: `a, b = connect(...)` is not silently dropped.

    Example: the statement at line 15.
    """
    # Given a part whose connect result is unpacked
    body = (
        "class P(PortDef):\n    x: Port[Out, float]\n\n\n"
        "class Con(Part):\n"
        "    class A(Part):\n        p: P\n\n"
        "    class B(Part):\n        p: Conjugate[P]\n\n"
        "    a, b = connect(A.p, B.p)\n"
    )

    # When it is read
    _, problems = translate(body)

    # Then one error is reported at the statement
    assert [(p.kind, p.line) for p in problems] == [("error", 15)]


@pytest.mark.req("REQ-SRD-024")
def test_f7b_a_dotted_connect_gets_a_hint() -> None:
    """F-7b: `snakeoil.connect(...)` says to use `connect(...)`.

    Example: the statement at line 15.
    """
    # Given a connect written as an attribute of the module
    body = (
        "import snakeoil\n\n\n"
        "class P(PortDef):\n    x: Port[Out, float]\n\n\n"
        "class Con(Part):\n"
        "    class A(Part):\n        p: P\n\n"
        "    c = snakeoil.connect(A.p, A.p)\n"
    )

    # When it is read
    _, problems = translate(body)

    # Then the message names connect
    (problem,) = problems
    assert problem.kind == "error"
    assert "connect" in problem.message
    assert "annotation" not in problem.message


@pytest.mark.req("REQ-SRD-023")
def test_f7c_class_keywords_of_a_nested_part_are_an_error() -> None:
    """F-7c: `class E(Part, metaclass=type)` is not a plain nested part.

    Example: the nested class at line 5.
    """
    # Given a nested class with a keyword in its header
    body = "class Con(Part):\n    class E(Part, metaclass=type): ...\n"

    # When it is read
    _, problems = translate(body)

    # Then one error names E at its line
    assert summary(problems) == [("error", "E", 5)]


@pytest.mark.req("REQ-RQR-001")
def test_f7d_a_requirement_class_in_a_part_gets_one_error() -> None:
    """F-7d: a nested requirement class gets only the 'top level' error.

    Example: the class R at line 6.
    """
    # Given a requirement class nested in a part
    body = (
        "class Con(Part):\n"
        '    @requirement(id="R1")\n'
        "    class R:\n        subject = Con\n"
    )

    # When it is read
    _, problems = translate(body)

    # Then exactly one error is reported, about the top level
    (problem,) = problems
    assert "top level" in problem.message


@pytest.mark.req("REQ-SRD-028")
def test_f7e_a_default_on_a_port_definition_feature_is_an_error() -> None:
    """F-7e: a default value of a port definition feature is not silently ignored.

    Example: `a` at line 5.
    """
    # Given a port definition feature with a default
    body = "class Pp(PortDef):\n    a: Port[Out, float] = 1.0\n"

    # When it is read
    _, problems = translate(body)

    # Then one error names a
    assert summary(problems) == [("error", "a", 5)]


@pytest.mark.req("REQ-SWR-015")
def test_f8_two_interfaces_of_one_name_are_told_apart() -> None:
    """F-8: the collision message of two interfaces says they are interfaces.

    Example: `ab` twice in Con.
    """
    # Given a part with two interfaces of the same name
    body = (
        "class P(PortDef):\n    x: Port[Out, float]\n\n\n"
        "class Con(Part):\n"
        "    class A(Part):\n        p: P\n\n"
        "    ab = connect(A.p, A.p)\n"
        "    ab = connect(A.p, A.p)\n"
    )

    # When it is translated
    _, problems = translate(body)

    # Then the message says interface
    (problem,) = [p for p in problems if p.kind == "error"]
    assert "interface" in problem.message
