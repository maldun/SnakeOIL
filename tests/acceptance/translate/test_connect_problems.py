"""Checks of the faults of the connecting forms (G-CONNECT.VALUE, stage 1).

Every fault is in a model of its own whose corrected form translates without a message;
the fault gives exactly the listed problem at the line counted in the source, exit code 1
and no output file (TR-CON-007). The type verdicts come from REQ-DGN-035 and 036
(TR-CON-008).
"""

import re
from pathlib import Path

import pytest

from tests.helpers.connect_models import (
    DRIVE_PARTS,
    HEADER,
    INNER,
    MEMBERS,
    MOTOR,
    PORT_P,
    clean,
    line_of,
    only_error,
    problems,
    translate,
)


def check_fault(
    tmp_path: Path, good: str, bad: str, snippet: str, *expected: str
) -> str:
    """The good model is silent; the bad one has one error at the line of the snippet."""
    clean(tmp_path / "good", good)
    message = only_error(tmp_path / "bad", bad, line_of(bad, snippet))
    for text in expected:
        assert text in message
    return message


def bound(statement: str, members: str = MEMBERS) -> str:
    return (
        HEADER + DRIVE_PARTS + "class Bound(Part):\n" + members + f"    {statement}\n"
    )


GOOD_BIND = "bind(motor.speed, gearbox.input_speed)"


DECLARED = "shown: attribute[float] = motor.speed"


@pytest.mark.req("REQ-DGN-031")
@pytest.mark.parametrize(
    ("good", "bad", "name"),
    [
        (GOOD_BIND, "bind(motor.sped, gearbox.input_speed)", "motor.sped"),
        (GOOD_BIND, "bind(engine.speed, gearbox.input_speed)", "engine.speed"),
        (GOOD_BIND, "bind(exhaust, gearbox.input_speed)", "exhaust"),
        (DECLARED, "shown: attribute[float] = motor.sped", "motor.sped"),
    ],
    ids=["value", "member", "own port", "declared value"],
)
def test_tc_con_014_an_end_that_does_not_exist(
    tmp_path: Path, good: str, bad: str, name: str
) -> None:
    """TC-CON-014: an unknown end stops the run and is named.

    Example: `bind(motor.sped, gearbox.input_speed)`.
    """
    # Given the drive with one unknown end / When it is translated
    # Then one error naming the end at its line
    check_fault(tmp_path, bound(good), bound(bad), bad, name)


@pytest.mark.req("REQ-DGN-032")
def test_tc_con_015_a_class_held_by_two_members(tmp_path: Path) -> None:
    """TC-CON-015: `Motor.speed` with two motors names both members.

    Example: `left` and `right`.
    """
    members = (
        "    left: Motor = Motor()\n    right: Motor = Motor()\n"
        "    gearbox: Gearbox = Gearbox()\n"
    )
    statement = "bind(Motor.speed, gearbox.input_speed)"

    # Given two motors / When the end is named by the class
    message = check_fault(
        tmp_path,
        bound("bind(left.speed, gearbox.input_speed)", members),
        bound(statement, members),
        statement,
    )

    # Then the error names both members
    assert re.search(r"\bleft\b", message)
    assert re.search(r"\bright\b", message)


SINK = "class Sink(PortDef):\n    signal: Port[Out, float]\n\n\n"


@pytest.mark.req("REQ-DGN-033")
@pytest.mark.parametrize(
    "use",
    ["bind(motor.speed, gearbox.input_speed)", "shown: attribute[float] = motor.speed"],
    ids=["bind", "declared value"],
)
def test_tc_con_016_a_part_member_without_a_value(tmp_path: Path, use: str) -> None:
    """TC-CON-016: the message shows the value to add.

    Example: `motor: Motor = Motor()`.
    """
    members = "    motor: Motor\n    gearbox: Gearbox = Gearbox()\n"

    # Given a motor without a value / When a connection names it
    # Then one error at the use that shows the value
    check_fault(
        tmp_path, bound(use), bound(use, members), use, "motor: Motor = Motor()"
    )


@pytest.mark.req("REQ-DGN-033")
def test_tc_con_016_connect_names_a_member_without_a_value(tmp_path: Path) -> None:
    """TC-CON-016: `connect` to a member without a value is the same error.

    Example: `verifier: Skill` without a value and `connect(..., verifier.reader)`.
    """
    head = (
        HEADER
        + PORT_P
        + "class Skill(Part):\n    reader: Conjugate[P]\n\n\n"
        + "class Workflow(Part):\n"
    )
    tail = (
        "\n    class Explore(Part):\n        out_code: P\n\n"
        "    check = connect(Explore.out_code, verifier.reader)\n"
    )
    good = head + "    verifier: Skill = Skill()\n" + tail

    # Given a member without a value / When connect names it
    # Then one error at that line that shows the value
    check_fault(
        tmp_path,
        good,
        head + "    verifier: Skill\n" + tail,
        "check = connect",
        "verifier: Skill = Skill()",
    )


