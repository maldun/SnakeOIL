# SPDX-License-Identifier: LGPL-3.0-or-later
"""Findings F-A2, F-A4 (b), (d) and F-A5 of verification-report-a26.md: exact errors
(line and name) for the signature rules of REQ-SRD-122 and the cases that mutants survived."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\n"
    "from snakeoil import (\n"
    "    Part, Port, State, StateMachine, attribute, on_entry, on_exit, port,\n"
    "    requirement, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = "class Flow(StateMachine):\n    subject = Lamp\n\n    class Off(State):\n        initial = True\n"


def _errors(source: str) -> list[tuple[int, str]]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [(p.line, p.message) for p in diagnostics.problems if p.kind == "error"]


def _line_of(source: str, text: str) -> int:
    return next(i for i, line in enumerate(source.splitlines(), 1) if text in line)


@pytest.mark.req("REQ-SRD-125")
@pytest.mark.parametrize("mark", ["on_entry", "on_exit"])
@pytest.mark.parametrize(
    "signature",
    [
        "def e(*a) -> None: ...",
        "def e(l, **k) -> None: ...",
        "def e(l, *, k) -> None: ...",
        "def e(l=1) -> None: ...",
        "def e(l, x) -> None: ...",
        "def e() -> None: ...",
    ],
)
def test_entry_and_exit_signature_errors_name_the_action_and_its_line(
    mark: str, signature: str
) -> None:
    """Example: one error, at the line of the method, naming `e` and the owner state."""
    # Given a state with one wrongly shaped action
    source = (
        HEADER
        + MACHINE
        + f"\n        @{mark}\n        @staticmethod\n        {signature}\n"
    )

    # When it is read
    errors = _errors(source)

    # Then exactly one error at the line of the def
    assert errors == [
        (
            _line_of(source, "def e("),
            "the action 'e' of 'Off' needs exactly one parameter (the subject), without a default",
        )
    ]


@pytest.mark.req("REQ-SRD-125")
def test_positional_only_subject_of_an_action_gets_its_own_message() -> None:
    """Example: `def e(l: Lamp, /)` has one parameter; the message says what is wrong."""
    # Given an entry action whose subject is positional-only
    source = (
        HEADER
        + MACHINE
        + "\n        @on_entry\n        @staticmethod\n        def e(l: Lamp, /) -> None: ...\n"
    )

    # When it is read
    errors = _errors(source)

    # Then one error that does not claim a wrong parameter count
    assert errors == [
        (
            _line_of(source, "def e("),
            "the action 'e' must take the subject as a plain parameter, not positional-only",
        )
    ]


@pytest.mark.req("REQ-SRD-125")
def test_positional_only_guard_parameter_is_an_error() -> None:
    """Example: a guard `def go(lamp: Lamp, /)` is an error that names the guard."""
    # Given a transition guard with a positional-only parameter
    source = (
        HEADER
        + MACHINE
        + "\n    @transition(Off, Off)\n    @staticmethod\n    def go(lamp: Lamp, /) -> bool:\n        return True\n"
    )

    # When it is read
    errors = _errors(source)

    # Then one error at the line of the def, naming `go`
    assert errors == [
        (
            _line_of(source, "def go("),
            "transition 'go': the guard must take the subject as a plain parameter, not positional-only (go)",
        )
    ]


def test_async_method_with_type_parameters_gives_the_type_parameter_error() -> None:
    """Example: `async def f[T]` in a part names the type parameters (and that it is async)."""
    # Given a part with an async method with type parameters
    source = "from snakeoil import Part, port\n\n\nclass A(Part):\n    @port\n    async def f[T](self) -> int: ...\n"

    # When it is read
    messages = [m for _, m in _errors(source)]

    # Then the type parameter error is among them, once
    assert (
        messages.count("unsupported: 'f' has type parameters, which are not read") == 1
    )


def test_attribute_form_of_a_method_mark_in_a_part_says_what_to_write() -> None:
    """Example: `@snakeoil.port` gives the message of REQ-SRD-119 (write the mark without the module)."""
    # Given a part method marked `@snakeoil.port`
    source = (
        HEADER + "class B(Part):\n    @snakeoil.port\n    def p(self) -> int: ...\n"
    )

    # When it is read
    errors = _errors(source)

    # Then one error naming the method and the plain mark
    assert errors == [
        (
            _line_of(source, "def p("),
            "the method 'p' is not read: write @port, not @snakeoil.port",
        )
    ]


def test_positional_argument_of_requirement_is_an_error_naming_it() -> None:
    """Example: `@requirement("R")` gives one error that names the argument."""
    # Given a requirement written with a positional id
    source = (
        HEADER
        + '@requirement("R")\nclass Low:\n    subject = Lamp\n    constraint = lambda lamp: True\n'
    )

    # When it is read
    messages = [m for _, m in _errors(source)]

    # Then the extra argument is named
    assert any(
        "unsupported argument of the requirement decorator of 'Low'" in m
        for m in messages
    )


def test_private_and_public_together_give_one_error_in_attribute_form() -> None:
    """Example: `@snakeoil.private @snakeoil.public` on one part reports like the plain pair."""
    # Given both marks in the attribute form and in the plain form
    plain = (
        HEADER.replace("class Lamp(Part)", "class Lamp(Part)")
        + "@private\n@public\nclass P(Part):\n    pass\n"
    )
    plain = plain.replace("Part, Port,", "Part, Port, private, public,")
    attribute_form = (
        HEADER + "@snakeoil.private\n@snakeoil.public\nclass P(Part):\n    pass\n"
    )

    # When both are read
    plain_errors = [m for _, m in _errors(plain)]
    attribute_errors = [m for _, m in _errors(attribute_form)]

    # Then the same messages come out
    assert plain_errors == attribute_errors
    assert len(plain_errors) == 1
