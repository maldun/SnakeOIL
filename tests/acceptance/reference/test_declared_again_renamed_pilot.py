"""The pinned pilot accepts a name declared again below a renaming class (A-96 and A-97, stage 4).

An unavailable pilot fails the check, it is not skipped (TR-CON-003).
"""

import io
from pathlib import Path

import pytest
from tests.helpers import renamed_models as models
from tests.helpers.connect_models import clean
from tests.helpers.import_models import translate_set

from snakeoil.refcheck.cli import main as refcheck

ROOT = Path(__file__).resolve().parents[3]


def accepted_without_warning(*arguments: str) -> None:
    """TR-RDF-001: the pilot accepts the text and reports no warning."""
    out = io.StringIO()
    code = refcheck(["check", *arguments], root=ROOT, stdout=out)
    assert code == 0, out.getvalue()
    assert "WARNING" not in out.getvalue()


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
@pytest.mark.parametrize(
    "source",
    [models.SAME_FILE, models.MARK, models.ABOVE],
    ids=["name", "mark", "above"],
)
def test_tc_str_051_the_pilot_finds_the_member(tmp_path: Path, source: str) -> None:
    """TC-STR-051: the redefined member is found in one file.

    Example: `part :>> G::e : F;`, `part y : F redefines G::e;` and, with a mark that names
    the class above the renaming one (A-97), `part y : F redefines Car::engine;`.
    """
    clean(tmp_path, source)
    accepted_without_warning(str(tmp_path / "model.sysml"))


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
def test_tc_str_051_the_pilot_finds_the_member_of_another_file(tmp_path: Path) -> None:
    """TC-STR-051: the redefined member is found in another file.

    Example: `part :>> cars::G::e : F;`, without an import of `G`.
    """
    # Given G and L in cars.pyoil, and N(L) in a file that imports only F and L
    files = {"cars": models.CARS, "m": models.TWO_FILES}

    # When the model is translated
    result = translate_set(tmp_path, files, "m")
    assert (result.code, result.problems) == (0, []), result.err

    # Then the pilot accepts both results together, without a warning
    folder = tmp_path / "out"
    accepted_without_warning(
        "--together", str(folder / "cars.sysml"), str(folder / "m.sysml")
    )


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
@pytest.mark.parametrize(
    "model",
    [models.ABOVE_TWO_FILES, models.ABOVE_IMPORTED],
    ids=["not-imported", "imported"],
)
def test_tc_str_051_the_pilot_finds_the_member_above(
    tmp_path: Path, model: str
) -> None:
    """TC-STR-051 (A-97): a mark above the renaming class, the class in another file.

    Example: `part y : F redefines cars::Car::engine;`.
    """
    # Given Car and Sport in cars.pyoil, and X(Sport) in a file that imports F and Sport
    files = {"cars": models.CARS_ABOVE, "m": model}

    # When the model is translated
    result = translate_set(tmp_path, files, "m")
    assert (result.code, result.problems) == (0, []), result.err

    # Then the pilot accepts both results together, without a warning
    folder = tmp_path / "out"
    accepted_without_warning(
        "--together", str(folder / "cars.sysml"), str(folder / "m.sysml")
    )
