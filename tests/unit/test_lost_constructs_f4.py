# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-4 of verification-report-a24-a25.md: one decorator, one error."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import typing\nimport snakeoil\n"
    "from snakeoil import Part, State, StateMachine, attribute, requirement\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = (
    "class Flow(StateMachine):\n    subject = Lamp\n"
    "    class Off(State):\n        initial = True\n"
)
REQ = "class Low:\n    subject = Lamp\n    constraint = lambda lamp: lamp.level < 9\n"


def _errors(source: str) -> list[str]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [p.message for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.parametrize("mark", ["private", "public", "abstract", "usage"])
@pytest.mark.parametrize("module", ["typing", "other.module"])
@pytest.mark.parametrize("place", ["machine", "requirement above", "requirement below"])
def test_f4_a_dotted_mark_of_another_module_is_one_error(
    mark: str, module: str, place: str
) -> None:
    """Example: `@typing.private` on a state machine is one error, not two."""
    # Given a class with a decorator `<module>.<mark>`, which is defined nowhere
    decorator = f"@{module}.{mark}\n"
    if place == "machine":
        body = decorator + MACHINE
    elif place == "requirement above":
        body = decorator + '@requirement(id="R")\n' + REQ
    else:
        body = '@requirement(id="R")\n' + decorator + REQ
    source = HEADER + body

    # When it is read
    errors = _errors(source)

    # Then exactly one error names the decorator
    assert len(errors) == 1
    assert f"{module}.{mark}" in errors[0]


def test_f4_a_requirement_decorator_on_a_machine_is_one_error() -> None:
    """Example: `@requirement` on a class derived from StateMachine is one error."""
    # Given a state machine with a requirement decorator
    source = HEADER + '@requirement(id="R")\n' + MACHINE

    # When it is read
    errors = _errors(source)

    # Then exactly one error reports it
    assert len(errors) == 1