@pytest.mark.req("REQ-DGN-034")
def test_tc_con_017_an_own_port_without_a_value(tmp_path: Path) -> None:
    """TC-CON-017: the message shows `reader: Conjugate[P] = P()`.

    Example: `bind(reader, inner.pipe)` with `reader: Conjugate[P]`.
    """
    head = HEADER + PORT_P + INNER + "class Box(Part):\n"
    tail = "    inner: Inner = Inner()\n    bind(reader, inner.pipe)\n"

    # Given an own port without a value / When bind names it
    # Then one error that shows the value
    check_fault(
        tmp_path,
        head + "    reader: Conjugate[P] = P()\n" + tail,
        head + "    reader: Conjugate[P]\n" + tail,
        "    bind(",
        "reader: Conjugate[P] = P()",
    )


UNITS = (
    'class Speed(float):\n    """A speed."""\n\n\n'
    'class Mass(float):\n    """A mass."""\n\n\n'
)


def typed(left: str, right: str, statement: str) -> str:
    """Two parts with one value each, of the types `left` and `right`."""
    return (
        HEADER
        + UNITS
        + f"class A(Part):\n    value: attribute[{left}]\n\n\n"
        + f"class B(Part):\n    value: attribute[{right}]\n\n\n"
        + "class Both(Part):\n    a: A = A()\n    b: B = B()\n"
        + f"    {statement}\n"
    )


BIND = "bind(a.value, b.value)"
DECLARE = "total: attribute[{}] = a.value"


@pytest.mark.req("REQ-DGN-035")
@pytest.mark.parametrize(
    ("source_type", "target_type", "statement"),
    [
        ("str", "float", BIND),
        ("str", "float", DECLARE.format("float")),
        ("Speed", "Mass", BIND),
        ("Speed", "Mass", DECLARE.format("Mass")),
        ("float", "int", DECLARE.format("int")),
    ],
    ids=[
        "bind str float",
        "str into float",
        "bind units",
        "unit into unit",
        "float int",
    ],
)
def test_tc_con_018_types_that_do_not_fit(
    tmp_path: Path, source_type: str, target_type: str, statement: str
) -> None:
    """TC-CON-018: unrelated types and `float` into `int` name both types.

    Example: `bind` of a `str` with a `float`.
    """
    # Given two types that do not fit; the good form has the source type twice
    good_statement = statement.replace(f"[{target_type}]", f"[{source_type}]")
    bad = typed(source_type, target_type, statement)

    # When it is translated / Then one error naming both types
    message = check_fault(
        tmp_path,
        typed(source_type, source_type, good_statement),
        bad,
        f"    {statement}",
    )
    assert re.search(rf"\b{source_type}\b", message)
    assert re.search(rf"\b{target_type}\b", message)


@pytest.mark.req("REQ-DGN-035")
@pytest.mark.parametrize(
    ("source_type", "target_type", "statement"),
    [
        ("int", "float", BIND),
        ("Speed", "float", BIND),
        ("int", "float", DECLARE.format("float")),
    ],
    ids=["bind int float", "bind unit base", "int into float"],
)
def test_tc_con_018_types_that_fit(
    tmp_path: Path, source_type: str, target_type: str, statement: str
) -> None:
    """TC-CON-018: a type fits the type it specializes; no message.

    Example: an `int` value declared into a `float` attribute.
    """
    # Given types that fit / When it is translated / Then no message
    clean(tmp_path, typed(source_type, target_type, statement))


def ports(first: str, second: str, statement: str = "bind(reader, inner.pipe)") -> str:
    """`Box` with the own port `reader: first` and `inner.pipe: second`."""
    value = re.sub(r"Conjugate\[(\w+)\]", r"\1", first)
    return (
        HEADER
        + PORT_P
        + "class Q(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + MOTOR
        + f"class Inner(Part):\n    pipe: {second}\n\n\n"
        + "class Box(Part):\n"
        + f"    reader: {first} = {value}()\n"
        + "    inner: Inner = Inner()\n    motor: Motor = Motor()\n"
        + f"    {statement}\n"
    )


