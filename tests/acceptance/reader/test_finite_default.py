"""Check of the finite default rule of the structure reader (REQ-SRD-013, finding F-5)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source


@pytest.mark.req("REQ-SRD-013")
def test_tc_srd_013_float_default_must_be_finite() -> None:
    """TC-SRD-013: `1e999` (infinity) is unsupported; ordinary floats are fine.

    Example: `x: attribute[float] = 1e999` at line 5.
    """
    # Given a part with an infinite default at line 5 and a finite one at line 6
    source = (
        "from snakeoil import Part, attribute\n\n\nclass A(Part):\n"
        "    x: attribute[float] = 1e999\n    y: attribute[float] = 1e-5\n"
    )
    diagnostics = Diagnostics()

    # When read_source is run
    read_source(source, "m.pyoil", diagnostics)

    # Then only line 5 is reported, as unsupported
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line, problem.name) == ("error", 5, "x")
    assert "unsupported" in problem.message.lower()
