# SPDX-License-Identifier: MPL-2.0
"""A mark below a class that renamed one declaration, and a class hidden by a member (A-99, stage 1).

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
    [models.ONCE, models.ONCE_SPORT, models.ONCE_BETWEEN],
    ids=["van", "sport", "between"],
)
def test_tc_swr_095_a_class_that_renamed_one_still_hands_down_the_other(
    tmp_path: Path, source: str
) -> None:
    """TC-SWR-095: `X` keeps the `engine` of `Truck`, so `Z` has to name `Car`.

    Example: `part w : F redefines Car::engine;`, not `redefines engine;`.
    """
    # Given Z below X, where X renamed the engine of Car and still has that of Truck
    # When it is translated
    result = translate_set(tmp_path, {"m": source}, "m")

    # Then the exit code is 0 and every message is a warning
    assert result.code == 0, result.err
    assert {p.kind for p in result.problems} == {"warning"}, result.err

    # And the mark in Z names the class that declares the member
    lines = result.results["m.sysml"].splitlines()
    assert models.ONCE_LINE in lines


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_095_the_mark_of_the_class_that_renamed_it_is_unchanged(
    tmp_path: Path,
) -> None:
    """TC-SWR-095: the mark in `X` itself is as in A-98.

    Example: `part y : F redefines Car::engine;`.
    """
    # Given the first model
    # When it is translated
    result = translate_set(tmp_path, {"m": models.ONCE}, "m")

    # Then X still has the class in its mark
    assert result.code == 0, result.err
    assert models.ONCE_LINE_X in result.results["m.sysml"].splitlines()


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_095_over_two_files(tmp_path: Path) -> None:
    """TC-SWR-095, second model: `Car`, `Truck`, `Van` and `X` are in another file.

    Example: `part w : F redefines cars::Car::engine;`.
    """
    # Given the classes up to X in cars.pyoil, and Z(X, Van) in a file that imports four
    files = {"cars": models.CARS_ONCE, "m": models.ONCE_TWO_FILES}

    # When it is translated
    result = translate_set(tmp_path, files, "m")

    # Then the class has the package of its file in front
    assert result.code == 0, result.err
    assert {p.kind for p in result.problems} <= {"warning"}, result.err
    assert models.ONCE_TWO_FILES_LINE in result.results["m.sysml"].splitlines()


@pytest.mark.req("REQ-SWR-043")
@pytest.mark.parametrize(
    "source",
    [models.HIDDEN, models.HIDDEN_REVERSED],
    ids=["car-first", "truck-first"],
)
def test_tc_swr_095_a_member_named_like_the_class_hides_it(
    tmp_path: Path, source: str
) -> None:
    """TC-SWR-095, third model: `Truck` has a member `Car`, so `Car::engine` is not found.

    Example: `part y : F redefines $::m::Car::engine;`.
    """
    # Given X with the general types Car and Truck, and a member Car in Truck
    # When it is translated
    result = translate_set(tmp_path, {"m": source}, "m")

    # Then the exit code is 0, every message is a warning, and the name starts at the root
    assert result.code == 0, result.err
    assert {p.kind for p in result.problems} == {"warning"}, result.err
    assert models.HIDDEN_LINE in result.results["m.sysml"].splitlines()


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_095_a_member_named_like_the_package_hides_it(tmp_path: Path) -> None:
    """TC-SWR-095, fourth model: `Car` is in another file and a member is named `cars`.

    Example: `part y : F redefines $::cars::Car::engine;`.
    """
    # Given the class in cars.pyoil, and X(Car, Truck) with a member `cars` in Truck
    files = {"cars": models.CARS_HIDDEN, "m": models.HIDDEN_TWO_FILES}

    # When it is translated
    result = translate_set(tmp_path, files, "m")

    # Then the name starts at the root, with the package of the other file
    assert result.code == 0, result.err
    assert {p.kind for p in result.problems} == {"warning"}, result.err
    assert models.HIDDEN_TWO_FILES_LINE in result.results["m.sysml"].splitlines()
