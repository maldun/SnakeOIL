# SPDX-License-Identifier: MPL-2.0
"""Contract check of IF-006 v2: the additions of the requirement model (stage 1).

The model is read by the real reader; the expected objects are written by hand from
`contracts/IF-006-requirement-model.md` (TR-DEM-001).
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    Compare,
    Condition,
    Const,
    Path,
    RequirementValue,
    ValueRef,
)
from snakeoil.reader import read_requirements, read_source

SOURCE = (
    "from snakeoil import Part, always, attribute, requirement\n\n\n"  # 1-3
    "class Clock(Part):\n"  # 4
    "    elapsed: attribute[float]\n    limit: attribute[float]\n\n\n"  # 5-8
    '@requirement(id="R1")\n'  # 9
    "class Long:\n"  # 10
    "    longest = 60.0\n\n"  # 11-12
    "    def constraint(self, c: Clock) -> bool:\n"  # 13
    "        assert c.limit > 0.0\n"  # 14
    "        assert always(c.elapsed <= self.longest)\n"  # 15
    "        return True\n\n\n"  # 16-18
    '@requirement(id="R2")\n'  # 19
    "class Short(Long):\n"  # 20
    "    longest = 5.0\n\n\n"  # 21-23
    '@requirement(id="R3")\n'  # 24
    "class Old:\n"  # 25
    "    subject = Clock\n"  # 26
    "    constraint = lambda c: c.limit > 0.0\n"  # 27
)


@pytest.mark.req("REQ-RDR-017")
@pytest.mark.req("REQ-RQR-039")
@pytest.mark.req("IF-006")
def test_tc_ifc_009_conditions_values_and_base() -> None:
    """TC-IFC-009: the reader hands over conditions, values and the base of a version.

    Example: two asserts give two `Condition` at lines 14 and 15, the second always.
    """
    # Given a requirement with two asserts and a value, a version and an old form
    diagnostics = Diagnostics()
    structure = read_source(SOURCE, "m.pyoil", diagnostics)

    # When the real reader reads them
    model = read_requirements(SOURCE, "m.pyoil", structure, diagnostics)

    # Then the first holds its conditions in source order and its value
    assert diagnostics.problems == []
    long, short, old = model.requirements
    assert long.constraint is None and long.always is False
    assert long.conditions == [
        Condition(Compare(">", Path(["limit"]), Const(0.0)), False, 14),
        Condition(Compare("<=", Path(["elapsed"]), ValueRef("longest")), True, 15),
    ]
    assert long.values == [RequirementValue("longest", Const(60.0), 11)]
    assert long.base is None

    # And the version names its base, holds only the value given anew, and the
    # subject and parameter of the base
    assert (short.base, short.subject, short.parameter) == ("Long", "Clock", "c")
    assert short.values == [RequirementValue("longest", Const(5.0), 21)]
    assert (short.constraint, short.conditions) == (None, [])

    # And the old form has none of the new fields
    assert (old.conditions, old.values, old.base) == ([], [], None)
