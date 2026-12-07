# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-7 of verification-report-a24-a25.md: wording of two messages."""

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\n"
    "from snakeoil import Part, State, StateMachine, attribute, requirement\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = (
    "class Flow(StateMachine):\n    subject = Lamp\n"
    "    class Off(State):\n        initial = True\n"
)


def _read(body: str) -> list[tuple[str, str]]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [(p.kind, p.message) for p in diagnostics.problems]


def test_f7_a_method_mark_written_with_the_module_says_to_drop_the_module() -> None:
    """Example: `@snakeoil.transition` is answered with 'write @transition, not @snakeoil.transition'."""
    # Given a transition marked with the module name
    body = (
        MACHINE + "    @snakeoil.transition(Off, Off)\n    @staticmethod\n"
        "    def go(lamp: Lamp) -> bool:\n        return True\n"
    )

    # When it is read
    problems = _read(body)

    # Then one error tells the author what to write
    assert [kind for kind, _ in problems] == ["error"]
    assert "write @transition, not @snakeoil.transition" in problems[0][1]


def test_f7_an_action_mark_written_with_the_module_says_to_drop_the_module() -> None:
    """Example: `@snakeoil.on_entry` in a state is answered with 'write @on_entry'."""
    # Given an entry action marked with the module name
    body = (
        MACHINE
        + "    class On(State):\n        @snakeoil.on_entry\n        @staticmethod\n"
        "        def e(lamp: Lamp) -> None: ...\n"
    )

    # When it is read
    problems = _read(body)

    # Then one error tells the author what to write
    assert [kind for kind, _ in problems] == ["error"]
    assert "write @on_entry, not @snakeoil.on_entry" in problems[0][1]


def test_f7_an_annotated_constraint_is_one_message() -> None:
    """Example: `constraint: object = lambda ...` gives its error and no 'has no constraint'."""
    # Given a requirement class whose constraint carries an annotation
    body = (
        '@requirement(id="R")\nclass Low:\n    subject = Lamp\n'
        "    constraint: object = lambda lamp: lamp.level < 9\n"
    )

    # When it is read
    problems = _read(body)

    # Then there is one error that says what is wrong, and no warning
    assert [kind for kind, _ in problems] == ["error"]
    assert "annotation" in problems[0][1]