@pytest.mark.req("REQ-DGN-036")
def test_tc_con_019_unrelated_port_definitions(tmp_path: Path) -> None:
    """TC-CON-019: ports of `P` and `Q` cannot be bound.

    Example: both have one `Port[Out, float]`.
    """
    # Given ports of two definitions / When bound / Then both are named
    message = check_fault(tmp_path, ports("P", "P"), ports("P", "Q"), "    bind(")

    assert re.search(r"\bP\b", message)
    assert re.search(r"\bQ\b", message)


@pytest.mark.req("REQ-DGN-037")
@pytest.mark.parametrize(
    ("first", "second"),
    [("Conjugate[P]", "P"), ("P", "Conjugate[P]")],
    ids=["own conjugated", "inner conjugated"],
)
def test_tc_con_020_opposite_directions(
    tmp_path: Path, first: str, second: str
) -> None:
    """TC-CON-020: only one conjugated port of the two is an error naming both.

    Example: `reader: Conjugate[P]` bound to `inner.pipe: P`.
    """
    # Given ports of opposite direction / When bound / Then both are named
    check_fault(
        tmp_path,
        ports(first, first),
        ports(first, second),
        "    bind(",
        "reader",
        "inner.pipe",
    )


@pytest.mark.req("REQ-DGN-038")
@pytest.mark.parametrize(
    "statement",
    ["bind(motor.speed, inner.pipe)", "bind(inner.pipe, motor.speed)"],
    ids=["value first", "port first"],
)
def test_tc_con_021_a_value_bound_to_a_port(tmp_path: Path, statement: str) -> None:
    """TC-CON-021: a value and a port cannot be bound.

    Example: `bind(motor.speed, inner.pipe)`.
    """
    # Given a value and a port / When bound / Then both ends are named
    check_fault(
        tmp_path,
        ports("P", "P"),
        ports("P", "P", statement),
        statement,
        "motor.speed",
        "inner.pipe",
    )


@pytest.mark.req("REQ-DGN-039")
@pytest.mark.parametrize(
    "statement",
    [
        "x = bind(motor.speed, gearbox.input_speed)",
        "bind(motor.speed)",
        "bind(motor.speed, gearbox.input_speed, motor.speed)",
    ],
    ids=["assigned", "one end", "three ends"],
)
def test_tc_con_022_a_malformed_bind(tmp_path: Path, statement: str) -> None:
    """TC-CON-022: the error names the statement and its line.

    Example: `bind(motor.speed)`.
    """
    # Given a malformed bind / When translated / Then one error naming bind
    check_fault(tmp_path, bound(GOOD_BIND), bound(statement), statement, "bind")


@pytest.mark.req("REQ-DGN-039")
def test_tc_con_022_a_bind_at_the_top_level(tmp_path: Path) -> None:
    """TC-CON-022: `bind` outside a part class is an error.

    Example: `bind(Motor.speed, Gearbox.input_speed)` after the classes.
    """
    top = "bind(Motor.speed, Gearbox.input_speed)"

    # Given a bind at the top level / When translated / Then one error naming bind
    check_fault(
        tmp_path, bound(GOOD_BIND), bound(GOOD_BIND) + f"\n\n{top}\n", top, "bind"
    )


MARKS = (
    HEADER.replace("connect,", "connect, redefines, subsets, Many,")
    + MOTOR
    + "class Gearbox(Part): ...\n\n\n"
    + "class Base(Part):\n    motor: Motor\n\n\n"
    + "class Derived(Base):\n"
    + "    motors: Many[Motor]\n"
    + '    main: Motor = subsets("motors")\n'
    + "    own: Motor = redefines(Base.motor)\n"
)


def member_model(member: str) -> str:
    return (
        HEADER
        + PORT_P
        + "class Q(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + MOTOR
        + "class Gearbox(Part): ...\n\n\n"
        + f"class Drive(Part):\n    {member}\n"
    )


@pytest.mark.req("REQ-DGN-040")
@pytest.mark.parametrize(
    ("good", "bad", "name"),
    [
        ("motor: Motor = Motor()", "motor: Motor = Gearbox()", "motor"),
        ("motor: Motor = Motor()", "motor: Motor = Motor(x=Gearbox())", "motor"),
        ("p: P = P()", "p: P = Q()", "p"),
    ],
    ids=["other class", "arguments", "other port definition"],
)
def test_tc_con_023_a_wrong_value_of_a_member(
    tmp_path: Path, good: str, bad: str, name: str
) -> None:
    """TC-CON-023: the error names the member; the marks stay valid.

    Example: `motor: Motor = Gearbox()`.
    """
    # Given a wrong value of a member / When translated / Then one error naming it
    message = check_fault(tmp_path, member_model(good), member_model(bad), bad)
    assert re.search(rf"\b{name}\b", message)

    # And subsets and redefines as values stay without an error
    marked = translate(tmp_path / "marks", MARKS)
    assert (marked.code, marked.err) == (0, "")


