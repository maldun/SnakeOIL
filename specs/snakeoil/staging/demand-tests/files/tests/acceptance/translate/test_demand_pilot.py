# SPDX-License-Identifier: MPL-2.0
"""Pilot checks of the demand forms (stage 3, TR-DEM-004).

The pinned release of `tools/pins.toml` reads the text the translator wrote. Only the
verdict ACCEPTED without warnings counts, and the pilot is shown to reject a version
that overrides a value bound with `=` (PRT-21).
"""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck

from .test_translate_demand import definition, translate

ROOT = Path(__file__).resolve().parents[3]
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

LONG = (
    '@requirement(id="R1")\nclass Long:\n    longest = 60.0\n\n'
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.elapsed <= self.longest\n\n\n"
)
SHORT = '@requirement(id="R2")\nclass Short(Long):\n    longest = 5.0\n    pause = 2.0\n\n\n'
# two conditions, a conditional inside `not`, values and a version of a version
ALL_FORMS = (
    '@requirement(id="R1")\nclass Long:\n    longest = 60.0\n    count = 3\n'
    "    strict = True\n\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        assert c.elapsed <= self.longest\n"
    "        assert not (c.elapsed > 0.0 if c.ringing else self.strict)\n"
    "        return True\n\n\n"
    '@requirement(id="R2")\nclass Short(Long):\n    longest = 5.0\n\n\n'
    '@requirement(id="R3")\nclass Shorter(Short):\n    longest = 2.0\n    count = 1\n'
)


def pilot(tmp_path: Path, text: str) -> tuple[int, str]:
    """The exit code and the report of the reference check for a SysML text."""
    target = tmp_path / "model.sysml"
    target.write_text(text)
    out = io.StringIO()
    code = refcheck(["check", str(target)], root=ROOT, stdout=out)
    return code, out.getvalue()


@pytest.mark.req("REQ-RQW-022")
@pytest.mark.req("REQ-RQT-008")
def test_tc_rqt_008_values_and_versions_are_written_and_accepted(
    tmp_path: Path,
) -> None:
    """TC-RQT-008: a value is an attribute with a default, a version redefines it.

    Example: `attribute :>> longest default = 5.0;` and a new `pause`.
    """
    # Given a requirement and a version with a new and a changed value
    result = translate(tmp_path, LONG + SHORT)

    # When the text is checked by the pilot
    assert result.written is not None
    code, report = pilot(tmp_path, result.written)

    # Then the version has the two lines, and the pilot accepts without a warning
    assert result.definition("R2") == definition(
        "<'R2'> Short :> Long",
        "attribute :>> longest default = 5.0;",
        "attribute pause : Real default = 2.0;",
    )
    assert (code, "ACCEPTED" in report, "WARNING" in report) == (0, True, False), report


@pytest.mark.req("REQ-WRT-015")
def test_tc_wrt_015_the_demand_forms_are_accepted(tmp_path: Path) -> None:
    """TC-WRT-015: all additions of the requirement model give text the pilot accepts.

    Example: two conditions, a conditional inside `not`, a version of a version.
    """
    # Given a model with all the forms
    result = translate(tmp_path, ALL_FORMS)
    assert (result.code, result.problems) == (0, [])
    assert result.written is not None

    # When the text is checked
    code, report = pilot(tmp_path, result.written)

    # Then it is accepted without a warning
    assert (code, "ACCEPTED" in report, "WARNING" in report) == (0, True, False), report


@pytest.mark.req("REQ-WRT-015")
def test_tc_wrt_015_the_pilot_rejects_a_bound_value_that_is_overridden(
    tmp_path: Path,
) -> None:
    """TC-WRT-015: the pilot can say no (TR-DEM-004).

    Example: the base value written `= 60.0` instead of `default = 60.0`.
    """
    # Given the accepted text with the base value bound with `=`
    result = translate(tmp_path, LONG + SHORT)
    bound = "attribute longest : Real = 60.0;"
    default = "attribute longest : Real default = 60.0;"
    assert result.written is not None and default in result.written

    # When it is checked
    code, report = pilot(tmp_path, result.written.replace(default, bound))

    # Then it is rejected
    assert code != 0
    assert "REJECTED" in report, report
