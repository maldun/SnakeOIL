"""A definition of another file has to be imported to be named (T-85, REQ-IMP-025)."""

from pathlib import Path

import pytest

from tests.helpers.import_models import line_of, translate_set, translated

CARS = """from snakeoil import Part, attribute


class Engine(Part):
    power: attribute[float]


class Car(Part):
    engine: Engine
"""
HEAD = "from cars import {}\nfrom snakeoil import {}\n\n\n"
TRUCK = "class Truck(Car): ...\n\n\n"

USES = {
    "constraint method": (
        "requirement",
        (
            '@requirement(id="R")\nclass Strong:\n    """Strong."""\n\n'
            "    def constraint(self, e: Engine) -> bool:\n        return e.power > 1.0\n"
        ),
    ),
    "reference": ("Part, Ref", "class Garage(Part):\n    spare: Ref[Engine]\n"),
    "many": ("Many, Part", "class Garage(Part):\n    spares: Many[Engine]\n"),
    "attribute": (
        "Part, attribute",
        "class Garage(Part):\n    spare: attribute[Engine]\n",
    ),
}


@pytest.mark.req("REQ-IMP-025")
@pytest.mark.parametrize("use", sorted(USES))
def test_a_use_of_a_name_that_is_not_imported(tmp_path: Path, use: str) -> None:
    """Every place that names a part of another file needs its import.

    Example: `spare: Ref[Engine]` with only `from cars import Car`.
    """
    # Given a model that names Engine but imports only Car
    names, body = USES[use]
    source = HEAD.format("Car", names) + TRUCK + body

    # When it is translated
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")

    # Then there is one error, at the line of the name
    ((problem),) = [p for p in result.problems if p.kind == "error"]
    assert (problem.file, problem.line) == ("m.pyoil", line_of(source, "Engine"))
    assert "'Engine'" in problem.message
    assert (result.code, result.results) == (1, {})


@pytest.mark.req("REQ-IMP-025")
@pytest.mark.parametrize(
    "body",
    [
        (
            '@requirement(id="R")\ndef r(e: Engine) -> bool:\n'
            '    """Strong."""\n    return e.power > 1.0\n'
        ),
        (
            '@requirement(id="R")\nclass Strong:\n    """Strong."""\n\n'
            "    subject = Engine\n    constraint = lambda e: e.power > 1.0\n"
        ),
        (
            "class Flow(StateMachine):\n    subject = Engine\n\n"
            "    class Off(State):\n        initial = True\n"
        ),
    ],
    ids=["parameter", "requirement subject", "machine subject"],
)
def test_the_message_says_what_to_do(tmp_path: Path, body: str) -> None:
    """The three places that accepted such a name tell the author to import it.

    Example: "'Engine' is in another file: import it to use its name".
    """
    # Given a use of Engine without its import
    source = HEAD.format("Car", "State, StateMachine, requirement") + TRUCK + body

    # When the model is translated / Then the message says how to correct it
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")
    assert "'Engine' is in another file: import it to use its name" in result.err


@pytest.mark.req("REQ-IMP-025")
def test_an_own_class_of_that_name_is_meant(tmp_path: Path) -> None:
    """A file may have a class with a name that a reachable file has too.

    Example: an own `Engine` with `mass`, beside the `Engine` of cars.pyoil.
    """
    # Given an own Engine, and Car of the file that has another Engine
    source = HEAD.format("Car", "Part, attribute, requirement") + TRUCK
    source += "class Engine(Part):\n    mass: attribute[float]\n\n\n"
    source += '@requirement(id="R")\ndef light(e: Engine) -> bool:\n'
    source += '    """Light."""\n    return e.mass < 1.0\n'

    # When the model is translated / Then the requirement means the own class
    text = translated(tmp_path, {"cars": CARS, "m": source}, "m")
    assert "subject e : Engine;" in text
    assert "e.mass < 1.0" in text


@pytest.mark.req("REQ-SRD-052")
def test_an_unknown_subject_is_reported_at_the_machine(tmp_path: Path) -> None:
    """A subject that no file has is an error at the machine, as before.

    Example: `subject = Nothing` in `class Flow(StateMachine)`.
    """
    # Given a machine with an unknown subject
    source = HEAD.format("Car", "State, StateMachine") + TRUCK
    source += "class Flow(StateMachine):\n    subject = Nothing\n\n"
    source += "    class Off(State):\n        initial = True\n"

    # When the model is translated / Then the error is at the class
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")
    ((problem),) = [p for p in result.problems if p.kind == "error"]
    assert problem.line == line_of(source, "class Flow")
