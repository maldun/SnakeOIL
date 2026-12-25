# SPDX-License-Identifier: MPL-2.0
"""A requirement that the overlay cannot write is an error (A-82, V-31).

The error is asserted by line, name and effect, with counter cases (TR-DEM-002).
The overlay runs a model only in a box: Linux and the program bwrap.
"""

import io
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay

from .test_translate_demand import line_of

CLOCK = (
    "from snakeoil import Part, attribute, requirement\n\n\n"
    "class Clock(Part):\n    limit: attribute[float]\n\n\n"
)
FUNCTION = (
    '@requirement(id="R1")\ndef positive(c: Clock) -> bool:\n    return c.limit > 0.0\n'
)
METHOD = (
    '@requirement(id="R1")\n'
    "class Long:\n"
    "    longest = 1.0\n\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.limit <= self.longest\n"
)
VERSION = (
    METHOD + '\n\n@requirement(id="R2")\nclass Stricter(Long):\n    longest = 0.5\n'
)
LAMBDA = (
    '@requirement(id="R1")\n'
    "class Low:\n"
    "    subject = Clock\n"
    "    constraint = lambda c: c.limit > 0.0\n"
)
# code that builds a part, so that there is a plain model to write
BUILD = (
    "\n\ndef build(name):\n"
    "    globals()[name] = type(\n"
    '        name, (Part,), {"__annotations__": {"v": attribute[float]}}\n'
    "    )\n\n\n"
    'for n in ("Bell",):\n    build(n)\n'
)


def plain(folder: Path, text: str) -> tuple[int, str, str | None]:
    """Exit code, messages and the plain model of `m.pyoil` with this text."""
    model, target = folder / "m.pyoil", folder / "m.pure.pyoil"
    model.write_text(text, encoding="utf-8")
    err = io.StringIO()
    code = overlay([str(model)], stderr=err)
    written = target.read_text(encoding="utf-8") if target.exists() else None
    return code, err.getvalue(), written


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize(
    ("body", "name", "at"),
    [
        (FUNCTION, "positive", "def positive"),
        (FUNCTION + BUILD, "positive", "def positive"),
        (METHOD, "Long", "def constraint"),
        (VERSION + BUILD, "Long", "def constraint"),
    ],
    ids=["function", "function and building code", "method with a value", "version"],
)
def test_tc_dgn_041_a_requirement_that_cannot_be_written(
    tmp_path: Path, body: str, name: str, at: str
) -> None:
    """TC-DGN-041: the requirement and its line are named, nothing is written.

    Example: `def positive(c: Clock) -> bool`, which the plain model would lose.
    """
    # Given a requirement in a form that the overlay cannot write
    text = CLOCK + body

    # When the overlay makes the plain model
    code, messages, written = plain(tmp_path, text)

    # Then it is an error at its line that names it, and there is no file
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, at)}' in messages
    assert f"'{name}'" in messages


@pytest.mark.req("REQ-DGN-041")
def test_tc_dgn_041_a_class_with_a_lambda_is_written(tmp_path: Path) -> None:
    """TC-DGN-041: counter case.

    Example: `constraint = lambda c: c.limit > 0.0` beside code that builds a part.
    """
    # Given / When
    code, messages, written = plain(tmp_path, CLOCK + LAMBDA + BUILD)

    # Then the plain model holds the requirement
    assert code == 0, messages
    assert written is not None
    assert 'id="R1"' in written


@pytest.mark.req("REQ-DGN-041")
def test_tc_dgn_041_the_requirement_of_an_imported_file(tmp_path: Path) -> None:
    """TC-DGN-041: counter case, an imported file is not written and loses nothing.

    Example: `parts.pyoil` with a requirement function, imported by `m.pyoil`.
    """
    # Given a requirement function in an imported file
    (tmp_path / "parts.pyoil").write_text(CLOCK + FUNCTION, encoding="utf-8")
    text = "from snakeoil import Part, attribute\nfrom parts import Clock\n"

    # When the overlay makes the plain model of the importing file
    code, messages, written = plain(tmp_path, text + BUILD)

    # Then it is written and still imports that file
    assert code == 0, messages
    assert written is not None
    assert "from parts import Clock" in written