@pytest.mark.req("REQ-SRD-134")
def test_tc_con_024_a_binding_of_an_end_with_itself(tmp_path: Path) -> None:
    """TC-CON-024: one warning, exit code 0, and the binding is written.

    Example: `bind(motor.speed, motor.speed)`.
    """
    # Given a bind of one end with itself
    statement = "bind(motor.speed, motor.speed)"
    source = bound(statement)

    # When it is translated
    result = translate(tmp_path, source)

    # Then exactly one warning naming the end, and the binding in the result
    assert result.code == 0, result.err
    ((line, kind, message),) = problems(result.err)
    assert (line, kind) == (line_of(source, statement), "warning")
    assert "motor.speed" in message
    assert result.text is not None
    assert "        bind motor.speed = motor.speed;" in result.text.splitlines()


def own_end(member: str) -> str:
    """`Box` with the own port `own`, declared by `member`, bound to `inner.pipe`."""
    return (
        HEADER.replace("connect,", "connect, port,")
        + PORT_P
        + INNER
        + "class Box(Part):\n"
        + member
        + "    inner: Inner = Inner()\n    bind(own, inner.pipe)\n"
    )


@pytest.mark.req("REQ-DGN-042")
@pytest.mark.parametrize(
    "member",
    [
        "    own: Port[In, float]\n",
        "    @port\n    def own(self, value: float) -> None: ...\n",
    ],
    ids=["written with Port", "port mark"],
)
def test_tc_con_026_an_own_port_without_a_definition(
    tmp_path: Path, member: str
) -> None:
    """TC-CON-026: the error names the port and says to type it by a `PortDef`.

    Example: `bind(own, inner.pipe)` with `own: Port[In, float]`.
    """
    # Given an own port without a port definition; the good form types it by `P`
    good = own_end("    own: Conjugate[P] = P()\n")

    # When it is translated / Then one error at the line of bind
    message = check_fault(tmp_path, good, own_end(member), "    bind(")

    # And it names the port and what to write
    assert re.search(r"\bown\b", message)
    assert re.search(r"\bPortDef\b", message)


def direct_ports(statement: str) -> str:
    """`Box` with the members `a` and `b` of the class `A`, which has direct ports."""
    return (
        HEADER
        + "class A(Part):\n"
        + "    r: Port[In, float]\n"
        + "    q: Port[In, float]\n"
        + "    s: Port[Out, str]\n\n\n"
        + "class Box(Part):\n    a: A = A()\n    b: A = A()\n"
        + f"    {statement}\n"
    )


SAME_PORT = "bind(a.r, b.r)"


@pytest.mark.req("REQ-DGN-036")
def test_tc_con_027_the_same_direct_port_of_two_members(tmp_path: Path) -> None:
    """TC-CON-027: the same direct port of the same class can be bound.

    Example: `bind(a.r, b.r)`.
    """
    # Given two members of one class / When the same port is bound
    # Then no message
    clean(tmp_path, direct_ports(SAME_PORT))


@pytest.mark.req("REQ-DGN-036")
@pytest.mark.parametrize(
    "other", ["b.q", "b.s"], ids=["same direction and type", "other direction and type"]
)
def test_tc_con_027_two_different_direct_ports(tmp_path: Path, other: str) -> None:
    """TC-CON-027: two different direct ports cannot be bound.

    Example: `bind(a.r, b.q)`.
    """
    statement = f"bind(a.r, {other})"

    # Given two ports with definitions of their own / When they are bound
    # Then one error naming both ends
    check_fault(
        tmp_path,
        direct_ports(SAME_PORT),
        direct_ports(statement),
        statement,
        "a.r",
        other,
    )


CONNECT = "link = connect(left.socket, right.socket)"


def connected(left: str, right: str) -> str:
    """`Box` connecting `left.socket: left` with `right.socket: right`.

    Both `P` and `Q` are port definitions with one `Port[Out, float]`.
    """
    return (
        HEADER
        + PORT_P
        + "class Q(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + f"class Left(Part):\n    socket: {left}\n\n\n"
        + f"class Right(Part):\n    socket: {right}\n\n\n"
        + "class Box(Part):\n    left: Left = Left()\n    right: Right = Right()\n"
        + f"    {CONNECT}\n"
    )


