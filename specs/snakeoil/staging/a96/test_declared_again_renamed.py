# SPDX-License-Identifier: MPL-2.0
"""A name declared again below a class that renamed it (A-96, stage 1).

Expected lines are written by hand from the requirement texts (TR-DEM-001). Each model
is written into a folder of its own (TR-CON-010).
"""

from pathlib import Path

import pytest

from tests.helpers import renamed_models as models
from tests.helpers.connect_models import clean
from tests.helpers.import_models import translate_set


@pytest.mark.req("REQ-SRD-138", "REQ-SWR-072")
def test_tc_swr_092_the_declaring_class_is_named(tmp_path: Path) -> None:
    """TC-SWR-092: `L` hands down no `e`, so `N` names `G`.

    Example: `part :>> G::e : F;`.
    """
    # Given N(L), where L redefines e of G under the name h
    # When it is translated
    text = clean(tmp_path, models.SAME_FILE)

    # Then the member of N redefines the one of G
    assert models.SAME_FILE_LINE in text.splitlines(), text


@pytest.mark.req("REQ-SRD-138", "REQ-SWR-072")
def test_tc_swr_092_a_class_of_another_file_has_its_package(tmp_path: Path) -> None:
    """TC-SWR-092, second model: `G` is in another file and not imported.

    Example: `part :>> cars::G::e : F;`.
    """
    # Given G and L in cars.pyoil, and N(L) in a file that imports only F and L
    files = {"cars": models.CARS, "m": models.TWO_FILES}

    # When it is translated
    result = translate_set(tmp_path, files, "m")

    # Then no message, and the class has the package of its file in front
    assert (result.code, result.problems) == (0, []), result.err
    text = result.results["m.sysml"]
    assert models.TWO_FILES_LINE in text.splitlines(), text


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_092_a_mark_names_the_declaring_class(tmp_path: Path) -> None:
    """TC-SWR-092, third model: `redefines(L.e)`, where `L` hands down no `e`.

    Example: `part y : F redefines G::e;`.
    """
    # Given a member y of N(L) that is marked with redefines(L.e)
    # When it is translated
    text = clean(tmp_path, models.MARK)

    # Then the keyword is followed by the class that declares e
    assert models.MARK_LINE in text.splitlines(), text
