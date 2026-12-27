# SPDX-License-Identifier: MPL-2.0
"""Findings of the fourth verification of G-CONNECT.VALUE (F-25 to F-27, F-33)."""

import io
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay
from tests.helpers.connect_models import clean, problems, translate

HEAD = (
    "from snakeoil import (\n"
    "    Expression, Part, assert_constraint, attribute, usage,\n"
    ")\n\n\n"
)
BOX = HEAD + "class Box(Part):\n    speed: attribute[float]\n"
SCENE = HEAD + "@usage\nclass Scene(Part):\n    limit: attribute[float]\n\n"
METHOD = (
    "    @assert_constraint\n"
    "    def holds(self) -> bool:\n"
    "        return self.limit > 0.0\n"
)


def errors(folder: Path, source: str) -> list[str]:
    """The error messages of a model that must be refused."""
    result = translate(folder, source)
    assert (result.code, result.text) == (1, None), result.err
    return [message for _, kind, message in problems(result.err) if kind == "error"]


def method(*body: str) -> str:
    """A box with one relation in the longer form."""
    lines = "".join(f"        {line}\n" for line in body)
    return BOX + "\n    @assert_constraint\n    def holds(self) -> bool:\n" + lines


IN_CONTEXT = {
    "method": SCENE + METHOD,
    "named": SCENE + "    r = assert_constraint(lambda g: g.limit > 0.0)\n",
    "bare call": SCENE + "    assert_constraint(lambda g: g.limit > 0.0)\n",
    "formula": SCENE + "    x: attribute[float] = Expression(lambda g: g.limit)\n",
}


@pytest.mark.req("REQ-DGN-049")
@pytest.mark.parametrize("case", sorted(IN_CONTEXT))
def test_a_usage_context_takes_no_relation(tmp_path: Path, case: str) -> None:
    """F-25: each form in a `@usage` class is one error that says where it belongs.

    Example: a method under `@assert_constraint` was written as `{ true }`.
    """
    # Given the form in a context / When translated
    found = errors(tmp_path, IN_CONTEXT[case])

    # Then there is one error, and it names the part class
    (message,) = found
    assert "part class" in message


LIBRARY_NAMES = ["result", "that", "startShot", "subperformances"]


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize("name", LIBRARY_NAMES)
def test_a_name_of_the_constraint_itself(tmp_path: Path, name: str) -> None:
    """F-26: in a relation such a name means a feature of the constraint.

    Example: `a.result == a.first` compared the truth value of the constraint.
    """
    # Given a member of that name, read by a relation
    source = HEAD + f"class Box(Part):\n    {name}: attribute[float]\n"
    source += f"    assert_constraint(lambda g: g.{name} > 0.0)\n"

    # When translated / Then an error names it
    (message,) = errors(tmp_path, source)
    assert f"'{name}'" in message


@pytest.mark.req("REQ-SWR-067")
def test_such_a_name_is_free_outside_a_relation(tmp_path: Path) -> None:
    """F-26: a formula at a declaration is not affected.

    Example: `total: attribute[float] = Expression(lambda g: g.result)`.
    """
    # Given the name read by a declared formula only
    source = HEAD + "class Box(Part):\n    result: attribute[float]\n"
    source += "    total: attribute[float] = Expression(lambda g: g.result)\n"

    # When translated / Then it is written
    assert "attribute total : Real = result;" in clean(tmp_path, source)


@pytest.mark.req("REQ-SYN-077")
def test_a_docstring_of_a_relation_is_not_dropped_silently(tmp_path: Path) -> None:
    """F-27: the text is not written yet, so the run says so.

    Example: a docstring under `@assert_constraint`.
    """
    # Given a relation with a docstring
    source = method('"""It moves."""', "return self.speed > 0.0")

    # When translated
    result = translate(tmp_path, source)

    # Then it is written, with one warning about the docstring
    assert result.code == 0, result.err
    ((_, kind, message),) = problems(result.err)
    assert kind == "warning"
    assert "docstring" in message


