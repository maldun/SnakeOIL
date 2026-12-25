# SPDX-License-Identifier: MPL-2.0
"""The function `limits` of the language library (A-78, N-1, stage 1).

mypy runs at the version of `requirements-dev.lock` (TR-DEM-005).
"""

from pathlib import Path

import pytest

import snakeoil

from .test_demand_tool_checks import mypy

IMPORT = "import snakeoil as so\n\n"


@pytest.mark.req("REQ-LIB-040")
def test_tc_lib_040_limits_is_offered(tmp_path: Path) -> None:
    """TC-LIB-040: both settings are optional whole numbers.

    Example: `so.limits(max_parts=20000, recursion=5000)`.
    """
    # Given the three forms of the call
    calls = ("max_parts=20000", "recursion=5000", "max_parts=20000, recursion=5000")
    source = IMPORT + "".join(f"so.limits({c})\n" for c in calls)

    # When strict mypy checks them, and Python runs one
    done = mypy(tmp_path, source)
    snakeoil.limits(max_parts=20000, recursion=5000)

    # Then there is no complaint
    assert done.returncode == 0, done.stdout


@pytest.mark.req("REQ-LIB-040")
@pytest.mark.parametrize("arguments", ["max_part=20000", 'recursion="5000"', "20000"])
def test_tc_lib_040_a_mistake_is_found(tmp_path: Path, arguments: str) -> None:
    """TC-LIB-040: mypy finds a misspelt or wrong setting without the translator.

    Example: `so.limits(max_part=20000)`.
    """
    # Given / When / Then
    done = mypy(tmp_path, IMPORT + f"so.limits({arguments})\n")
    assert done.returncode == 1
    assert "model.py:3: error:" in done.stdout
    # the function is there, and the argument is the mistake
    assert "has no attribute" not in done.stdout
