# SPDX-License-Identifier: MPL-2.0
"""Findings H-1, H-2, M-3 and L-1 of verification-report-a34.md: bodies and names the rule
of hidden names (REQ-STR-043, REQ-SWR-066, REQ-SWR-067) did not cover, and cases that
mutants of `writer/hiding.py` survived."""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, Derivation, Derived, In, Original, Out, Param, Part, Port,\n"
    "    PortDef, Requirement, State, StateMachine, attribute, perform, satisfy,\n"
    "    transition, usage,\n"
    ")\n"
    "from snakeoil.lib import isq\n\n\n"
    "class Stop(Requirement): ...\n\n\n"
    "class Go(Requirement): ...\n\n\n"
    "class Lamp(Part): ...\n\n\n"
    "lamp = Lamp()\n\n\n"
)


def errors_of(source: str) -> list[Problem]:
    """The errors of writing a model; the model itself must read without a problem."""
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    assert diagnostics.problems == []
    write_structure(model, diagnostics)
    return [p for p in diagnostics.problems if p.kind == "error"]


def one_error(body: str, name: str) -> Problem:
    """The one error of a body; it names `name`."""
    (error,) = errors_of(HEADER + body)
    assert f"'{name}" in error.message
    return error


@pytest.mark.req("REQ-STR-043")
@pytest.mark.parametrize(
    ("body", "name"),
    [
        (
            "class Real(Part): ...\n\n\nclass Room(Part):\n    s: attribute[float]\n",
            "Real",
        ),
        (
            "class Integer(Part): ...\n\n\nclass Room(Part):\n    n: attribute[int]\n",
            "Integer",
        ),
        (
            "class Boolean(Part): ...\n\n\nclass Room(Part):\n    b: attribute[bool]\n",
            "Boolean",
        ),
        (
            "class String(Part): ...\n\n\nclass Room(Part):\n    t: attribute[str]\n",
            "String",
        ),
        (
            (
                "class ISQ(Part): ...\n\n\nclass Room(Part):\n"
                "    t: attribute[isq.TorqueValue]\n"
            ),
            "ISQ",
        ),
        (
            "class Real(Attribute): ...\n\n\nclass Cell(Attribute):\n    s: attribute[float]\n",
            "Real",
        ),
        (
            "class Real(float):\n    pass\n\n\nclass Room(Part):\n    s: attribute[float]\n",
            "Real",
        ),
    ],
    ids=["Real", "Integer", "Boolean", "String", "ISQ", "attribute definition", "unit"],
)
def test_package_level_names_may_not_hide_library_types(body: str, name: str) -> None:
    """The package is a body: a definition named like a library type in use is an error.

    Example: `class Real(Part)` beside `attribute[float]`, which is written `Real`.
    """
    one_error(body, name)


@pytest.mark.req("REQ-STR-043")
@pytest.mark.parametrize(
    "body",
    [
        "class Real(Part): ...\n",
        "class ISQ(Part): ...\n\n\nclass Room(Part):\n    s: attribute[float]\n",
        "class Room(Part):\n    s: attribute[float]\n    t: attribute[int]\n",
    ],
    ids=["unused", "other library type used", "no definition of that name"],
)
def test_package_level_names_that_hide_nothing_are_accepted(body: str) -> None:
    """A definition named like a library type that the model does not use is fine.

    Example: `class Real(Part)` in a model without a float attribute.
    """
    assert errors_of(HEADER + body) == []


MACHINE = (
    "class Gx(Part):\n    k: attribute[bool]\n\n\n"
    "class Flow(StateMachine):\n    subject = Gx\n\n"
    "    class A(State):\n        initial = True\n\n    class B(State): ...\n\n"
)


def transition_named(name: str) -> str:
    """A machine whose only transition has this name."""
    return (
        f"{MACHINE}    @transition(A, B)\n    @staticmethod\n"
        f"    def {name}(g: Gx) -> bool:\n        return g.k\n"
    )


@pytest.mark.req("REQ-STR-043")
def test_a_transition_may_not_be_named_like_the_subject_type() -> None:
    """The transition would hide the type of the `ref` to the subject.

    Example: a transition `Gx` in a machine with the subject `Gx`.
    """
    one_error(transition_named("Gx"), "Gx")


