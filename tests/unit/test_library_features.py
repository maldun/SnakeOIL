# SPDX-License-Identifier: MPL-2.0
"""The table of library names (REQ-SWR-067): what is in it is written out here, apart from
the table, and the table is compared with the pilot (finding M-4 of verification-report-a35.md)."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from snakeoil.writer.library_constants import PLACES

ROOT = Path(__file__).resolve().parents[2]

# The names the pilot reads as the usage of the model in a `perform`, though a part
# inherits a feature of that name (verification-report-a35.md, M-3).
USAGE_IN_A_PERFORM = {
    "actors",
    "assumptions",
    "concerns",
    "constraints",
    "enclosedPerformances",
    "endShot",
    "innerSpaceOccurrences",
    "involvedObjects",
    "longerOccurrence",
    "performers",
    "result",
    "shorterOccurrence",
    "spaceBoundary",
    "stakeholders",
    "startShot",
    "subperformances",
    "subrequirements",
    "that",
    "thisPerformance",
}


@pytest.mark.req("REQ-SWR-067")
def test_the_names_of_a_perform_leave_out_the_nineteen() -> None:
    """A `perform` hides 71 of the 90 names of a `satisfy`; these 19 stay free.

    Example: `result = A()` with `perform(result.B, ...)`.
    """
    satisfy, perform = PLACES["satisfy"], PLACES["perform"]

    assert sorted(satisfy - perform - {"subj"}) == sorted(USAGE_IN_A_PERFORM)
    assert perform.isdisjoint(USAGE_IN_A_PERFORM)


@pytest.mark.req("REQ-SWR-067")
def test_a_ref_hides_the_names_of_a_perform_and_that() -> None:
    """The set of a `ref` has the 71 names of a `perform` and `that`.

    Example: `that = Lamp()` with `ref(that)` in a context.
    """
    assert PLACES["ref"] - PLACES["perform"] == {"that"}
    assert PLACES["perform"] <= PLACES["ref"]


@pytest.mark.req("REQ-SWR-067")
def test_an_interface_and_a_part_type_hide_what_a_perform_hides() -> None:
    """The pilot resolves the action of an interface and the type of a member like a perform.

    Example: `connect(X.p, Y.p, perform=start.f)` and `x: start`.
    """
    assert PLACES["interface"] == PLACES["perform"]
    assert PLACES["type_part"] == PLACES["perform"]


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize(
    ("place", "name", "hides"),
    [
        ("satisfy", "start", True),
        ("satisfy", "timeSlices", True),
        ("satisfy", "parts", False),
        ("satisfy", "items", False),
        ("perform", "done", True),
        ("perform", "that", False),
        ("ref", "that", True),
        ("binding", "self", True),
        ("binding", "subactions", True),
        ("binding", "result", False),
        ("type_port", "self", True),
        ("type_port", "start", False),
        ("type_attribute", "self", True),
        ("type_attribute", "start", False),
        ("type_action", "actors", False),  # one file at a time: accepted (A-57)
        ("subject_name", "result", True),
        ("subject_name", "start", False),
        ("subject_type", "parts", False),  # one file at a time: accepted (A-57)
        ("subject_type", "start", False),
    ],
)
def test_the_table_has_the_names_the_pilot_resolved(
    place: str, name: str, hides: bool
) -> None:
    """Names that the pilot resolved (A-34 and A-35 reports), written without the table.

    Example: `start` in a `satisfy` hides, `parts` does not.
    """
    assert (name in PLACES[place]) is hides


@pytest.mark.large
@pytest.mark.req("REQ-SWR-067")
@pytest.mark.skipif(
    shutil.which("podman") is None and shutil.which("docker") is None,
    reason="no container engine",
)
def test_the_table_is_what_the_pilot_resolves() -> None:
    """The probe of the pilot gives the table again, for every name of the libraries.

    Example: `python tools/probe_library_features.py --check` ends with 0.
    """
    # Given: the probe tool and the module of the table
    command = [
        sys.executable,
        str(ROOT / "tools" / "probe_library_features.py"),
        "--check",
    ]

    # When: the probe asks the pilot and compares
    done = subprocess.run(
        command, check=False, capture_output=True, text=True, timeout=3000
    )

    # Then: it ends with 0 and without a message
    assert (done.returncode, done.stderr[-500:]) == (0, "")
