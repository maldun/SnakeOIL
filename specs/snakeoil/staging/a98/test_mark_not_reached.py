# SPDX-License-Identifier: MPL-2.0
"""A mark whose plain name would reach another member (A-98, stage 1).

Expected lines are written by hand from the requirement texts (TR-DEM-001). Each model
is written into a folder of its own (TR-CON-010).
"""

from pathlib import Path

import pytest

from tests.helpers import renamed_models as models
from tests.helpers.import_models import translate_set


@pytest.mark.req("REQ-SWR-043")
@pytest.mark.parametrize(
    "source",
    [models.MIXED, models.MIXED_REVERSED, models.MIXED_PLAIN],
    ids=["renamed", "reversed", "plain"],
)
def test_tc_swr_094_the_plain_name_would_be_the_member_of_another_class(
    tmp_path: Path, source: str
) -> None:
    """TC-SWR-094: the plain `engine` is that of `Truck`, so the class is written.

    Example: `part y : F redefines Car::engine;`.
    """
    # Given X with the general types Sport (or Car) and Truck, both having an engine
    # When it is translated
    result = translate_set(tmp_path, {"m": source}, "m")

    # Then the exit code is 0, the only message is the warning that X inherits it twice
    assert result.code == 0, result.err
    assert [p.kind for p in result.problems] == ["warning"], result.err
    assert models.MIXED_WARNING in result.problems[0].message, result.err

    # And the mark names the class that declares the member
    assert models.MIXED_LINE in result.results["m.sysml"].splitlines()


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_094_a_class_of_another_file(tmp_path: Path) -> None:
    """TC-SWR-094, second model: `Car`, `Sport` and `Truck` are in another file.

    Example: `part y : F redefines cars::Car::engine;`.
    """
    # Given the classes in cars.pyoil, and X(Sport, Truck) in a file that imports three
    files = {"cars": models.CARS_MIXED, "m": models.MIXED_TWO_FILES}

    # When it is translated
    result = translate_set(tmp_path, files, "m")

    # Then the class has the package of its file in front
    assert result.code == 0, result.err
    assert [p.kind for p in result.problems] == ["warning"], result.err
    assert models.MIXED_WARNING in result.problems[0].message, result.err
    assert models.MIXED_TWO_FILES_LINE in result.results["m.sysml"].splitlines()


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_094_a_diamond_keeps_the_plain_name(tmp_path: Path) -> None:
    """TC-SWR-094, third model: `Van(Car)` still hands `engine` down.

    Example: `part y : F redefines engine;`.
    """
    # Given X(Sport, Van) where Sport renamed engine and Van(Car) did not
    # When it is translated
    result = translate_set(tmp_path, {"m": models.DIAMOND}, "m")

    # Then the name reaches X from the class of the mark, and is written as it is
    assert (result.code, result.problems) == (0, []), result.err
    assert models.DIAMOND_LINE in result.results["m.sysml"].splitlines()
