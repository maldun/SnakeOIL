# SPDX-License-Identifier: MPL-2.0
"""A-59: source text that a message names is cut at 40 characters (REQ-DGN-007).

The cut comes from the requirement (37 characters and `...`, 40 in all), not from a run.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = "from snakeoil import Part\n\n\nclass Box(Part):\n"


def _names(source: str) -> list[str]:
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)
    return [p.name for p in diagnostics.problems]


@pytest.mark.req("REQ-DGN-007")
def test_tc_dgn_007_text_of_more_than_40_characters_is_cut_to_37_and_three_dots() -> (
    None
):
    """TC-DGN-007: `helper_with_a_very_long_name(argument...` names the construct."""
    # Given an unsupported statement of more than 40 characters
    call = "helper_with_a_very_long_name(argument_one, argument_two, argument_three)"
    # When it is read
    names = _names(HEADER + f"    {call}\n")
    # Then the name is the first 37 characters and `...`
    assert names == [call[:37] + "..."], names
    assert len(names[0]) == 40


@pytest.mark.req("REQ-DGN-007")
def test_tc_dgn_007_text_of_exactly_40_characters_is_kept_whole() -> None:
    """TC-DGN-007: 40 characters is the limit; 41 is cut."""
    # Given unsupported statements of 40 and of 41 characters
    forty = "f" * 37 + "(a)"
    forty_one = "f" * 38 + "(a)"
    # When they are read
    # Then the first is named whole and the second is cut
    assert _names(HEADER + f"    {forty}\n") == [forty]
    assert _names(HEADER + f"    {forty_one}\n") == [forty_one[:37] + "..."]


@pytest.mark.req("REQ-DGN-007")
def test_a_number_too_long_to_print_is_named_as_a_number() -> None:
    """Example: a hexadecimal literal of 5000 digits was reported as `Constant`."""
    # Given a constraint with such a literal
    source = (
        "from snakeoil import Part, attribute, requirement\n\n\n"
        "class Lamp(Part):\n    level: attribute[int]\n\n\n"
        '@requirement(id="R")\nclass Low:\n    subject = Lamp\n'
        f"    constraint = lambda lamp: lamp.level < 0x{'F' * 5000}\n"
    )
    diagnostics = Diagnostics()
    # When it is read
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    # Then the error names it as a number
    names = [p.name for p in diagnostics.problems]
    assert names == ["a very long number"], names
