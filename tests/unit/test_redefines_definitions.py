"""`redefines` compares definitions, not names (T-86, FB-01, REQ-IMP-018, 019)."""

from pathlib import Path

import pytest

from tests.helpers.import_models import (
    line_of,
    only_error,
    translate_set,
    translated,
)

HEAD = "from snakeoil import Part, attribute\n\n\n"
CARS = (
    HEAD
    + "class Engine(Part):\n    power: attribute[float]\n\n\n"
    + "class Car(Part):\n    engine: Engine\n\n\n"
    + "class Sport(Car):\n    speed: attribute[float]\n"
)


def top(imports: str, body: str) -> str:
    """A model with these imports and this body."""
    return f"{imports}from snakeoil import Part, redefines\n\n\n{body}"


@pytest.mark.req("REQ-IMP-019")
def test_a_general_type_two_files_away(tmp_path: Path) -> None:
    """The class of the value may stand above a class of another file.

    Example: Racer(Sport), Sport(Car) of cars.pyoil, `redefines(Car.engine)`.
    """
    # Given Sport and Car of another file
    body = "class Racer(Sport):\n    engine: Engine = redefines(Car.engine)\n"
    source = top("from cars import Car, Engine, Sport\n", body)

    # When the model is translated / Then the redefinition is in the result
    text = translated(tmp_path, {"cars": CARS, "m": source}, "m")
    assert "part engine : Engine redefines engine;" in text


@pytest.mark.req("REQ-IMP-025")
def test_the_class_of_the_value_has_to_be_imported(tmp_path: Path) -> None:
    """`redefines(Car.engine)` names Car, so Car needs its import.

    Example: only `from cars import Engine, Sport`.
    """
    # Given the same model without the import of Car
    body = "class Racer(Sport):\n    engine: Engine = redefines(Car.engine)\n"
    source = top("from cars import Engine, Sport\n", body)

    # When it is translated / Then the error says to import Car
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")
    message = only_error(result, "m", line_of(source, "redefines(Car"))
    assert "'Car' is in another file: import it to use its name" in message


@pytest.mark.req("REQ-IMP-018")
def test_an_own_class_with_the_name_of_a_general_type(tmp_path: Path) -> None:
    """An own class is not the general type of the same name in another file.

    Example: an own `Car` with `engine`; Racer(Sport) derives from the other Car.
    """
    # Given an own Car beside the Car above Sport
    body = "class Car(Part):\n    engine: Engine\n\n\n"
    body += "class Racer(Sport):\n    engine: Engine = redefines(Car.engine)\n"
    source = top("from cars import Engine, Sport\n", body)

    # When the model is translated / Then it is refused at the line of the value
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")
    message = only_error(result, "m", line_of(source, "redefines(Car"))
    assert "'Car.engine'" in message


@pytest.mark.req("REQ-IMP-018")
@pytest.mark.parametrize("value", ["Other.engine", "Sport.speed", "Racer.engine"])
def test_values_that_are_no_member_of_a_general_type(
    tmp_path: Path, value: str
) -> None:
    """A class that is not above, an attribute and the class itself are refused.

    Example: `redefines(Other.engine)`, where Racer does not derive from Other.
    """
    # Given a value that names no part member of a class above Racer
    body = "class Other(Part):\n    engine: Engine\n\n\n"
    body += f"class Racer(Sport):\n    engine: Engine = redefines({value})\n"
    source = top("from cars import Engine, Sport\n", body)

    # When the model is translated / Then it is refused at the line of the value
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")
    message = only_error(result, "m", line_of(source, "redefines(" + value))
    assert f"'{value}'" in message


@pytest.mark.req("REQ-SRD-070")
@pytest.mark.parametrize("general", ["Car", "Sport"])
def test_the_class_of_the_value_may_inherit_the_member(
    tmp_path: Path, general: str
) -> None:
    """Both classes name the same member, also if they are in another file (A-94).

    Example: `redefines(Sport.engine)`, where Sport inherits `engine` from Car.
    """
    # Given Sport and Car of another file, and the member named through one of them
    body = f"class Racer(Sport):\n    engine: Engine = redefines({general}.engine)\n"
    source = top("from cars import Car, Engine, Sport\n", body)

    # When the model is translated / Then the text is the same for both
    text = translated(tmp_path, {"cars": CARS, "m": source}, "m")
    assert "part engine : Engine redefines engine;" in text


@pytest.mark.req("REQ-SRD-070")
def test_an_inherited_member_that_is_no_part_is_refused(tmp_path: Path) -> None:
    """Inheriting an attribute of that name is not enough (A-94).

    Example: `redefines(Fast.speed)`, where Fast inherits the attribute `speed`.
    """
    # Given Fast, which inherits an attribute from Sport
    body = "class Fast(Sport): ...\n\n\n"
    body += "class Racer(Fast):\n    motor: Engine = redefines(Fast.speed)\n"
    source = top("from cars import Engine, Sport\n", body)

    # When the model is translated / Then it is refused at the line of the value
    result = translate_set(tmp_path, {"cars": CARS, "m": source}, "m")
    message = only_error(result, "m", line_of(source, "redefines(Fast"))
    assert "'Fast.speed'" in message


@pytest.mark.req("REQ-SRD-070")
def test_the_member_that_python_finds_decides(tmp_path: Path) -> None:
    """A nearer attribute hides the part of the same name further up (A-94, A-87).

    Example: `redefines(L.x)` with L(A, B), `x` an attribute in A and a part in B.
    """
    # Given L, for which Python finds the attribute of A and not the part of B
    source = (
        "from snakeoil import Part, attribute, redefines\n\n\n"
        "class Engine(Part): ...\n\n\n"
        "class A(Part):\n    x: attribute[float]\n\n\n"
        "class B(Part):\n    x: Engine\n\n\n"
        "class L(A, B): ...\n\n\n"
        "class M(L):\n    y: Engine = redefines(L.x)\n"
    )

    # When the model is translated / Then it is refused at the line of the value
    result = translate_set(tmp_path, {"m": source}, "m")
    message = only_error(result, "m", line_of(source, "redefines(L"))
    assert "'L.x'" in message
