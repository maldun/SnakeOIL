"""Stand-in: the structure model of examples/thermostat.pyoil (lines counted by hand).

Does: gives the requirement writer checks a structure without reading any file.
Does not: read a file or report problems.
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


def thermostat_structure() -> StructureModel:
    return StructureModel(
        module="thermostat",
        unit_types=[
            UnitType("Celsius", "float", 17, doc=["Temperature in degrees Celsius."])
        ],
        parts=[
            PartDef(
                "TemperatureSensor",
                21,
                [
                    AttributeDef("limit", "float", 30.0, 24),
                    PortDecl("reading", "out", "Celsius", 25),
                ],
                doc=["Measures the room temperature."],
            ),
            PartDef(
                "Heater",
                28,
                [
                    PortDecl("power_on", "in", "bool", 31),
                    SignaturePort("status", [("setpoint", "Celsius")], "Celsius", 34),
                ],
                doc=["Heats the room when switched on."],
            ),
            PartDef(
                "Thermostat",
                38,
                [
                    PartUsage("sensor", "TemperatureSensor", 41),
                    PartUsage("heater", "Heater", 42),
                    AttributeDef("target", "Celsius", None, 43),
                    AttributeDef("hysteresis", "float", 0.5, 44),
                ],
                doc=["Keeps the room at the target temperature."],
            ),
        ],
        doc=[
            "Room thermostat with requirements: an original example model of SnakeOIL."
        ],
    )
