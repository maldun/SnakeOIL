"""The small lamp model of the A-23 translation checks, and a helper that translates."""

import io
from pathlib import Path

from snakeoil.translate import main

LAMP = """from snakeoil import In, Part, Port, attribute, port


class Celsius(float):
    pass


class Sensor(Part):
    max_value: attribute[Celsius]


class Heater(Part):
    sensor: Sensor
    count: attribute[int]
    gain: attribute[float]
    active: attribute[bool]
    label: attribute[str]
    power_on: Port[In, bool]

    @port
    def status(self, setpoint: Celsius) -> Celsius:
        raise NotImplementedError
"""

UNDEFINED = """from snakeoil import Part, attribute


class Lamp(Part):
    level: Brightness
"""


def run(source: str, folder: Path, name: str = "lamp") -> tuple[int, str, str]:
    """Translate the source as <folder>/<name>.pyoil; return code, output and messages."""
    model = folder / f"{name}.pyoil"
    model.write_text(source, encoding="utf-8")
    out, err = io.StringIO(), io.StringIO()
    code = main([str(model)], stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


def block(text: str, head: str) -> list[str]:
    """The stripped lines inside the package element whose first line is `head {`."""
    lines = text.splitlines()
    start = lines.index(f"    {head} {{")
    end = lines.index("    }", start)
    return [line.strip() for line in lines[start + 1 : end]]
