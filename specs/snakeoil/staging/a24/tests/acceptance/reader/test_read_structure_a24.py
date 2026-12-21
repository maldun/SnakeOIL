"""Checks of the structure reader for amendment A-24 (N-2, N-2.1, stage 1): lost constructs.

Finding G-1 of the second verification of G-MVP: decorators and class keywords the language
does not define were ignored without a message. Sources are small complete files; expected
line numbers are found with `line_of`. Problems are asserted by kind, line and names.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from typing import final\n\n"
    "import snakeoil\n"
    "from snakeoil import (\n"
    "    Action, Attribute, Derivation, Derived, In, Original, Part, Port, PortDef,\n"
    "    Requirement, abstract, attribute, on_entry, port, private, public, ref, usage,\n"
    ")\n\n\n"
)
LAMP = "class Lamp(Part):\n    on: attribute[bool]\n\n\n"
NEEDS = "class Need(Requirement):\n    pass\n\n\n"
TRACE = "    a: Original[Need]\n    b: Derived[Need]\n"
CONTEXT = LAMP + "lamp = Lamp()\n\n\n"
# kind -> (text before the marked class, the class itself, its name)
KINDS = {
    "part": ("", "class Box(Part):\n    pass\n", "Box"),
    "unit type": ("", "class Volt(float):\n    pass\n", "Volt"),
    "attribute definition": ("", "class Data(Attribute):\n    pass\n", "Data"),
    "port definition": ("", "class Plug(PortDef):\n    x: Port[In, bool]\n", "Plug"),
    "action": ("", "class Go(Action):\n    pass\n", "Go"),
    "requirement definition": ("", "class Safe(Requirement):\n    pass\n", "Safe"),
    "derivation": (NEEDS, "class Trace(Derivation):\n" + TRACE, "Trace"),
    "usage context": (CONTEXT, "class Case(Part):\n    lamp = ref(lamp)\n", "Case"),
}


def read(body: str) -> tuple[list[Problem], str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    return diagnostics.problems, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def found(problems: list[Problem]) -> list[tuple[str, int]]:
    return [(p.kind, p.line) for p in problems]


def names(problem: Problem, *words: str) -> bool:
    text = f"{problem.message} [{problem.name}]"
    return all(word in text for word in words)


def marked(kind: str, decorator: str) -> str:
    before, text, _ = KINDS[kind]
    mark = "@usage\n" if kind == "usage context" else ""
    return before + f"{decorator}\n{mark}{text}"


@pytest.mark.req("REQ-SRD-109")
@pytest.mark.parametrize("kind", KINDS)
def test_tc_srd_114_an_unknown_class_decorator_is_an_error(kind: str) -> None:
    """TC-SRD-114: `@final` is defined for no class kind.

    Example: `@final` above `class Volt(float):` is one error at that line.
    """
    # Given a class of the kind marked @final / When it is read
    problems, source = read(marked(kind, "@final"))

    # Then one error at the decorator line names the class and the decorator
    assert found(problems) == [("error", line_of(source, "@final\n"))]
    assert names(problems[0], KINDS[kind][2], "final")


@pytest.mark.req("REQ-SRD-109")
@pytest.mark.parametrize(
    ("body", "snippet", "words"),
    [
        (
            "class Car(Part):\n    @final\n    class Seat(Part):\n        pass\n",
            "    @final",
            ("Seat", "final"),
        ),
        (
            "class Go(Action):\n    @final\n    class Step(Action):\n        pass\n",
            "    @final",
            ("Step", "final"),
        ),
        (
            "@snakeoil.private\nclass Box(Part):\n    pass\n",
            "@snakeoil.private",
            ("Box", "private"),
        ),
        (
            "@on_entry\nclass Box(Part):\n    pass\n",
            "@on_entry\n",
            ("Box", "on_entry"),
        ),
    ],
    ids=["nested part", "nested action", "attribute form", "mark of another place"],
)
def test_tc_srd_114_nested_classes_and_misplaced_forms(
    body: str, snippet: str, words: tuple[str, str]
) -> None:
    """TC-SRD-114: nested classes and forms that are not defined are errors too.

    Example: `@snakeoil.private` on a part is one error naming Box.
    """
    # Given such a class / When it is read
    problems, source = read(body)

    # Then one error at the decorator line names class and decorator
    assert found(problems) == [("error", line_of(source, snippet))]
    assert names(problems[0], *words)


@pytest.mark.req("REQ-SRD-109")
@pytest.mark.parametrize(
    "body",
    [
        "@abstract\n@private\nclass Box(Part):\n    pass\n",
        "@public\nclass Data(Attribute):\n    pass\n",
        marked("usage context", "# a context"),
    ],
    ids=["abstract private part", "public attribute definition", "usage context"],
)
def test_tc_srd_114_defined_decorators_are_no_problem(body: str) -> None:
    """TC-SRD-114: counter cases, the defined marks stay silent.

    Example: `@abstract @private class Box(Part)`.
    """
    # Given a class with defined marks / When it is read
    problems, _ = read(body)

    # Then there is no problem
    assert found(problems) == []


@pytest.mark.req("REQ-SRD-110")
@pytest.mark.parametrize("kind", KINDS)
def test_tc_srd_115_a_class_keyword_is_an_error(kind: str) -> None:
    """TC-SRD-115: `metaclass=type` is reported for every class kind, once.

    Example: `class Box(Part, metaclass=type):` is one error at that line.
    """
    # Given a class of the kind with a keyword
    before, text, name = KINDS[kind]
    head, rest = text.split("):", 1)
    mark = "@usage\n" if kind == "usage context" else ""
    body = before + f"{mark}{head}, metaclass=type):{rest}"

    # When it is read
    problems, source = read(body)

    # Then one error at the class line names the class
    assert found(problems) == [("error", line_of(source, "metaclass=type"))]
    assert names(problems[0], name)
    # And names the keyword (actions had their own message before this rule)
    if kind != "action":
        assert names(problems[0], "metaclass")


@pytest.mark.req("REQ-SRD-111")
def test_tc_srd_116_an_extra_decorator_on_a_port_method_is_an_error() -> None:
    """TC-SRD-116: only `port` is defined for a port method.

    Example: `@final` above `@port` on `status`.
    """
    # Given a port method with a second decorator
    body = (
        "class Box(Part):\n    @final\n    @port\n"
        "    def status(self) -> int:\n        raise NotImplementedError\n"
    )

    # When it is read
    problems, source = read(body)

    # Then one error at the decorator line names the method and the decorator
    assert found(problems) == [("error", line_of(source, "    @final"))]
    assert names(problems[0], "status", "final")
