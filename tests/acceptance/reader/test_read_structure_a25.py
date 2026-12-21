"""Checks of the structure reader for amendment A-25 (N-2, N-2.1, stage 1): attribute forms.

`@snakeoil.private` and the other class marks were read before A-24, which made them errors.
The expected model of an attribute form is that of the plain form, and the mark itself is
asserted too, so that both cannot be wrong together. Line numbers are those of the plain form.
"""

from collections.abc import Callable

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import StructureModel
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\n"
    "from snakeoil import (\n"
    "    Attribute, In, Part, Port, PortDef, State, StateMachine, abstract, attribute,\n"
    "    private, public, ref, requirement, usage,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
CONTEXT = "lamp = Lamp()\n\n\n@{mark}\nclass Case(Part):\n    lamp = ref(lamp)\n"
MACHINE = (
    "@{mark}\nclass Flow(StateMachine):\n    subject = Lamp\n\n"
    "    class Off(State):\n        initial = True\n"
)
LOW = (
    '@{mark}\n@requirement(id="R-1")\nclass Low:\n    subject = Lamp\n'
    "    constraint = lambda lamp: lamp.level < 9\n"
)


def read(body: str) -> tuple[StructureModel, list[Problem]]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    return model, diagnostics.problems


@pytest.mark.req("REQ-SRD-119")
@pytest.mark.parametrize(
    ("template", "mark", "is_set"),
    [
        (
            "@{mark}\nclass Box(Part):\n    pass\n",
            "abstract",
            lambda m: m.parts[-1].abstract,
        ),
        (
            "@{mark}\nclass Box(Part):\n    pass\n",
            "private",
            lambda m: m.parts[-1].visibility == "private",
        ),
        (
            "@{mark}\nclass Plug(PortDef):\n    x: Port[In, bool]\n",
            "private",
            lambda m: m.port_defs[-1].visibility == "private",
        ),
        (
            "@{mark}\nclass Data(Attribute):\n    pass\n",
            "public",
            lambda m: m.attribute_types[-1].visibility == "public",
        ),
        (CONTEXT, "usage", lambda m: [c.name for c in m.contexts] == ["Case"]),
    ],
    ids=["abstract part", "private part", "private port definition", "public", "usage"],
)
def test_tc_srd_124_the_attribute_form_counts_as_the_mark(
    template: str, mark: str, is_set: Callable[[StructureModel], bool]
) -> None:
    """TC-SRD-124: `@snakeoil.<mark>` is read like `@<mark>`.

    Example: `@snakeoil.private class Box(Part)` is a private part definition.
    """
    # Given the model with the plain mark and with its attribute form
    plain, _ = read(template.format(mark=mark))

    # When both are read
    model, problems = read(template.format(mark=f"snakeoil.{mark}"))

    # Then there is no problem, the mark is set and the model is the same
    assert problems == []
    assert is_set(model)
    assert model == plain


@pytest.mark.req("REQ-SRD-119")
@pytest.mark.parametrize(
    ("template", "mark", "name"),
    [
        ("@{mark}\nclass Volt(float):\n    pass\n", "private", "Volt"),
        ("@{mark}\nclass Volt(float):\n    pass\n", "usage", "Volt"),
        (
            "class Car(Part):\n    @{mark}\n    class Seat(Part):\n        pass\n",
            "private",
            "Seat",
        ),
        (MACHINE, "private", "Flow"),
        (MACHINE, "abstract", "Flow"),
        (LOW, "private", "Low"),
    ],
    ids=[
        "private unit type",
        "usage unit type",
        "private nested part",
        "private machine",
        "abstract machine",
        "private requirement class",
    ],
)
def test_tc_srd_124_a_misplaced_attribute_form_is_one_error(
    template: str, mark: str, name: str
) -> None:
    """TC-SRD-124: misplaced, the attribute form is reported like the plain one, once.

    Example: `@snakeoil.private` on a state machine is one error, not two.
    """
    # Given the misplaced plain mark / When it and its attribute form are read
    _, expected = read(template.format(mark=mark))
    _, problems = read(template.format(mark=f"snakeoil.{mark}"))

    # Then there is exactly one error, at the line of the plain form, naming the class
    assert len(problems) == 1
    assert [(p.kind, p.line) for p in problems] == [("error", expected[0].line)]
    assert name in f"{problems[0].message} [{problems[0].name}]"