@pytest.mark.req("REQ-SYN-077")
def test_several_asserts_are_all_demanded(tmp_path: Path) -> None:
    """F-33, P-4 and P-5: each `assert` is part of the relation, joined with `and`.

    Example: two plain asserts.
    """
    # Given two demands / When translated
    source = method("assert self.speed > 0.0", "assert self.speed < 9.0", "return True")
    text = clean(tmp_path, source)

    # Then both are written
    assert "assert constraint holds { speed > 0.0 and speed < 9.0 }" in text


@pytest.mark.req("REQ-SYN-077")
def test_an_unused_local_name_warns(tmp_path: Path) -> None:
    """F-33, P-7: a name that is written nowhere is reported.

    Example: `spare = self.speed`.
    """
    # Given an unused name / When translated
    source = method("spare = self.speed", "return self.speed > 0.0")
    result = translate(tmp_path, source)

    # Then there is a warning that names it
    ((_, kind, message),) = problems(result.err)
    assert (result.code, kind) == (0, "warning")
    assert "spare" in message


@pytest.mark.req("REQ-SYN-076")
def test_the_limit_of_parts_holds_for_a_lambda(tmp_path: Path) -> None:
    """F-33, P-6: a lambda above the limit is an error.

    Example: a limit of three parts.
    """
    # Given a limit below the size of the relation
    source = "from snakeoil import Part, assert_constraint, attribute, limits\n"
    source += "limits(max_parts=3)\n\n\nclass Box(Part):\n    a: attribute[float]\n"
    source += "    assert_constraint(lambda g: g.a + g.a + g.a > 0.0)\n"

    # When translated / Then it is refused
    assert errors(tmp_path, source)


@pytest.mark.req("REQ-SWR-070")
def test_a_name_that_is_a_word_of_sysml_is_quoted(tmp_path: Path) -> None:
    """F-33, P-11: the name of a relation is written like any member name.

    Example: `constraint = assert_constraint(...)`.
    """
    # Given a relation named like a word of SysML / When translated
    source = BOX + "    constraint = assert_constraint(lambda g: g.speed > 0.0)\n"

    # Then the name is quoted
    assert "assert constraint 'constraint' {" in clean(tmp_path, source)


SHAPES = {
    "other parameter": BOX
    + "\n    @assert_constraint\n"
    + "    def holds(box) -> bool:\n        return 1.0 > 0.0\n",
    "default": BOX + "    assert_constraint(lambda g=1: g.speed > 0.0)\n",
    "module function": BOX
    + "\n\n@assert_constraint\ndef holds(b: Box) -> bool:\n    return True\n",
}


REASONS = {
    "other parameter": "the parameter self",
    "default": "with one parameter",
    "module function": "stands in a part class",
}


@pytest.mark.req("REQ-DGN-049")
@pytest.mark.parametrize("case", sorted(SHAPES))
def test_another_shape_is_refused(tmp_path: Path, case: str) -> None:
    """F-33, P-13, P-14 and P-16: the shapes that the language does not define.

    Example: a method whose parameter is not called `self`.
    """
    # Given the shape / When translated
    found = errors(tmp_path, SHAPES[case])

    # Then an error gives the reason of this shape
    assert any(REASONS[case] in message for message in found), found


DECORATED = """from snakeoil import Part, assert_constraint, attribute


def make():
    class Box(Part):
        speed: attribute[float]

        @assert_constraint
        def moves(self) -> bool:
            return self.speed > 0.0

    globals()["Box"] = Box


make()
"""


@pytest.mark.req("REQ-DGN-050")
def test_the_overlay_stops_at_a_decorated_method(tmp_path: Path) -> None:
    """F-33, P-12: the decorator is the form too.

    Example: a method under `@assert_constraint` in a built class.
    """
    # Given building code with the decorator
    model = tmp_path / "m.pyoil"
    model.write_text(DECORATED)
    stderr = io.StringIO()

    # When the overlay runs / Then it stops, names the decorator and writes nothing
    assert overlay([str(model)], stderr=stderr) == 1, stderr.getvalue()
    assert "'assert_constraint'" in stderr.getvalue()
    assert not (tmp_path / "m.pure.pyoil").exists()
