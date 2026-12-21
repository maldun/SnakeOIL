"""Stand-in of IF-006: the requirement model of examples/thermostat.pyoil (lines counted by hand).

Does: gives the writer checks the requirements of the example without reading any file.
Does not: read a file, report problems, know any other model.
"""

from snakeoil.model import (
    Compare,
    Const,
    Implies,
    Path,
    RequirementDef,
    RequirementModel,
)

PROSE_1 = "Prose hint, not verified: the target stays below the sensor limit."
PROSE_2 = "Prose hint, not verified: the hysteresis is always greater than zero."


def example_requirements() -> RequirementModel:
    """The three requirements of the example; class lines 48, 59 and 67."""
    return RequirementModel(
        [
            RequirementDef(
                "REQ-T-001",
                "TargetBelowLimit",
                PROSE_1,
                "Thermostat",
                "t",
                Compare("<", Path(["target"]), Path(["sensor", "limit"])),
                False,
                48,
            ),
            RequirementDef(
                "REQ-T-002",
                "HysteresisPositive",
                PROSE_2,
                "Thermostat",
                "t",
                Compare(">", Path(["hysteresis"]), Const(0.0)),
                True,
                59,
            ),
            RequirementDef(
                "REQ-T-003",
                "WideHysteresisNeedsLowTarget",
                None,
                "Thermostat",
                "t",
                Implies(
                    Compare(">", Path(["hysteresis"]), Const(1.0)),
                    Compare("<", Path(["target"]), Const(20.0)),
                ),
                False,
                67,
            ),
        ]
    )
