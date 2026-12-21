# SPDX-License-Identifier: MPL-2.0
"""Findings H-1, H-2 and M-3 of verification-report-a35.md: names that the writer let pass
and the pilot rejects or resolves to another element, and the 19 names that `perform`
accepts and the writer rejected (REQ-STR-043, REQ-SWR-066, REQ-SWR-067)."""

import io
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.translate import read_and_write

IMPORTS = (
    "from snakeoil import (\n"
    "    Action, Attribute, Conjugate, Derivation, Derived, In, Original, Out, Param,\n"
    "    Part, Port, PortDef, Requirement, attribute, connect, flow, perform, public_import,\n"
    "    ref, requirement, satisfy, usage,\n"
    ")\n"
    "from snakeoil.lib import isq\n\n\n"
)


def errors_of(source: str, tmp_path: Path) -> list[Problem]:
    """The errors of translating a model file."""
    file = tmp_path / "m.pyoil"
    file.write_text(IMPORTS + source, "utf-8")
    diagnostics = Diagnostics()
    read_and_write(file, diagnostics, io.StringIO())
    return [p for p in diagnostics.problems if p.kind == "error"]


def hides(source: str, tmp_path: Path, name: str) -> bool:
    """True if there is exactly one error, and it names `name`."""
    found = errors_of(source, tmp_path)
    assert len(found) <= 1, [p.message for p in found]
    return bool(found) and f"'{name}" in found[0].message


# Each place: a model for a name, a name the pilot resolves to the library there, and a
# name it does not (a name that hides in another place).
LAMP = "class Lamp(Part): ...\n\n\n"
PORT = "class MP(PortDef):\n    m: Port[Out, int]\n\n\n"
ACTION = "class A(Action):\n    class B(Action):\n        mp: Param[Out, int]\n\n\n"
PLACES = {
    "perform": (
        lambda n: (
            f"{PORT}{ACTION}{n} = A()\n\n\nclass Car(Part):\n    q: MP\n"
            f"    perform({n}.B, mp=q.m)  # noqa: F821\n"
        ),
        "start",
        "result",
    ),
    "ref": (
        lambda n: (
            f"{LAMP}{n} = Lamp()\n\n\n@usage\nclass Ctx(Part):\n    {n} = ref({n})\n"
        ),
        "start",
        "result",
    ),
    "interface": (
        lambda n: (
            f"{PORT}class Act(Action):\n    class P(Action):\n        o: Param[Out, int]\n\n"
            "    class Q(Action):\n        i: Param[In, int]\n\n    f = flow(P.o, Q.i)\n\n\n"
            f"{n} = Act()\n\n\nclass Room(Part):\n    class X(Part):\n        p: MP\n\n"
            "    class Y(Part):\n        p: Conjugate[MP]\n\n"
            f"    link = connect(X.p, Y.p, perform={n}.f)\n"
        ),
        "start",
        "result",
    ),
    "binding": (
        lambda n: (
            f"{PORT}{ACTION}a = A()\n\n\nclass Car(Part):\n    {n}: MP\n"
            f"    perform(a.B, mp={n}.m)  # noqa: F821\n"
        ),
        "start",
        "result",
    ),
    "type_part": (
        lambda n: f"class {n}(Part): ...\n\n\nclass Car(Part):\n    x: {n}\n",
        "start",
        "actors",
    ),
    "type_port": (
        lambda n: (
            f"class {n}(Attribute): ...\n\n\nclass MP(PortDef):\n    m: Port[Out, {n}]\n"
        ),
        "self",
        "start",
    ),
    "type_action": (
        lambda n: (
            f"class {n}(Attribute): ...\n\n\nclass Act(Action):\n"
            f"    class P(Action):\n        r: Param[Out, {n}]\n"
        ),
        "self",
        "result",
    ),
    "type_attribute": (
        lambda n: (
            f"class {n}(Attribute): ...\n\n\nclass V(Attribute):\n    x: attribute[{n}]\n"
        ),
        "self",
        "start",
    ),
    "subject_type": (
        lambda n: (
            f"class {n}(Part):\n    v: attribute[int]\n\n\n"
            '@requirement(id="R-1")\nclass R:\n    subject = ' + n + "\n\n"
            f"    @staticmethod\n    def constraint(t: {n}) -> bool:\n"
            "        return t.v > 0\n"
        ),
        "self",
        "start",
    ),
    "subject_name": (
        lambda n: (
            "class Th(Part):\n    v: attribute[int]\n\n\n"
            '@requirement(id="R-1")\nclass R:\n    subject = Th\n\n'
            f"    @staticmethod\n    def constraint({n}: Th) -> bool:\n"
            f"        return {n}.v > 0\n"
        ),
        "self",
        "start",
    ),
}


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize("place", sorted(PLACES))
def test_a_name_that_means_a_library_feature_there_is_an_error(
    place: str, tmp_path: Path
) -> None:
    """Each place of the writer asks its own set of names.

    Example: `start = Lamp()` and `ref(start)` in a usage context.
    """
    make, name, _other = PLACES[place]

    assert hides(make(name), tmp_path, name)


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize("place", sorted(PLACES))
def test_a_name_that_means_the_usage_there_is_no_error(
    place: str, tmp_path: Path
) -> None:
    """A name the pilot resolves to the model in this place stays allowed.

    Example: `result = A()` and `perform(result.B, ...)`; the pilot takes the usage.
    """
    make, name, other = PLACES[place]
    assert name != other

    assert errors_of(make(other), tmp_path) == []


