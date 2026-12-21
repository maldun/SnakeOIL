"""Stand-in of IF-002: the structure model of the example, built from fixed data.

Does: gives the writer checks a structure model without reading any file.
Does not: read a file, report problems, know any other model.
"""

from snakeoil.model import (
    AttributeDef,
    PartDef,
    PartUsage,
    PortDecl,
    SignaturePort,
    StructureModel,
    UnitType,
)


def example_model() -> StructureModel:
    """The structure model of examples/thermostat_structure.pyoil (lines counted by hand)."""
    return StructureModel(
        module="thermostat_structure",
        unit_types=[
            UnitType("Celsius", "float", 7, doc=["Temperature in degrees Celsius."])
        ],
        parts=[
            PartDef(
                "TemperatureSensor",
                11,
                [PortDecl("reading", "out", "Celsius", 14)],
                doc=["Measures the room temperature."],
            ),
            PartDef(
                "Heater",
                17,
                [
                    PortDecl("power_on", "in", "bool", 20),
                    SignaturePort("status", [("setpoint", "Celsius")], "Celsius", 23),
                ],
                doc=["Heats the room when switched on."],
            ),
            PartDef(
                "Thermostat",
                27,
                [
                    PartUsage("sensor", "TemperatureSensor", 30),
                    PartUsage("heater", "Heater", 31),
                    AttributeDef("target", "Celsius", None, 32),
                    AttributeDef("hysteresis", "float", 0.5, 33),
                ],
                doc=["Keeps the room at the target temperature."],
            ),
        ],
        doc=["Room thermostat, structure only: an original example model of SnakeOIL."],
    )
