"""Regression checks for the findings F-1 to F-5 of the A-20/A-21 re-verification.

Written before the fixes. F-1: no alias or comment names a context; F-2: a comment name
is compared after lowering like a usage; F-3: an import and a definition of one name;
F-4: an alias as the type of a derivation end; F-5: survivors of the mutation run.
"""

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import StructureModel
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, Derivation, Derived, Many, Original, Part, PortDef, Ref, Requirement,\n"
    "    comment, ref, usage,\n"
    ")\n"
    "from snakeoil.lib.isq import TorqueValue\n\n\n"
    "class A(Part): ...\n\n\n"
    "class R1(Requirement): ...\n\n\n"
    "x = A()\n\n\n"
)


def read(body: str) -> tuple[StructureModel, list[Problem]]:
    diagnostics = Diagnostics()
    model = read_source(HEADER + body, "m.pyoil", diagnostics)
    return model, diagnostics.problems


def errors(problems: list[Problem]) -> list[Problem]:
    return [p for p in problems if p.kind == "error"]


def test_f1_an_alias_of_a_context_is_an_error() -> None:
    """F-1: a context is written in lower case, so no alias may name it.

    Example: `B = C` after `@usage class C(Part)`.
    """
    # Given a context and an alias of it
    # When it is read
    model, problems = read("@usage\nclass C(Part):\n    x = ref(x)\n\n\nB = C\n")

    # Then one error naming C and no alias
    (error,) = errors(problems)
    assert "'C'" in error.message
    assert model.aliases == []


def test_f1_a_comment_about_a_context_is_an_error() -> None:
    """F-1: `comment("n", about=C)` for a context is an error.

    Example: the pilot cannot resolve `comment about C`.
    """
    # Given a context and a comment about it
    # When it is read
    model, problems = read(
        '@usage\nclass C(Part):\n    x = ref(x)\n\n\ncomment("n", about=C)\n'
    )

    # Then one error naming C and no comment
    (error,) = errors(problems)
    assert "'C'" in error.message
    assert model.comments == []


def test_f2_a_comment_name_and_a_context_name_that_differ_are_two_names() -> None:
    """F-2 (A-57): `c = comment(...)` and the context `C` are two names, no clash.

    Example: names are written as they are, so `c` and `C` do not meet.
    """
    # Given a context C and a named comment c
    # When it is read
    model, problems = read(
        '@usage\nclass C(Part):\n    x = ref(x)\n\n\nc = comment("n")\n'
    )

    # Then there is no error and the comment is kept
    assert errors(problems) == []
    assert len(model.comments) == 1


def test_f3_an_import_and_a_definition_of_one_name_is_an_error() -> None:
    """F-3: `from snakeoil.lib.isq import TorqueValue` with `class TorqueValue(Part)`.

    Example: strict mypy rejects the redefinition, the reader says so too.
    """
    # Given a definition with the name of an import
    # When it is read
    _, problems = read("class TorqueValue(Part): ...\n")

    # Then one error naming the name
    (error,) = errors(problems)
    assert "TorqueValue" in error.message and "import" in error.message


def test_f4_an_alias_as_the_type_of_a_derivation_end_is_named() -> None:
    """F-4: the message names the alias and says an alias is no type name.

    Example: `B = R1` and `b: Derived[B]`.
    """
    # Given a derivation whose Derived end is typed by an alias
    # When it is read
    _, problems = read(
        "B = R1\n\n\nclass D(Derivation):\n    a: Original[R1]\n    b: Derived[B]\n"
    )

    # Then one error with the alias and its rule, without the misleading consequence
    (error,) = errors(problems)
    assert "'B'" in error.message and "alias" in error.message
    assert "at least one Derived" not in error.message


def test_f5_an_alias_in_ref_many_and_conjugate_is_named() -> None:
    """F-5: `Ref[B]`, `Many[B]` and `Conjugate[B]` with an alias name the alias.

    Example: `drv: Ref[B]` with `B = A`.
    """
    # Given aliases of a part and a port definition used in three annotations
    body = (
        "class P(PortDef): ...\n\n\n"
        "B = A\nQ = P\n\n\n"
        "class V(Part):\n    one: Ref[B]\n    two: Many[B]\n    three: Conjugate[Q]\n"
    )

    # When it is read
    _, problems = read(body)

    # Then each error names the alias and says it is an alias
    found = errors(problems)
    assert len(found) == 3
    assert all("alias" in e.message for e in found)


def test_f5_a_relative_import_is_a_warning_even_with_an_allowed_name() -> None:
    """F-5: `from .snakeoil import x` is not the package snakeoil.

    Example: a relative import whose module starts with an allowed name.
    """
    # Given a relative import
    # When it is read
    _, problems = read("from .snakeoil import thing\n")

    # Then one warning
    warnings = [p for p in problems if p.kind == "warning"]
    assert len(warnings) == 1 and "import" in warnings[0].message


def test_f5_a_comment_end_inside_a_multi_line_doc_block_is_broken() -> None:
    """F-5: `*/` in a line of a multi-line docstring does not end the doc block.

    Example: a part docstring with `a */ b` in its second line.
    """
    # Given a part with a two-line docstring that holds `*/`
    source = 'from snakeoil import Part\n\n\nclass V(Part):\n    """First.\n\n    a */ b\n    """\n'
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)

    # When it is written
    text = write_structure(model, diagnostics)

    # Then no `*/` is inside the block and its last line closes it
    block = text.split("doc /*", 1)[1].split("*/", 1)[0]
    assert "a * / b" in block
