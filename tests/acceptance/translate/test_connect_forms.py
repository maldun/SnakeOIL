"""Checks of the connecting forms in the translation (G-CONNECT.VALUE, stage 1).

Expected lines are written from the SysML v2 forms, not copied from the writer
(TR-CON-002); lines and names are taken from the source of the check (TR-CON-001).
"""

import re
from pathlib import Path

import pytest

from tests.helpers.connect_models import (
    DRIVE,
    DRIVE_PARTS,
    HEADER,
    INNER,
    MEMBERS,
    MOTOR,
    PORT_P,
    SHOWN,
    SKILLS,
    clean,
    line_of,
    only_error,
    part_block,
)


@pytest.mark.req("REQ-SYN-065")
@pytest.mark.req("REQ-LIB-041")
def test_tc_con_001_a_bind_statement_is_one_binding(tmp_path: Path) -> None:
    """TC-CON-001: the drive translates without a message and binds the two speeds.

    Example: `bind(motor.speed, gearbox.input_speed)` in `Bound`.
    """
    # Given the drive
    # When it is translated
    text = clean(tmp_path, DRIVE)

    # Then Bound holds exactly one binding, of the two speeds
    bindings = [s for s in part_block(text, "Bound") if s.strip().startswith("bind ")]
    assert bindings == ["        bind motor.speed = gearbox.input_speed;"]


@pytest.mark.req("REQ-SYN-066")
def test_tc_con_002_a_value_declared_from_a_value(tmp_path: Path) -> None:
    """TC-CON-002: `shown_speed` is an attribute that equals `motor.speed`.

    Example: `shown_speed: attribute[float] = motor.speed`.
    """
    # Given the drive and Shown
    # When it is translated
    text = clean(tmp_path, SHOWN)

    # Then the attribute has that value
    assert "        attribute shown_speed : Real = motor.speed;" in part_block(
        text, "Shown"
    )


@pytest.mark.req("REQ-SYN-068")
def test_tc_con_004_an_end_named_by_the_class(tmp_path: Path) -> None:
    """TC-CON-004: `Motor.speed` with one `motor: Motor` names `motor`.

    Example: a motor without a value, `bind(Motor.speed, gearbox.input_speed)`.
    """
    # Given the drive with a motor without a value, the end named by the class
    source = (
        HEADER
        + DRIVE_PARTS
        + "class Bound(Part):\n    motor: Motor\n    gearbox: Gearbox = Gearbox()\n"
        + "    bind(Motor.speed, gearbox.input_speed)\n"
    )

    # When it is translated
    text = clean(tmp_path, source)

    # Then the binding names the member
    assert "        bind motor.speed = gearbox.input_speed;" in part_block(
        text, "Bound"
    )


@pytest.mark.req("REQ-SYN-069")
def test_tc_con_005_an_own_port_is_an_end_of_bind(tmp_path: Path) -> None:
    """TC-CON-005: `bind(reader, inner.pipe)` is written; `connect` and own values fail.

    Example: `bind(reader, inner.pipe)` gives `bind reader = inner.pipe;`.
    """
    head = HEADER + PORT_P + MOTOR + INNER + "class Box(Part):\n"
    ports = "    reader: Conjugate[P] = P()\n    inner: Inner = Inner()\n"

    # Given Box with its own port, and it is translated
    good = clean(tmp_path / "good", head + ports + "    bind(reader, inner.pipe)\n")

    # Then the port is handed on
    assert "        bind reader = inner.pipe;" in part_block(good, "Box")

    # Given the variant with connect
    linked = head + ports + "    link = connect(reader, inner.pipe)\n"

    # When it is translated / Then one error naming the own port
    message = only_error(tmp_path / "connect", linked, line_of(linked, "link ="))
    assert "reader" in message

    # Given the variant with an own attribute as an end
    own = (
        head
        + "    own_speed: attribute[float]\n    motor: Motor = Motor()\n"
        + "    bind(own_speed, motor.speed)\n"
    )

    # When it is translated / Then one error naming it
    message = only_error(tmp_path / "own", own, line_of(own, "    bind("))
    assert "own_speed" in message


@pytest.mark.req("REQ-SYN-070")
def test_tc_con_006_a_value_on_a_part_member_changes_nothing(tmp_path: Path) -> None:
    """TC-CON-006: `motor: Motor = Motor()` gives the same text as `motor: Motor`.

    Example: two models with no connection (TR-CON-006: byte for byte).
    """
    # Given two models that differ only in the value
    base = HEADER + MOTOR + "class Drive(Part):\n    motor: Motor"

    # When both are translated, without a message
    with_value = clean(tmp_path / "a", base + " = Motor()\n")
    without = clean(tmp_path / "b", base + "\n")

    # Then the results are the same and hold the member
    assert with_value.encode() == without.encode()
    assert "        part motor : Motor;" in without.splitlines()


