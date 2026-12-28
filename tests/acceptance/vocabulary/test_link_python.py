"""Checks that models with flows and links are ordinary Python (G-CONNECT.LINK).

Each model runs in a process of its own with the library of the tree under test
(TR-CON-018), and the real checkers read it with the project's settings (TR-CON-017).
"""

import re
from pathlib import Path

import pytest

from tests.acceptance.vocabulary.test_connect_python import check, run
from tests.helpers.connect_models import line_of
from tests.helpers.link_models import (
    DIRECTED_ARROW,
    LINKED_BY_TYPE,
    RUNNABLE,
    WITH_DEFINITION,
)


@pytest.mark.req("REQ-SYN-089")
@pytest.mark.req("REQ-LIB-044")
@pytest.mark.req("REQ-LIB-045")
@pytest.mark.req("REQ-LIB-047")
@pytest.mark.parametrize("name", sorted(RUNNABLE))
def test_tc_con_050_flows_and_links_run_as_python(tmp_path: Path, name: str) -> None:
    """TC-CON-050: each model runs without an exception.

    Example: `shaft_link = motor.shaft >> gearbox.shaft` is evaluated in the class body.
    """
    # Given the model as a file
    script = tmp_path / f"{name}.py"
    script.write_text(RUNNABLE[name])

    # When Python runs it
    result = run(script)

    # Then there is no exception
    assert (result.returncode, result.stderr) == (0, "")


def written(tmp_path: Path, name: str, source: str) -> Path:
    script = tmp_path / name / f"{name}.py"
    script.parent.mkdir()
    script.write_text(source)
    return script


@pytest.mark.req("REQ-SYN-090")
@pytest.mark.req("REQ-LIB-046")
@pytest.mark.req("REQ-LIB-047")
@pytest.mark.parametrize("name", sorted(RUNNABLE))
def test_tc_con_051_flows_and_links_pass_the_checkers(
    tmp_path: Path, name: str
) -> None:
    """TC-CON-051: ruff, mypy --strict, pyright and ty report nothing.

    Example: `self.gearbox.input_torque <= self.gearbox.max_torque` in a method.
    """
    # Given the model without a suppression
    source = RUNNABLE[name]
    assert "noqa" not in source
    assert "type: ignore" not in source
    script = written(tmp_path, name, source)

    # When the four checkers read it / Then there is no finding
    assert check(script.parent, script) == {}


@pytest.mark.req("REQ-SYN-090")
@pytest.mark.req("REQ-LIB-046")
def test_tc_con_051_the_checkers_see_the_arrow_between_values(tmp_path: Path) -> None:
    """TC-CON-051: the control: the arrow between values is reported (TR-CON-017).

    Example: `motor.torque >> gearbox.input_torque`.
    """
    # Given variant 4 written with the arrow
    script = written(tmp_path, "arrow", DIRECTED_ARROW)

    # When the checkers read it / Then the three type checkers report it
    found = check(script.parent, script)
    assert {"mypy", "pyright", "ty"} <= set(found), found


@pytest.mark.req("REQ-LIB-044")
@pytest.mark.req("REQ-LIB-045")
@pytest.mark.parametrize(
    ("source", "good", "bad", "snippet"),
    [
        (LINKED_BY_TYPE, "driving=motor", "drivin=motor", "speed_link = "),
        (WITH_DEFINITION, ", driven=gearbox.shaft)", ")", "shaft_link = "),
    ],
    ids=["unknown end", "end left out"],
)
def test_tc_con_052_the_checkers_see_wrong_ends_of_a_kind(
    tmp_path: Path, source: str, good: str, bad: str, snippet: str
) -> None:
    """TC-CON-052: mypy, pyright and ty report a wrong end at the line of the call.

    Example: `SpeedLink(drivin=motor.speed, driven=gearbox.input_speed)`.
    """
    # Given the corrected model has no finding
    control = written(tmp_path, "good", source)
    assert check(control.parent, control) == {}

    # And the model with the wrong end
    wrong = source.replace(good, bad)
    script = written(tmp_path, "bad", wrong)
    line = line_of(wrong, snippet)

    # When the checkers read it
    found = check(script.parent, script)

    # Then each type checker reports a finding at the line of the call
    for name in ("mypy", "pyright", "ty"):
        assert name in found, found
        assert re.search(rf":{line}(:|\b)", found[name]), (name, found[name])
