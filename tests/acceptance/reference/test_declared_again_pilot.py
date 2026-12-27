"""The pinned pilot accepts the redefinitions without a warning (A-92, stage 4).

An unavailable pilot fails the check, it is not skipped (TR-CON-003).
"""

import io
from pathlib import Path

import pytest
from tests.helpers import redeclared_models as models
from tests.helpers.connect_models import clean, translate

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
def test_tc_str_048_the_pilot_accepts_the_redefinitions(tmp_path: Path) -> None:
    """TC-STR-048: no warning about a duplicate member name.

    Example: `port :>> plug : ~P;`.
    """
    clean(tmp_path, models.FITTING)
    accepted_without_warning(str(tmp_path / "model.sysml"))


@pytest.mark.large
@pytest.mark.req("REQ-STR-049")
def test_tc_str_049_the_pilot_accepts_both_redefined(tmp_path: Path) -> None:
    """TC-STR-049: no warning when one member replaces two.

    Example: `attribute :>> A::m, B::m : Real default = 3.0;`.
    """
    clean(tmp_path, models.TWO)
    accepted_without_warning(str(tmp_path / "model.sysml"))


@pytest.mark.large
@pytest.mark.req("REQ-STR-050")
def test_tc_str_050_the_pilot_accepts_the_two_files(tmp_path: Path) -> None:
    """TC-STR-050: a value replaced in another file.

    Example: `default = 60` in `base`, `default = 100` in `sub`.
    """
    # Given the class in one file and the subclass in a second one
    (tmp_path / "base.pyoil").write_text(models.BASE_FILE)

    # When both files are translated
    for source, name in ((models.BASE_FILE, "base"), (models.SUB_FILE, "sub")):
        result = translate(tmp_path, source, name)
        # (two files are written for the second: `wrote ...` lines, no problem line)
        lines = result.err.splitlines()
        assert result.code == 0, result.err
        assert all(line.startswith("wrote ") for line in lines), result.err

    # Then the pilot accepts the two results together, without a warning
    accepted_without_warning(
        "--together", str(tmp_path / "base.sysml"), str(tmp_path / "sub.sysml")
    )
