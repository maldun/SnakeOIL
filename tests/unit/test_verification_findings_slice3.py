"""Regression tests for the slice 3 verification finding F-5 (message details), amendment A-06.

Written first and seen red.
"""

import io
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.translate import main

HEADER = (
    "from snakeoil import Part, Port, In, attribute, requirement\n\n\n"
    "class Heater(Part):\n    power: Port[In, bool]\n\n\n"
    "class T(Part):\n    target: attribute[float]\n    heater: Heater\n\n\n"
)


def problems(source: str):
    diagnostics = Diagnostics()
    structure = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", structure, diagnostics)
    return diagnostics.problems


def constraint(expression: str) -> str:
    return (
        HEADER
        + f'@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: {expression}\n'
    )


@pytest.mark.req("REQ-RDR-009")
def test_f5_port_in_a_path_is_named_by_the_member() -> None:
    """F-5: a port at the end of a path is reported with the member name, not `Attribute`.

    Example: `t.heater.power` gives name `power` and says port.
    """
    (problem,) = problems(constraint("t.heater.power"))
    assert problem.name == "power"
    assert "port" in problem.message and "PortDecl" not in problem.message


@pytest.mark.req("REQ-RDR-009")
def test_f5_part_in_a_path_is_named_by_the_member() -> None:
    """F-5: a part usage at the end of a path is named `heater` and called a part.

    Example: `t.heater` gives name `heater` and says part.
    """
    # Given a constraint that ends at a part usage
    # When it is read
    (problem,) = problems(constraint("t.heater"))
    assert problem.name == "heater"
    assert "part" in problem.message and "PartUsage" not in problem.message


@pytest.mark.req("REQ-RDR-009")
def test_f5_unsupported_expression_is_named_by_its_source() -> None:
    """F-5: an unsupported expression is named by its source text, not the AST class.

    Example: `t.target ** 2 > 1` gives name `t.target ** 2`.
    """
    # Given a constraint with an unsupported operator
    # When it is read
    (problem,) = problems(constraint("t.target ** 2 > 1"))
    assert problem.name == "t.target ** 2"


@pytest.mark.req("REQ-RDR-006")
def test_f5_unsupported_statement_in_a_part_is_named_by_its_source() -> None:
    """F-5: an unsupported statement in a part is named by its source text, not `Expr`.

    Example: `print('x')` in a part gives name `print('x')`.
    """
    # Given a part with a call statement
    source = "from snakeoil import Part\n\n\nclass A(Part):\n    print('x')\n"
    diagnostics = Diagnostics()

    # When it is read
    read_source(source, "m.pyoil", diagnostics)

    # Then the problem is named by the statement
    (problem,) = diagnostics.problems
    assert problem.name == "print('x')"


@pytest.mark.req("REQ-WRT-005")
def test_f5_writer_warning_carries_the_file_name_given(tmp_path: Path) -> None:
    """F-5: the prose warning names the file as given to translate, not `<module>.pyoil`.

    Example: `sub/m.pyoil` is named with its folder.
    """
    # Given a model in a sub folder with a requirement that has prose
    model = tmp_path / "sub" / "m.pyoil"
    model.parent.mkdir()
    model.write_text(
        HEADER
        + '@requirement(id="R1")\nclass C:\n    """Prose."""\n\n    subject = T\n'
    )
    err = io.StringIO()

    # When it is translated
    main(
        [str(model), "-o", str(tmp_path / "o.sysml")], stdout=io.StringIO(), stderr=err
    )

    # Then the prose warning starts with the path as given
    warnings = [line for line in err.getvalue().splitlines() if "prose" in line]
    assert warnings and warnings[0].startswith(f"{model}:")


@pytest.mark.req("REQ-RQW-015")
@pytest.mark.parametrize(
    ("prose", "written"),
    [
        ("/*/", "/ * /"),
        ("*/*", "* / *"),
        ("/**/", "/ ** /"),
        ("a */ b /* c", "a * / b / * c"),
    ],
)
def test_verification_f1_no_comment_mark_survives_in_prose(
    prose: str, written: str
) -> None:
    """Amendments verification F-1: `/*/` used to become `/ */`, which ends the comment.

    Example: every place where a slash meets an asterisk gets a space.
    """
    from snakeoil.support.rendering import break_marks

    assert break_marks(prose) == written
    assert "/*" not in break_marks(prose) and "*/" not in break_marks(prose)


@pytest.mark.req("REQ-RQR-003")
def test_amendments_f2_blank_docstring_is_no_prose(tmp_path: Path) -> None:
    """Amendments verification F-2: a docstring of only blank lines gives no doc and no warning.

    Example: a docstring of three blank lines.
    """
    # Given a requirement whose docstring has only blank lines
    model = tmp_path / "m.pyoil"
    model.write_text(
        HEADER
        + '@requirement(id="R1")\nclass C:\n    """\n\n    \n    """\n\n    subject = T\n'
    )
    out, err = io.StringIO(), io.StringIO()

    # When it is translated
    main([str(model)], stdout=out, stderr=err)

    # Then there is no doc comment and no prose warning
    assert "doc" not in out.getvalue()
    assert "prose" not in err.getvalue()


@pytest.mark.req("REQ-RQR-028")
def test_a07_verification_f1_problems_of_one_class_are_in_line_order() -> None:
    """A-07 verification F-1: also inside one class and with a class nested in a class.

    Example: no id plus an unknown subject; a nested class plus a later bad constraint.
    """
    # Given a requirement with no id and an unknown subject
    first = "@requirement()\nclass A:\n    subject = Missing\n"
    # And a requirement with a nested requirement class and a later wrong constraint
    second = (
        '@requirement(id="R2")\nclass B:\n    subject = T\n'
        '    @requirement(id="R3")\n    class N:\n        subject = T\n'
        "    constraint = lambda t: t.nothing > 0\n"
    )

    # When they are read
    lines = [[p.line for p in problems(HEADER + body)] for body in (first, second)]

    # Then each list of problem lines is in ascending order
    assert all(found == sorted(found) and len(found) > 1 for found in lines), lines
