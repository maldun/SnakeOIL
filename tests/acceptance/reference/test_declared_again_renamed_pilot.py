"""The pinned pilot accepts a name declared again below a renaming class (A-96 to A-98, stage 4).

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


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
@pytest.mark.parametrize(
    "source",
    [models.MIXED, models.MIXED_REVERSED, models.MIXED_PLAIN, models.DIAMOND],
    ids=["renamed", "reversed", "plain", "diamond"],
)
def test_tc_str_051_the_pilot_finds_the_member_not_the_other_one(
    tmp_path: Path, source: str
) -> None:
    """TC-STR-051 (A-98): the mark finds the member of `Car` beside an unrelated `engine`.

    Example: `part y : F redefines Car::engine;`, `Truck.engine` an attribute.
    """
    # Given X with an unrelated class that has a member of the same name, in one file
    result = translate_set(tmp_path, {"m": source}, "m")
    assert result.code == 0, result.err

    # Then the pilot accepts the result without a warning
    accepted_without_warning(str(tmp_path / "out" / "m.sysml"))


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
def test_tc_str_051_the_pilot_finds_the_member_not_the_other_one_in_a_file(
    tmp_path: Path,
) -> None:
    """TC-STR-051 (A-98): the same over two files.

    Example: `part y : F redefines cars::Car::engine;`.
    """
    # Given the classes in cars.pyoil, and X(Sport, Truck) in a file that imports three
    files = {"cars": models.CARS_MIXED, "m": models.MIXED_TWO_FILES}
    result = translate_set(tmp_path, files, "m")
    assert result.code == 0, result.err

    # Then the pilot accepts both results together, without a warning
    folder = tmp_path / "out"
    accepted_without_warning(
        "--together", str(folder / "cars.sysml"), str(folder / "m.sysml")
    )


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
@pytest.mark.parametrize(
    "source",
    [
        models.ONCE,
        models.ONCE_SPORT,
        models.ONCE_BETWEEN,
        models.HIDDEN,
        models.HIDDEN_REVERSED,
    ],
    ids=["van", "sport", "between", "hidden", "hidden-reversed"],
)
def test_tc_str_051_the_pilot_finds_the_member_below_a_class_that_renamed_one(
    tmp_path: Path, source: str
) -> None:
    """TC-STR-051 (A-99): the mark finds the member of `Car`, not that of `Truck`.

    Example: `part w : F redefines Car::engine;` and `redefines $::m::Car::engine;`.
    """
    # Given a model with Truck.engine an attribute, in one file
    result = translate_set(tmp_path, {"m": source}, "m")
    assert result.code == 0, result.err

    # Then the pilot accepts the result
    accepted_without_warning(str(tmp_path / "out" / "m.sysml"))


@pytest.mark.large
@pytest.mark.req("REQ-STR-048")
@pytest.mark.parametrize(
    "files",
    [
        {"cars": models.CARS_ONCE, "m": models.ONCE_TWO_FILES},
        {"cars": models.CARS_HIDDEN, "m": models.HIDDEN_TWO_FILES},
    ],
    ids=["once", "hidden"],
)
def test_tc_str_051_the_pilot_finds_the_member_in_two_files_of_a99(
    tmp_path: Path, files: dict[str, str]
) -> None:
    """TC-STR-051 (A-99): the same over two files.

    Example: `part w : F redefines cars::Car::engine;`, `redefines $::cars::Car::engine;`.
    """
    # Given the classes in cars.pyoil and the model in a second file
    result = translate_set(tmp_path, files, "m")
    assert result.code == 0, result.err

    # Then the pilot accepts both results together
    folder = tmp_path / "out"
    accepted_without_warning(
        "--together", str(folder / "cars.sysml"), str(folder / "m.sysml")
    )