@pytest.mark.req("REQ-STR-043")
def test_a_transition_with_another_name_is_accepted() -> None:
    """A transition with a name of its own hides nothing.

    Example: a transition `go` in a machine with the subject `Gx`.
    """
    assert errors_of(HEADER + transition_named("go")) == []


@pytest.mark.req("REQ-STR-043")
@pytest.mark.parametrize(
    ("ends", "name"),
    [
        ("    a: Original[Stop]\n    Go: Derived[Go]\n", "Go"),
        ("    Stop: Original[Stop]\n    b: Derived[Go]\n", "Stop"),
    ],
    ids=["derived", "original"],
)
def test_an_end_may_not_be_named_like_its_requirement(ends: str, name: str) -> None:
    """The end would hide the requirement that types it.

    Example: `Go: Derived[Go]` in a derivation definition.
    """
    error = one_error("class Split(Derivation):\n" + ends, name)

    assert "Split" in error.message


@pytest.mark.req("REQ-STR-043")
def test_ends_with_other_names_are_accepted() -> None:
    """Ends named differently from their requirements hide nothing.

    Example: ends `a` and `b` of a derivation from `Stop` to `Go`.
    """
    body = "class Split(Derivation):\n    a: Original[Stop]\n    b: Derived[Go]\n"

    assert errors_of(HEADER + body) == []


@pytest.mark.req("REQ-SWR-066")
def test_the_message_of_an_inherited_member_is_one_sentence() -> None:
    """L-1: the quotes of the message close where they open, the name is the member's.

    Example: `Lamp` inherited from `A` by `C`, which uses the type `Lamp`.
    """
    # Given: a general part with a member `Lamp`, and a part that uses the type `Lamp`
    body = "class A(Part):\n    Lamp: attribute[int]\n\n\nclass C(A):\n    x: Lamp\n"

    # When: it is written
    error = one_error(body, "Lamp")

    # Then: the message is balanced and names the general part
    assert error.message.count("'") % 2 == 0
    assert "inherited from 'A'" in error.message
    assert error.name == "Lamp"


@pytest.mark.req("REQ-SWR-066")
def test_a_member_inherited_through_two_levels_hides() -> None:
    """The rule looks through the whole chain of general parts, not only the first.

    Example: `Lamp` of `A`, used in `C`, which derives from `B`, which derives from `A`.
    """
    # Given: `Lamp` in A, and a part C two levels below it that uses the type `Lamp`
    body = (
        "class A(Part):\n    Lamp: attribute[int]\n\n\nclass B(A): ...\n\n\n"
        "class C(B):\n    x: Lamp\n"
    )

    # When / Then: one error names the part the member comes from
    assert "inherited from 'A'" in one_error(body, "Lamp").message


INTERFACE = (
    "from snakeoil import (\n    Action, Attribute, Conjugate, In, Out, Param, Part,\n"
    "    Port, PortDef, connect, flow,\n)\n\n\n"
    "class Req(Attribute): ...\n\n\n"
    "class RPort(PortDef):\n    r: Port[Out, Req]\n\n\n"
    "class Act(Action):\n    class P(Action):\n        r: Param[Out, Req]\n\n"
    "    class Q(Action):\n        r: In\n\n    f = flow(P.r, Q.r)\n\n\n"
    "act = Act()\n\n\n"
    "class Room(Part):\n    class A(Part):\n        p: RPort\n\n"
    "    class B(Part):\n        p: Conjugate[RPort]\n\n"
    "    act = connect(A.p, B.p, perform=act.f)\n"
)