@pytest.mark.req("REQ-SYN-071")
@pytest.mark.parametrize(
    ("kind", "usage"), [("Conjugate[P]", "~P"), ("P", "P")], ids=["conjugated", "plain"]
)
def test_tc_con_007_a_value_on_an_own_port_changes_nothing(
    tmp_path: Path, kind: str, usage: str
) -> None:
    """TC-CON-007: a port with the value `P()` gives the same text as without it.

    Example: `reader: Conjugate[P] = P()` and `reader: Conjugate[P]`.
    """
    # Given two models that differ only in the value
    base = HEADER + PORT_P + f"class Box(Part):\n    reader: {kind}"

    # When both are translated, without a message
    with_value = clean(tmp_path / "a", base + " = P()\n")
    without = clean(tmp_path / "b", base + "\n")

    # Then the results are the same and hold the member
    assert with_value.encode() == without.encode()
    assert f"        port reader : {usage};" in without.splitlines()


@pytest.mark.req("REQ-SYN-072")
def test_tc_con_008_connect_through_a_part_member(tmp_path: Path) -> None:
    """TC-CON-008: `connect(ExploreSkill.out_code, verifier.reader)` joins one of two.

    Example: `verifier` and `second` are both a VerificationSkill.
    """
    # Given the reused part used twice
    # When it is translated
    text = clean(tmp_path, SKILLS)

    # Then the one interface goes to verifier and none to second
    interfaces = [s.strip() for s in text.splitlines() if "interface " in s]
    assert interfaces == [
        "interface check connect ExploreSkill.out_code to verifier.reader;"
    ]
    assert "second." not in text


@pytest.mark.req("REQ-STR-044")
@pytest.mark.req("REQ-SRD-131")
@pytest.mark.req("REQ-SWR-068")
def test_tc_con_011_bindings_stand_in_source_order(tmp_path: Path) -> None:
    """TC-CON-011: `part def Bound` holds both binds as written, in source order.

    Example: `bind motor.speed = gearbox.input_speed;` then `bind reader = inner.pipe;`.
    """
    # Given the drive with a second bind of two ports after the first
    source = (
        HEADER
        + PORT_P
        + DRIVE_PARTS
        + "class Inner(Part):\n    pipe: P\n\n\n"
        + "class Bound(Part):\n"
        + MEMBERS
        + "    reader: P = P()\n    inner: Inner = Inner()\n"
        + "    bind(motor.speed, gearbox.input_speed)\n"
        + "    bind(reader, inner.pipe)\n"
    )

    # When it is translated
    text = clean(tmp_path, source)

    # Then the whole definition is as written from the language
    assert part_block(text, "Bound") == [
        "    part def Bound {",
        "        part motor : Motor;",
        "        part gearbox : Gearbox;",
        "        port reader : P;",
        "        part inner : Inner;",
        "        bind motor.speed = gearbox.input_speed;",
        "        bind reader = inner.pipe;",
        "    }",
    ]


@pytest.mark.req("REQ-STR-045")
@pytest.mark.req("REQ-SRD-132")
@pytest.mark.req("REQ-SWR-069")
def test_tc_con_012_a_bound_attribute_is_an_attribute_usage(tmp_path: Path) -> None:
    """TC-CON-012: `part def Shown` holds the attribute with its value.

    Example: `attribute shown_speed : Real = motor.speed;`.
    """
    # Given the model of TC-CON-002
    # When it is translated
    text = clean(tmp_path, SHOWN)

    # Then the whole definition is as written from the language
    assert part_block(text, "Shown") == [
        "    part def Shown {",
        "        part motor : Motor;",
        "        attribute shown_speed : Real = motor.speed;",
        "    }",
    ]


@pytest.mark.req("REQ-STR-046")
def test_tc_con_013_an_end_given_by_class_is_written_by_the_member(
    tmp_path: Path,
) -> None:
    """TC-CON-013: the result names the members; a nested part keeps its name.

    Example: `VerificationSkill.reader` is written `verifier.reader`.
    """
    # Given each end named by the class, each class held by one member
    source = (
        HEADER
        + PORT_P
        + DRIVE_PARTS
        + "class VerificationSkill(Part):\n    reader: Conjugate[P]\n\n\n"
        + "class Workflow(Part):\n"
        + MEMBERS
        + "    verifier: VerificationSkill = VerificationSkill()\n"
        + "    bind(Motor.speed, Gearbox.input_speed)\n"
        + "    shown_speed: attribute[float] = Motor.speed\n\n"
        + "    class ExploreSkill(Part):\n        out_code: P\n\n"
        + "    check = connect(ExploreSkill.out_code, VerificationSkill.reader)\n"
    )

    # When it is translated
    lines = part_block(clean(tmp_path, source), "Workflow")

    # Then the members are named
    expected = [
        "        bind motor.speed = gearbox.input_speed;",
        "        attribute shown_speed : Real = motor.speed;",
        "        interface check connect ExploreSkill.out_code to verifier.reader;",
    ]
    assert [s for s in lines if s in expected] == expected
    assert not [
        s for s in lines if re.search(r"(Motor|Gearbox|VerificationSkill)\.", s)
    ]
