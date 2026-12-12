# SPDX-License-Identifier: LGPL-3.0-or-later
"""Findings F-A1 and F-A2 of verification-report-a26.md: one error each, and the
annotation rule of REQ-SRD-122 for entry and exit actions (TC-SRD-125, TC-SRD-127)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from snakeoil import Part, State, StateMachine, attribute, on_entry, on_exit, port\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)


def _errors(source: str) -> list[tuple[int, str]]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [(p.line, p.message) for p in diagnostics.problems if p.kind == "error"]


def _machine(action: str) -> str:
    return (
        HEADER
        + "class Flow(StateMachine):\n    subject = Lamp\n\n"
        + "    class Off(State):\n        initial = True\n\n"
        + "".join(
            "    " + line if line.strip() else line for line in action.splitlines(True)
        )
    )


@pytest.mark.req("REQ-SRD-120")
def test_method_type_parameters_give_one_error() -> None:
    """Example: `def p[T]` in a part is reported once."""
    # Given a part with a generic port method
    source = HEADER.replace(
        "level: attribute[int]\n",
        "level: attribute[int]\n\n    @port\n    def p[T](self, x: int) -> int: ...\n",
    )

    # When it is read
    errors = _errors(source)

    # Then one error names the method
    assert len(errors) == 1
    assert "'p' has type parameters" in errors[0][1]


@pytest.mark.req("REQ-SRD-120")
def test_class_and_method_type_parameters_give_two_errors() -> None:
    """Example: `class A[T]` with `def p[U]` gives one error for each."""
    # Given a generic part with a generic method
    source = "from snakeoil import Part, port\n\n\nclass A[T](Part):\n    @port\n    def p[U](self) -> int: ...\n"

    # When it is read
    errors = _errors(source)

    # Then there are exactly the two errors
    assert sorted(m for _, m in errors if "has type parameters" in m) == [
        "unsupported: 'A' has type parameters, which are not read",
        "unsupported: 'p' has type parameters, which are not read",
    ]
    assert len(errors) == 2


def test_top_level_function_is_not_read_and_stays_silent() -> None:
    """Example: `def helper[T]` outside a class gives nothing (REQ-SRD-027)."""
    # Given a generic function beside the model
    source = HEADER + "def helper[T](x: T) -> T:\n    return x\n"

    # When it is read
    errors = _errors(source)

    # Then there is no error
    assert errors == []


@pytest.mark.req("REQ-SRD-120")
@pytest.mark.parametrize("base", ["Attribute", "PortDef", "float"])
def test_repeated_base_gives_one_error(base: str) -> None:
    """Example: `class V(float, float)` is reported once."""
    # Given a class that names a base twice
    source = (
        f"from snakeoil import {base if base != 'float' else 'Part'}\n\n\n"
        f"class V({base}, {base}):\n    pass\n"
    )

    # When it is read
    errors = _errors(source)

    # Then one error says so
    assert len(errors) == 1
    assert "more than once" in errors[0][1]


@pytest.mark.req("REQ-SRD-120")
def test_repeated_part_base_of_a_class_with_a_subject_gives_one_error() -> None:
    """Example: `class V(Lamp, Lamp)` is reported once, not again as a member error."""
    # Given a requirement class that names a base twice
    source = HEADER + '@requirement(id="R")\nclass V(Lamp, Lamp):\n    subject = Lamp\n'

    # When it is read
    errors = _errors(source)

    # Then one error says so
    assert len(errors) == 1, errors
    assert "more than once" in errors[0][1]


@pytest.mark.req("REQ-SRD-125")
@pytest.mark.parametrize("mark", ["on_entry", "on_exit"])
@pytest.mark.parametrize(
    ("signature", "fragment"),
    [
        ("def e(l: int) -> None: ...", "must be annotated 'Lamp'"),
        ("def e(l: 'Lamp') -> None: ...", "must be annotated 'Lamp'"),
        ("def e(l: Lamp) -> int: ...", "must return None"),
    ],
)
def test_entry_and_exit_action_annotations_are_checked(
    mark: str, signature: str, fragment: str
) -> None:
    """Example: `def e(l: int) -> None` as an entry action is one error."""
    # Given a state with a wrongly annotated action
    source = _machine(f"    @{mark}\n    @staticmethod\n    {signature}\n")

    # When it is read
    errors = _errors(source)

    # Then one error names the action
    assert len(errors) == 1, errors
    assert fragment in errors[0][1]
    assert "'e'" in errors[0][1]


@pytest.mark.parametrize(
    "signature",
    [
        "def e(l: Lamp) -> None: ...",
        "def e(l): ...",
        "def e(l: Lamp): ...",
    ],
)
def test_plain_entry_action_forms_stay_accepted(signature: str) -> None:
    """Example: `def e(l)` without annotations is accepted."""
    # Given a state with a plain entry action
    source = _machine(f"    @on_entry\n    @staticmethod\n    {signature}\n")

    # When it is read
    errors = _errors(source)

    # Then there is no error
    assert errors == []