@pytest.mark.req("REQ-SWR-066")
def test_an_interface_hides_the_action_usage_of_its_perform() -> None:
    """Only the interface refers to the action usage: the parts perform nothing.

    Example: an interface `act` with `perform=act.f` beside the action usage `act`.
    """
    (error,) = errors_of(INTERFACE)

    assert "'act'" in error.message


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    ("body", "name"),
    [
        (
            (
                "class V(Attribute):\n    ISQ: attribute[int]\n"
                "    t: attribute[isq.TorqueValue]\n"
            ),
            "ISQ",
        ),
        (
            "class P(PortDef):\n    Real: Port[Out, int]\n    x: Port[Out, float]\n",
            "Real",
        ),
        (
            "class V(Attribute):\n    Real: attribute[int]\n    s: attribute[float]\n",
            "Real",
        ),
    ],
    ids=["attribute definition", "port definition", "scalar"],
)
def test_a_library_type_in_a_definition_is_hidden_by_its_first_name(
    body: str, name: str
) -> None:
    """The first name of `ISQ::TorqueValue` is `ISQ`; a member of that name hides it.

    Example: `ISQ: attribute[int]` beside `attribute[isq.TorqueValue]`.
    """
    one_error(body, name)


@pytest.mark.req("REQ-SWR-066")
def test_every_hiding_member_of_a_body_is_reported_at_its_line() -> None:
    """A second hiding member in the same body gets its own error at its own line.

    Example: `Lamp` and `Cell` in one part, on consecutive lines.
    """
    # Given: two members of one part that each hide a type used beside them
    body = (
        "class Cell(Part): ...\n\n\n"
        "class Room(Part):\n    Lamp: attribute[int]\n    Cell: attribute[int]\n"
        "    x: Lamp\n    y: Cell\n"
    )
    first = (HEADER + body).split("\n").index("class Room(Part):") + 2

    # When: it is written
    found = errors_of(HEADER + body)

    # Then: one error for each, at the line of the member
    assert [(p.name, p.line) for p in found] == [("Lamp", first), ("Cell", first + 1)]


# --- features every part inherits from the library (H-1) ---

LIBRARY_FEATURES = ["start", "done", "self", "subparts", "timeSlices", "localClock"]


def satisfy_by(name: str) -> str:
    """A usage of this name and a context that satisfies a requirement by it."""
    return (
        f"{name} = Lamp()\n\n\n@usage\nclass Ctx(Part):\n"
        f'    s = satisfy(Stop, by="{name}")\n'
    )


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize("name", LIBRARY_FEATURES)
def test_a_satisfy_path_may_not_start_with_a_feature_of_the_library(name: str) -> None:
    """`start` in a part means `Parts::Part::start`, not the usage of the model.

    Example: `start = Lamp()` and `satisfy(Stop, by="start")` in a context.
    """
    # Given: a usage with the name of a library feature and a satisfy by it
    body = satisfy_by(name)
    line = (HEADER + body).split("\n").index(f'    s = satisfy(Stop, by="{name}")') + 1

    # When: it is written
    error = one_error(body, name)

    # Then: the error is at the satisfy and says where the name comes from
    assert "library" in error.message
    assert error.line == line


PERFORM = (
    "from snakeoil import Action, Attribute, Out, Param, Part, Port, PortDef, perform\n\n\n"
    "class Req(Attribute): ...\n\n\n"
    "class RPort(PortDef):\n    r: Port[Out, Req]\n\n\n"
    "class Act(Action):\n    class P(Action):\n        r: Param[Out, Req]\n\n\n"
    "%s = Act()\n\n\n"
    "class Room(Part):\n    p: RPort\n    perform(%s.P, r=p.r)  # noqa: F821\n"
)


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize(
    ("name", "hides"), [("start", True), ("done", True), ("act", False)]
)
def test_a_perform_may_not_name_a_feature_of_the_library(
    name: str, hides: bool
) -> None:
    """The usage of a perform means the inherited feature if it is named like one.

    Example: `perform(start.P, ...)` with the action usage `start`; `act` is fine.
    """
    found = errors_of(PERFORM % (name, name))

    assert [p.name for p in found] == ([name] if hides else [])


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize("name", ["parts", "items", "ports", "things", "lamps"])
def test_names_the_library_does_not_give_a_part_hide_nothing(name: str) -> None:
    """The pilot resolves these names to the package, so they stay allowed.

    Example: `parts = Lamp()` and `satisfy(Stop, by="parts")`.
    """
    assert errors_of(HEADER + satisfy_by(name)) == []
