# SPDX-License-Identifier: MPL-2.0
"""Members that a part inherits, through the translate command (A-87, stage 1).

Expected lines, messages and exit codes are written by hand from the requirement texts
(TR-DEM-001). Problems are asserted by kind, line, name and effect (TR-DEM-002); a
warning is counted (TR-CON-009). Each model is written into a folder of its own.
"""

import re
from pathlib import Path

import pytest

from tests.helpers.connect_models import line_of, only_error, problems, translate

BASE = "class G(Part):\n    mass: attribute[float]\n\n\nclass A(G): ...\n\n\n"


def constraint(member: str) -> str:
    """A requirement on `a.<member>`, where `A` inherits from `G`."""
    return (
        "from snakeoil import Part, attribute, requirement\n\n\n"
        + BASE
        + '@requirement(id="R1")\n'
        + "def light(a: A) -> bool:\n"
        + '    """The part is light."""\n'
        + f"    assert a.{member} < 1.0\n"
        + "    return True\n"
    )


GUARD = (
    "from snakeoil import Part, State, StateMachine, attribute, transition\n\n\n"
    + BASE
    + "class Weighing(StateMachine):\n"
    + "    subject = A\n\n"
    + "    class Heavy(State):\n"
    + "        initial = True\n\n"
    + "    class Light(State): ...\n\n"
    + "    @transition(Heavy, Light)\n"
    + "    @staticmethod\n"
    + "    def lighten(a: A) -> bool:\n"
    + "        return a.mass < 1.0\n"
)


@pytest.mark.req("REQ-SYN-075")
def test_tc_syn_075_inherited_members_in_constraints_and_guards(
    tmp_path: Path,
) -> None:
    """TC-SYN-075: a constraint and a guard read a member of the general class.

    Example: `assert a.mass < 1.0` with `mass` declared in `G` and `class A(G)`.
    """
    # Given a class `G` with `mass` and a class `A(G)`; a constraint and a guard on
    # `a.mass`, and a constraint on `a.weight`, which no class declares
    unknown = constraint("weight")

    # When the two good models are translated
    # (a guard is written from the subject reference of the machine, `_A` here, so
    # only the constraint keeps the name `a` of the parameter)
    for name, source, held in (
        ("constraint", constraint("mass"), r"\ba\.mass < 1\.0\b"),
        ("guard", GUARD, r"\.mass < 1\.0\b"),
    ):
        result = translate(tmp_path / name, source)

        # Then exit code 0, and the result holds the condition on `mass`
        assert result.code == 0, result.err
        assert result.text is not None
        assert re.search(held, result.text), result.text

    # And the third ends with exit code 1, writes no output, and reports one error
    # at that line naming `weight`
    line = line_of(unknown, "assert a.weight < 1.0")
    message = only_error(tmp_path / "unknown", unknown, line)
    assert re.search(r"\bweight\b", message), message


def two_general_classes(body: str) -> str:
    """`class A(K, L)` with the body, where `K` and `L` each have an attribute `x`."""
    return (
        "from snakeoil import Part, attribute\n\n\n"
        "class K(Part):\n    x: attribute[float]\n\n\n"
        "class L(Part):\n    x: attribute[float]\n\n\n"
        f"class A(K, L):{body}\n"
    )


@pytest.mark.req("REQ-DGN-045")
def test_tc_dgn_045_one_name_from_two_general_types(tmp_path: Path) -> None:
    """TC-DGN-045: a name inherited from two unrelated classes gives one warning.

    Example: `class A(K, L)` with `x` in `K` and in `L`.
    """
    # Given classes `K` and `L` with an attribute `x`, `class A(K, L)`, and the same
    # model with `x` also declared in `A`
    inherited = two_general_classes(" ...")
    declared = two_general_classes("\n    x: attribute[float]")

    # When each is translated
    warned = translate(tmp_path / "inherited", inherited)
    silent = translate(tmp_path / "declared", declared)

    # Then both end with exit code 0
    assert warned.code == 0, warned.err
    assert silent.code == 0, silent.err

    # And the first reports exactly one warning, at the line of `class A`, naming
    # `A`, `x`, `K` and `L`
    ((line, kind, message),) = problems(warned.err)
    assert (line, kind) == (line_of(inherited, "class A(K, L)"), "warning")
    for name in ("A", "x", "K", "L"):
        assert re.search(rf"\b{name}\b", message), message

    # And the second reports no message
    assert silent.err == ""
