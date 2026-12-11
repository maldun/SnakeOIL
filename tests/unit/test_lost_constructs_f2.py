# SPDX-License-Identifier: LGPL-3.0-or-later
"""Findings F-2 of verification-report-a24-a25.md: constructs still dropped silently."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = "import snakeoil\nfrom snakeoil import Part, attribute, requirement\n\n\n"
LAMP = "class Lamp(Part):\n    level: attribute[int]\n\n\n"


def _errors(source: str) -> list[str]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [p.message for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.parametrize(
    "decorator",
    [
        '@requirement(id="R", text="x")',
        '@requirement(id="R", foo=1)',
        '@snakeoil.requirement(id="R", text="x")',
    ],
)
def test_f2a_extra_arguments_of_the_requirement_decorator_are_an_error(
    decorator: str,
) -> None:
    """Example: `@requirement(id="R", text="x")` names `text` in one error."""
    # Given a requirement whose decorator has an argument besides the id
    source = (
        HEADER
        + LAMP
        + (
            f"{decorator}\nclass R:\n    subject = Lamp\n"
            "    constraint = lambda lamp: lamp.level < 9\n"
        )
    )

    # When the model is read
    errors = _errors(source)

    # Then exactly one error names the argument
    assert len(errors) == 1
    assert "text" in errors[0] or "foo" in errors[0]


@pytest.mark.req("REQ-SRD-121")
@pytest.mark.parametrize(
    ("statement", "shown"),
    [
        ("x, y = 1, 2", "x, y"),
        ("self.x = 3", "self.x"),
        ("d['x'] = 3", "d['x']"),
    ],
)
def test_f2b_an_assignment_without_a_plain_name_in_a_part_is_an_error(
    statement: str, shown: str
) -> None:
    """Example: `x, y = 1, 2` in a part is one error, not a silent drop."""
    # Given a part with an assignment whose target is no plain name
    source = HEADER + f"class A(Part):\n    {statement}\n"

    # When the model is read
    errors = _errors(source)

    # Then exactly one error reports it
    assert len(errors) == 1
    assert shown in errors[0]
