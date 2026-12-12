# SPDX-License-Identifier: LGPL-3.0-or-later
"""Findings V-1 and V-3 of verification-report-a26-a27.md: exact problems (count, line and
name) for TC-SRD-127 to 130 and TC-RQR-037, and one error for a repeated base of a part."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from snakeoil import (\n"
    "    Part, State, StateMachine, attribute, on_entry, on_exit, requirement, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = "class Flow(StateMachine):\n    subject = Lamp\n\n"
OFF = "    class Off(State):\n        initial = True\n"


def _errors(source: str) -> list[tuple[int, str, str]]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [
        (p.line, p.name, p.message) for p in diagnostics.problems if p.kind == "error"
    ]


def _line_of(source: str, text: str) -> int:
    lines = source.splitlines()
    return max(i for i, line in enumerate(lines, 1) if text in line)


def _action(signature: str, mark: str = "on_entry") -> str:
    method = f"\n        @{mark}\n        @staticmethod\n        {signature}\n"
    return HEADER + MACHINE + OFF + method


def _guard(signature: str) -> str:
    method = f"\n    @transition(Off, Off)\n    @staticmethod\n    {signature}\n        return True\n"
    return HEADER + MACHINE + OFF + method


def _constraint(signature: str) -> str:
    head = '@requirement(id="R")\nclass Low:\n    subject = Lamp\n\n    @staticmethod\n'
    return HEADER + head + f"    {signature}\n        return True\n"


@pytest.mark.req("REQ-SRD-120")
def test_repeated_base_of_a_part_used_as_a_subject_gives_one_error() -> None:
    """Example: `V(Lamp, Lamp)` as a subject is not also reported as an undefined type."""
    # Given a part class with a repeated base that a requirement uses as its subject
    source = (
        HEADER
        + "class V(Lamp, Lamp):\n    pass\n\n\n"
        + '@requirement(id="R")\nclass Low:\n    subject = V\n'
        + "    constraint = lambda v: True\n"
    )

    # When it is read
    errors = _errors(source)

    # Then the repeated base is the only error
    assert errors == [
        (_line_of(source, "class V("), "V", "'V' names a base class more than once")
    ]


@pytest.mark.req("REQ-SRD-122")
@pytest.mark.parametrize(
    ("body", "at", "message"),
    [
        (
            "        initial = True\n        initial = False\n",
            "initial = False",
            "'initial' is set more than once in the state 'Off'",
        ),
        (
            "        initial: int = True\n",
            "initial: int",
            "'initial' in the state 'Off' may only be annotated bool",
        ),
    ],
)
def test_initial_errors_name_the_state(body: str, at: str, message: str) -> None:
    """Example: a second `initial` gives one error at its line that names `Off`."""
    # Given a state with a repeated or mis-annotated `initial`
    source = HEADER + MACHINE + "    class Off(State):\n" + body

    # When it is read
    errors = _errors(source)

    # Then exactly one error at that line
    assert [(line, text) for line, _, text in errors] == [
        (_line_of(source, at), message)
    ]


@pytest.mark.req("REQ-SRD-123")
@pytest.mark.parametrize("second", ["subject = Lamp", "subject: Lamp"])
def test_second_subject_names_the_machine(second: str) -> None:
    """Example: two `subject` lines give one error that names `Flow`."""
    # Given a machine with a second subject
    source = (
        HEADER
        + "class Flow(StateMachine):\n    subject = Lamp\n"
        + f"    {second}\n\n"
        + OFF
    )

    # When it is read
    errors = _errors(source)

    # Then exactly one error, at the line of the machine
    assert errors == [
        (
            _line_of(source, "class Flow("),
            "Flow",
            "state machine 'Flow' has several subjects",
        )
    ]


@pytest.mark.req("REQ-SRD-124")
@pytest.mark.parametrize(
    ("mark", "call"), [("on_entry", "on_entry(1)"), ("on_exit", "on_exit(x=2)")]
)
def test_mark_arguments_name_the_method(mark: str, call: str) -> None:
    """Example: `@on_entry(1)` gives one error that names the method `e`."""
    # Given an entry or exit mark with an argument
    source = _action("def e(l: Lamp) -> None: ...", call)

    # When it is read
    errors = _errors(source)

    # Then exactly one error at the line of the mark
    assert errors == [
        (_line_of(source, f"@{call}"), "e", f"'@{mark}' takes no arguments ('e')")
    ]


@pytest.mark.req("REQ-SRD-125")
@pytest.mark.parametrize(
    ("signature", "fragment"),
    [
        ("def e(l, *a) -> None: ...", "needs exactly one parameter"),
        ("def e(a, /, b) -> None: ...", "needs exactly one parameter"),
        ("def e(l=1, /) -> None: ...", "needs exactly one parameter"),
        ("def e(l) -> 'None': ...", "must return None"),
    ],
)
def test_further_action_signatures_give_one_error(
    signature: str, fragment: str
) -> None:
    """Example: `def e(l, *a)` is one error at its line that names `e`."""
    # Given an action with a wrong signature
    source = _action(signature)

    # When it is read
    errors = _errors(source)

    # Then exactly one error, at the line of the method
    assert [(line, name) for line, name, _ in errors] == [
        (_line_of(source, "def e("), "e")
    ]
    assert fragment in errors[0][2]


@pytest.mark.req("REQ-SRD-125")
def test_guard_with_a_positional_only_parameter_before_the_subject() -> None:
    """Example: `def go(a, /, lamp)` is one error that names `go`."""
    # Given a guard with a positional-only parameter beside a plain one
    source = _guard("def go(a, /, lamp) -> bool:")

    # When it is read
    errors = _errors(source)

    # Then exactly one error at the line of the guard (the wording is finding V-5)
    assert [(line, name) for line, name, _ in errors] == [
        (_line_of(source, "def go("), "go")
    ]


@pytest.mark.req("REQ-RQR-035")
@pytest.mark.parametrize(
    ("signature", "name", "fragment"),
    [
        (
            "def constraint(lamp: Lamp = None) -> bool:",
            "constraint",
            "a parameter with a default",
        ),
        (
            "def constraint(lamp: Lamp) -> int:",
            "constraint",
            "the return annotation is not bool",
        ),
        (
            "def constraint(lamp: Lamp) -> None:",
            "constraint",
            "the return annotation is not bool",
        ),
        (
            "def constraint(lamp: int) -> bool:",
            "lamp",
            "needs the type annotation 'Lamp'",
        ),
        (
            "def constraint(lamp) -> bool:",
            "lamp",
            "needs the type annotation 'Lamp'",
        ),
    ],
)
def test_constraint_form_errors_give_one_error(
    signature: str, name: str, fragment: str
) -> None:
    """Example: `def constraint(lamp: Lamp) -> None` is one error at its line."""
    # Given a constraint method with a wrong form
    source = _constraint(signature)

    # When it is read
    errors = _errors(source)

    # Then exactly one error at the line of the method
    assert [(line, shown) for line, shown, _ in errors] == [
        (_line_of(source, "def constraint("), name)
    ]
    assert fragment in errors[0][2]


@pytest.mark.parametrize(
    "parameters",
    [
        "",
        "a: Lamp, b: Lamp",
        "lamp: Lamp, *a",
        "lamp: Lamp, **k",
        "lamp: Lamp, *, k",
        "a, /, lamp: Lamp",
    ],
)
def test_constraint_parameter_list_errors_give_one_error(parameters: str) -> None:
    """Example: `def constraint(lamp: Lamp, *a)` is one error (no requirement yet, V-5)."""
    # Given a constraint method that does not take exactly the subject
    source = _constraint(f"def constraint({parameters}) -> bool:")

    # When it is read
    errors = _errors(source)

    # Then exactly one error at the line of the method
    assert [(line, name) for line, name, _ in errors] == [
        (_line_of(source, "def constraint("), "constraint")
    ]
