"""Regression checks for the findings F-1 to F-6 of the slice 9 verification.

Written before the fixes. F-1: a plain function call at module level stays a warning;
F-2: repeated names in the new forms; F-3: ends with a value and `@usage` on a class
without the base Part; F-4: an f-string docstring of a requirement class; F-6: the
survivors of the mutation run (quoting, docstring of a derivation, `ref` forms).
"""

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    DerivationDef,
    DerivationEnd,
    RequirementDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Attribute, Derivation, Derived, Original, Part, Requirement, ref, satisfy,\n"
    "    usage,\n"
    ")\n\n\n"
    "class A(Part): ...\n\n\n"
    "class Att(Attribute): ...\n\n\n"
    "class R1(Requirement): ...\n\n\n"
    "class R2(Requirement): ...\n\n\n"
    "class D(Derivation):\n    a: Original[R1]\n    b: Derived[R2]\n\n\n"
    "x = A(inner=A())\n\n\n"
)


def read(body: str, header: str = HEADER) -> tuple[StructureModel, list[Problem]]:
    diagnostics = Diagnostics()
    model = read_source(header + body, "m.pyoil", diagnostics)
    return model, diagnostics.problems


def kinds(problems: list[Problem], kind: str) -> list[Problem]:
    return [p for p in problems if p.kind == kind]


def test_f1_a_plain_function_call_at_module_level_stays_a_warning() -> None:
    """F-1: `y = helper(1)`, `y = int("3")` and `y = abstract(A)` are ignored with a warning.

    Example: only a call of a class name is read as a part usage.
    """
    # Given plain function calls at module level
    # When it is read
    model, problems = read('y = helper(1)\nz = int("3")\nw = abstract(A)\n')

    # Then three warnings, no error and no usage of those names
    assert kinds(problems, "error") == []
    assert len(kinds(problems, "warning")) == 3
    assert [u.name for u in model.usages] == ["x"]


def test_f1_other_definitions_and_aliases_are_no_part_usages() -> None:
    """F-1: a call of an attribute definition is a warning, of an alias an error naming the alias.

    Example: `y = Att()`; `B = A` then `z = B()`.
    """
    # Given a call of an attribute definition and a call of an alias
    # When it is read
    _, problems = read("B = A\ny = Att()\nz = B()\n")

    # Then the attribute call is a warning and the alias call one error naming the alias
    assert len(kinds(problems, "warning")) == 1
    (error,) = kinds(problems, "error")
    assert "alias" in error.message and "'B'" in error.message


def test_f2_a_derivation_end_name_is_used_once() -> None:
    """F-2: two ends with one name are an error.

    Example: `a: Original[R1]` and `a: Derived[R2]`.
    """
    # Given a derivation with a repeated end name
    model, problems = read(
        "class D2(Derivation):\n    a: Original[R1]\n    a: Derived[R2]\n"
    )

    # Then one error naming the class and the end; no definition D2
    (error,) = kinds(problems, "error")
    assert "D2" in error.message and "'a'" in error.message
    assert [d.name for d in model.derivation_defs] == ["D"]


def test_f2_a_nested_usage_name_is_used_once() -> None:
    """F-2: `A(a=A(), Aa=A())`-like repeats, also by case, are errors.

    Example: `y = A(brakes=A(), Brakes=A())` gives two `part brakes`.
    """
    # Given a usage with two nested usages of one SysML name
    model, problems = read("y = A(brakes=A(), Brakes=A())\n")

    # Then one error naming the usage; y is not in the model
    (error,) = kinds(problems, "error")
    assert "'y'" in error.message and "brakes" in error.message.lower()
    assert [u.name for u in model.usages] == ["x"]


def test_f2_a_derivation_end_is_bound_once() -> None:
    """F-2: a repeated keyword in a derivation use is an error.

    Example: `D(a=s1, a=s1, b=s2)`.
    """
    # Given a context with a derivation call that repeats a keyword (the AST keeps both)
    body = (
        "@usage\nclass C(Part):\n"
        '    s1 = satisfy(R1, by="x")\n'
        '    s2 = satisfy(R2, by="x")\n'
        "    D(a=s1, a=s1, b=s2)\n"
    )
    model, problems = read(body)

    # Then one error naming the keyword; no derivation use
    (error,) = kinds(problems, "error")
    assert "'a'" in error.message
    assert len(model.contexts[0].members) == 2


def test_f3_an_end_with_a_value_is_an_error() -> None:
    """F-3: `a: Original[R1] = None` is no end.

    Example: the value would vanish silently.
    """
    # Given an end with a value
    model, problems = read(
        "class D3(Derivation):\n    a: Original[R1] = None\n    b: Derived[R2]\n"
    )

    # Then one error naming the class; no definition D3
    (error,) = kinds(problems, "error")
    assert "D3" in error.message
    assert [d.name for d in model.derivation_defs] == ["D"]


def test_f3_a_usage_class_needs_the_base_part_alone() -> None:
    """F-3: `@usage` on a class with another base, two bases or a call is an error.

    Example: `@usage class C(Foo)`.
    """
    # Given three bad usage classes and a good one
    body = (
        "@usage\nclass C1(Foo): ...\n\n\n"
        "@usage\nclass C2(Part, A): ...\n\n\n"
        "@usage()\nclass C3(Part): ...\n\n\n"
        "@usage\nclass C4(Part): ...\n"
    )

    # When it is read
    model, problems = read(body)

    # Then one error each for C1 to C3, and only C4 is a context
    errors = kinds(problems, "error")
    assert [
        n in e.message for e, n in zip(errors, ("C1", "C2", "C3"), strict=True)
    ] == [
        True,
        True,
        True,
    ]
    assert [c.name for c in model.contexts] == ["C4"]


