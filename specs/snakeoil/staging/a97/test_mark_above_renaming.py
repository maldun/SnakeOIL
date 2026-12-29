# SPDX-License-Identifier: MPL-2.0
"""A mark that names a class above the one that renamed the member (A-97, stage 1).

Expected lines are written by hand from the requirement texts (TR-DEM-001). Each model
is written into a folder of its own (TR-CON-010).
"""

from pathlib import Path

import pytest

from tests.helpers import renamed_models as models
from tests.helpers.connect_models import clean
from tests.helpers.import_models import translate_set


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_093_a_mark_above_the_renaming_class(tmp_path: Path) -> None:
    """TC-SWR-093: `Sport` renamed `engine`, so `X` names `Car` for it.

    Example: `part y : F redefines Car::engine;`.
    """
    # Given X(Sport) with a member marked redefines(Car.engine), Sport having renamed it
    # When it is translated
    text = clean(tmp_path, models.ABOVE)

    # Then no general type of X hands down engine, and the class is written with it
    assert models.ABOVE_LINE in text.splitlines(), text


@pytest.mark.req("REQ-SWR-043")
@pytest.mark.parametrize(
    ("model", "line"),
    [
        (models.ABOVE_TWO_FILES, models.ABOVE_TWO_FILES_LINE),
        (models.ABOVE_IMPORTED, models.ABOVE_IMPORTED_LINE),
    ],
    ids=["not-imported", "imported"],
)
def test_tc_swr_093_a_class_of_another_file(
    tmp_path: Path, model: str, line: str
) -> None:
    """TC-SWR-093, second model: `Car` and `Sport` are in another file.

    Example: `part y : F redefines cars::Car::engine;`, and `Car::engine` if `Car` is imported.
    """
    # Given Car and Sport in cars.pyoil, and X(Sport) in a file that imports F and Sport
    files = {"cars": models.CARS_ABOVE, "m": model}

    # When it is translated
    result = translate_set(tmp_path, files, "m")

    # Then no message, and the class has the package in front unless it is imported
    assert (result.code, result.problems) == (0, []), result.err
    assert line in result.results["m.sysml"].splitlines(), result.results["m.sysml"]