@pytest.mark.req("REQ-DGN-043")
@pytest.mark.parametrize(
    "port", ["P", "Conjugate[P]"], ids=["neither conjugated", "both conjugated"]
)
def test_tc_con_028_two_ports_of_the_same_direction(tmp_path: Path, port: str) -> None:
    """TC-CON-028: two ports of one definition and one direction are not connected.

    Example: `connect(left.socket, right.socket)` with two ports `P`.
    """
    # Given two ports of the definition `P`, both or none conjugated; the good form
    # has one of each
    # When it is translated
    # Then exit code 1, no output, and one error at that line naming both ends
    check_fault(
        tmp_path,
        connected("P", "Conjugate[P]"),
        connected(port, port),
        CONNECT,
        "left.socket",
        "right.socket",
    )


@pytest.mark.req("REQ-DGN-043")
def test_tc_con_028_one_conjugated_port(tmp_path: Path) -> None:
    """TC-CON-028: a port and a conjugated port of one definition are connected.

    Example: `connect(left.socket, right.socket)` with `P` and `Conjugate[P]`.
    """
    # Given two ports of the definition `P`, exactly one of them conjugated
    # When it is translated
    # Then exit code 0 and no message
    clean(tmp_path, connected("P", "Conjugate[P]"))


@pytest.mark.req("REQ-DGN-044")
@pytest.mark.parametrize(
    "other", ["Q", "Conjugate[Q]"], ids=["not conjugated", "conjugated"]
)
def test_tc_con_029_ports_of_different_definitions(tmp_path: Path, other: str) -> None:
    """TC-CON-029: ports of two definitions are connected with one warning.

    Example: `connect(left.socket, right.socket)` with `P` and `Q`.
    """
    # Given a port of the definition `P` and a port of the definition `Q`
    source = connected("P", other)

    # When it is translated
    result = translate(tmp_path, source)

    # Then exit code 0, the interface, and one warning at that line naming both
    # ends, `P` and `Q`
    assert result.code == 0, result.err
    ((line, kind, message),) = problems(result.err)
    assert (line, kind) == (line_of(source, CONNECT), "warning")
    assert "left.socket" in message
    assert "right.socket" in message
    assert re.search(r"\bP\b", message)
    assert re.search(r"\bQ\b", message)
    assert result.text is not None
    joined = re.findall(r"interface \w+ connect (\S+) to (\S+?);", result.text)
    assert joined == [("left.socket", "right.socket")]


CONNECT_X = "link = connect(a.x, b.r)"


def two_general_classes(order: str) -> str:
    """`A(order)` with `x` an attribute in `K` and a port in `L`; `Box` connects it."""
    return (
        HEADER
        + PORT_P
        + "class K(Part):\n    x: attribute[float]\n\n\n"
        + "class L(Part):\n    x: P\n\n\n"
        + f"class A({order}): ...\n\n\n"
        + "class B(Part):\n    r: Conjugate[P]\n\n\n"
        + "class Box(Part):\n    a: A = A()\n    b: B = B()\n"
        + f"    {CONNECT_X}\n"
    )


@pytest.mark.req("REQ-SRD-133")
def test_tc_con_030_the_inherited_member_python_finds(tmp_path: Path) -> None:
    """TC-CON-030: of two inherited `x` the end is the one that Python finds.

    Example: `connect(a.x, b.r)`; `class A(K, L)` finds the attribute of `K`,
    `class A(L, K)` the port of `L`.
    """
    # Given `K` with an attribute `x`, `L` with a port `x`, and a `connect` of `a.x`
    # with a fitting port; one model with `class A(K, L)`, one with `class A(L, K)`
    attribute_first = two_general_classes("K, L")
    port_first = two_general_classes("L, K")

    # When each is translated
    refused = translate(tmp_path / "attribute", attribute_first)
    accepted = translate(tmp_path / "port", port_first)

    # Then the first ends with exit code 1, writes no output, and reports an error at
    # the line of the `connect` naming `a.x`
    assert refused.code == 1, refused.err
    assert refused.text is None
    ((line, message),) = [
        (line, message)
        for line, kind, message in problems(refused.err)
        if kind == "error"
    ]
    assert line == line_of(attribute_first, CONNECT_X), message
    assert re.search(r"\ba\.x\b", message), message

    # And the second ends with exit code 0, holds the interface, and reports only
    # the warning of REQ-DGN-045
    assert accepted.code == 0, accepted.err
    assert accepted.text is not None
    joined = re.findall(r"interface \w+ connect (\S+) to (\S+?);", accepted.text)
    assert joined == [("a.x", "b.r")]
    ((line, kind, message),) = problems(accepted.err)
    assert (line, kind) == (line_of(port_first, "class A(L, K)"), "warning")
    for name in ("A", "x", "K", "L"):
        assert re.search(rf"\b{name}\b", message), message