@pytest.mark.req("REQ-SWR-067")
@pytest.mark.parametrize(
    "name", ["actors", "assumptions", "concerns", "constraints", "result", "that"]
)
def test_names_of_the_nineteen_stay_allowed_for_a_perform(
    name: str, tmp_path: Path
) -> None:
    """These names the pilot gives to the usage of a perform (M-3 of the A-35 report).

    Example: `result = A()` with `perform(result.B, mp=q.m)`.
    """
    make, _name, _other = PLACES["perform"]

    assert errors_of(make(name), tmp_path) == []


@pytest.mark.req("REQ-SWR-067")
def test_that_is_an_error_for_a_ref_but_not_for_a_perform(tmp_path: Path) -> None:
    """`that` is a feature of every part for `ref`, and the usage for `perform`.

    Example: `that = Lamp()` with `ref(that)` in a context.
    """
    # Given: a usage `that` as a ref in a context, and the same name in a perform
    ref, _a, _b = PLACES["ref"]
    perform, _c, _d = PLACES["perform"]

    # When: both are written
    ref_error = hides(ref("that"), tmp_path, "that")
    perform_errors = errors_of(perform("that"), tmp_path)

    # Then: the ref is an error and the perform is not
    assert ref_error
    assert perform_errors == []


DERIVATION = (
    "class Stop(Requirement): ...\n\n\nclass Go(Requirement): ...\n\n\n"
    "class Split(Derivation):\n    a: Original[Stop]\n    b: Derived[Go]\n\n\n"
    "%s\n\n\n"
    "lamp = Lamp()\n\n\n@usage\nclass Ctx(Part):\n"
    '    s = satisfy(Stop, by="lamp")\n    g = satisfy(Go, by="lamp")\n'
    "    d = Split(a=s, b=g)\n"
)
PACKAGE = {
    "scalar definition ScalarValues": (
        "class ScalarValues(Part): ...\n\n\nclass Room(Part):\n    n: attribute[int]\n",
        "ScalarValues",
    ),
    "derivation package RequirementDerivation": (
        DERIVATION % "class RequirementDerivation(Part): ...\n\n\n" + LAMP,
        "RequirementDerivation",
    ),
    "derivation name derivation": (
        DERIVATION % "class derivation(Part): ...\n\n\n" + LAMP,
        "derivation",
    ),
    "derivation name original": (
        DERIVATION % "class original(Part): ...\n\n\n" + LAMP,
        "original",
    ),
    "derivation name derive": (
        DERIVATION % "class derive(Part): ...\n\n\n" + LAMP,
        "derive",
    ),
    "alias Real": (
        f"{LAMP}Real = Lamp\n\n\nclass Room(Part):\n    n: attribute[float]\n",
        "Real",
    ),
    "alias ScalarValues": (
        f"{LAMP}ScalarValues = Lamp\n\n\nclass Room(Part):\n    n: attribute[int]\n",
        "ScalarValues",
    ),
    "ISQ with an alias": (
        "class ISQ(Part): ...\n\n\nTorque = isq.TorqueValue\n",
        "ISQ",
    ),
    "ISQ with a public import": (
        (
            "from snakeoil.lib.isq import TorqueValue\n\n\npublic_import(TorqueValue)\n\n\n"
            "class ISQ(Part): ...\n"
        ),
        "ISQ",
    ),
}


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize("case", sorted(PACKAGE))
def test_a_definition_may_not_take_the_name_of_a_package_the_model_uses(
    case: str, tmp_path: Path
) -> None:
    """The names of library packages, and of what the writer imports, stay free.

    Example: a class `ScalarValues` beside `attribute[int]`.
    """
    source, name = PACKAGE[case]

    assert hides(source, tmp_path, name)


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    "source",
    [
        "class ScalarValues(Part): ...\n",
        "class original(Part): ...\n",
        "class ISQ(Part): ...\n\n\nclass Room(Part):\n    n: attribute[int]\n",
    ],
)
def test_the_name_of_a_package_nobody_uses_stays_allowed(
    source: str, tmp_path: Path
) -> None:
    """A definition named like a package the model does not need hides nothing.

    Example: a class `original` in a model without a derivation.
    """
    assert errors_of(source, tmp_path) == []


@pytest.mark.req("REQ-SWR-067")
def test_a_port_definition_and_an_attribute_definition_ask_their_own_set(
    tmp_path: Path,
) -> None:
    """The type of a port member and of an attribute member use different sets.

    Example: a type `incomingTransfers` is an error in a port definition and free in an
    attribute definition (the pilot reads it as a feature only in the first).
    """
    # Given a type named like a feature that only a port member reads as a feature
    name = "incomingTransfers"
    port = f"class {name}(Attribute): ...\n\n\nclass MP(PortDef):\n    m: Port[Out, {name}]\n"
    attribute = f"class {name}(Attribute): ...\n\n\nclass V(Attribute):\n    x: attribute[{name}]\n"

    # When both models are translated
    in_port = hides(port, tmp_path, name)
    in_attribute = errors_of(attribute, tmp_path)

    # Then only the port definition is an error
    assert in_port
    assert in_attribute == []