def test_f4_an_f_string_docstring_of_a_requirement_class_is_named() -> None:
    """F-4: the message says that an f-string is no docstring.

    Example: a class R3 derived from Requirement whose only statement is an f-string.
    """
    # Given a requirement class with an f-string as its only statement
    _, problems = read('class R3(Requirement):\n    f"""doc {x}"""\n')

    # Then one error that says f-string, not "has a member"
    (error,) = kinds(problems, "error")
    assert "f-string" in error.message


def test_f6_names_that_need_quotes_are_quoted_everywhere() -> None:
    """F-6: SysML keywords as names are quoted in every new place.

    Example: the end `end`, the usage `part`, the type `ref` of a usage.
    """
    # Given a model with SysML keywords as names in all new places
    model, problems = read(
        "class Ref(Part): ...\n\n\n"
        "class Req(Requirement): ...\n\n\n"
        "class D4(Derivation):\n    end: Original[Req]\n    part: Derived[Req]\n\n\n"
        "ref_ = Ref(satisfy=Ref())\n\n\n"
        "@usage\nclass Ctx(Part):\n"
        '    ref = satisfy(Req, by="ref_.satisfy")\n'
        '    other = satisfy(Req, by="ref_")\n'
        "    D4(end=ref, part=other)\n"
    )
    assert kinds(problems, "error") == []

    # When it is written
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)

    # Then the keywords are quoted
    assert "end #original 'end' : Req;" in text
    assert "end #derive 'part' : Req;" in text
    assert "satisfy requirement 'ref' : Req by ref_.'satisfy';" in text
    assert "end 'end' ::> 'ref';" in text
    assert "end 'part' ::> other;" in text


def test_f6_the_documentation_of_a_derivation_is_written() -> None:
    """F-6: a derivation definition with documentation has a doc block.

    Example: `doc /* A derivation. */` inside the connection definition.
    """
    # Given a hand-made model with documentation on a derivation definition
    model = StructureModel(
        "m",
        requirement_defs=[RequirementDecl("R1", 1)],
        derivation_defs=[
            DerivationDef(
                "D",
                [DerivationEnd("a", "original", "R1", 2)],
                1,
                ["A derivation."],
            )
        ],
    )

    # When it is written
    text = write_structure(model, Diagnostics())

    # Then the doc block follows the head
    assert (
        "    #derivation connection def D {\n"
        "        doc /* A derivation. */\n"
        "        end #original a : R1;\n"
    ) in text


def test_f6_ref_forms() -> None:
    """F-6: `x = ref(y)` and a reference to a part class are errors.

    Example: `x = ref(y)`; `A = ref(A)` where A is a part class.
    """
    # Given a context with three bad references
    body = (
        "@usage\nclass C(Part):\n    p = ref(x)\n    A = ref(A)\n    q = ref(nothing)\n"
    )

    # When it is read
    _, problems = read(body)

    # Then three errors
    assert len(kinds(problems, "error")) == 3


def test_f6_a_context_class_is_no_part_to_call() -> None:
    """F-6: calling a `@usage` class makes no usage; `@requirement` with Requirement is left alone.

    Example: `y = C()` after `@usage class C(Part)`.
    """
    # Given a context, a call of it and a marked requirement class
    body = (
        "@usage\nclass C(Part): ...\n\n\n"
        "y = C()\n\n\n"
        '@requirement(id="REQ-1")\nclass M(Requirement):\n    subject = A\n'
    )

    # When it is read
    model, problems = read(body, "from snakeoil import requirement\n" + HEADER)

    # Then the call is not a usage and the marked class is no requirement definition
    assert "y" not in [u.name for u in model.usages]
    assert "M" not in [r.name for r in model.requirement_defs]
    assert [p.name for p in kinds(problems, "error")] in (["y"], ["C"], [])


def test_f6_module_usage_connect_is_still_reported_as_connect() -> None:
    """F-6: `link = connect(...)` at module level keeps its own message.

    Example: `connect(...) must be inside a part class`.
    """
    # Given a module-level connect call
    _, problems = read(
        "link = connect(A.p, A.q)\n", "from snakeoil import connect\n" + HEADER
    )

    # Then the message is the connect message
    assert any(
        "connect(...) must be inside a part class" in p.message for p in problems
    )


def test_f6_a_usage_with_a_part_type_that_needs_quotes() -> None:
    """F-6: the type of a usage is quoted.

    Example: a part class named `part` is not possible, a usage type `Ref` is fine; quote only
    if the SysML name needs it.
    """
    # Given a hand-made model with a usage typed by a keyword and a context named like one
    model = StructureModel(
        "m",
        usages=[UsageDecl("a", "end", 1)],
        contexts=[UsageContext("Ref", 2, [])],
    )

    # When it is written
    text = write_structure(model, Diagnostics())

    # Then both are quoted
    assert "part a : 'end';" in text
    assert "part 'ref' {" in text
