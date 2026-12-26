"""Check of the statements of the OMG example `2a-Parts Interconnection` (TC-CON-025).

The expected statements are found in the fetched file of the pinned release before they
are compared (TR-CON-011); a missing file fails the check.
"""

import re
import tomllib
from pathlib import Path

import pytest
from tests.helpers.connect_models import line_of, problems, translate

ROOT = Path(__file__).resolve().parents[3]
ORIGINAL = (
    "sysml/src/validation/02-Parts Interconnection/2a-Parts Interconnection.sysml"
)

BINDS = [
    "bind fuelCmdPort = engine.fuelCmdPort;",
    "bind shaftPort_d = differential.shaftPort_d;",
]
ENDS = [
    ("engine.drivePwrPort", "transmission.clutchPort"),
    ("transmission.shaftPort_a", "rearAxleAssembly.shaftPort_d"),
]

# The two interfaces of the model: the statement, its ends and their port definitions.
WARNED = [
    (
        "engine_to_transmission = connect(",
        (*ENDS[0], "DrivePwrPort", "ClutchPort"),
    ),
    ("driveshaft = connect(", (*ENDS[1], "ShaftPort_a", "ShaftPort_d")),
]

# The parts and ports the four statements need, under the names of the original.
MODEL = """\
from snakeoil import Conjugate, Out, Part, Port, PortDef, bind, connect


class FuelCmdPort(PortDef):
    signal: Port[Out, float]


class DrivePwrPort(PortDef):
    signal: Port[Out, float]


class ClutchPort(PortDef):
    signal: Port[Out, float]


class ShaftPort_a(PortDef):
    signal: Port[Out, float]


class ShaftPort_d(PortDef):
    signal: Port[Out, float]


class Engine(Part):
    fuelCmdPort: FuelCmdPort = FuelCmdPort()
    drivePwrPort: DrivePwrPort


class Transmission(Part):
    clutchPort: Conjugate[ClutchPort]
    shaftPort_a: ShaftPort_a


class Differential(Part):
    shaftPort_d: ShaftPort_d = ShaftPort_d()


class RearAxleAssembly(Part):
    shaftPort_d: ShaftPort_d = ShaftPort_d()
    differential: Differential = Differential()
    bind(shaftPort_d, differential.shaftPort_d)


class Vehicle(Part):
    fuelCmdPort: FuelCmdPort = FuelCmdPort()
    engine: Engine = Engine()
    transmission: Transmission = Transmission()
    rearAxleAssembly: RearAxleAssembly = RearAxleAssembly()
    bind(fuelCmdPort, engine.fuelCmdPort)
    engine_to_transmission = connect(engine.drivePwrPort, transmission.clutchPort)
    driveshaft = connect(transmission.shaftPort_a, rearAxleAssembly.shaftPort_d)
"""


def original() -> str:
    tag = tomllib.loads((ROOT / "tools" / "pins.toml").read_text())["examples_tag"]
    path = ROOT / "third_party" / "omg-examples" / tag / ORIGINAL
    assert path.is_file(), f"fetch the examples first: {path} is missing"
    return path.read_text("utf-8")


@pytest.mark.req("REQ-STR-044")
@pytest.mark.req("REQ-SYN-072")
@pytest.mark.req("REQ-DGN-044")
def test_tc_con_025_the_statements_of_the_omg_example(tmp_path: Path) -> None:
    """TC-CON-025: the two binds and the two interface ends are as in the original.

    Example: `bind fuelCmdPort = engine.fuelCmdPort;`.
    """
    # Given the four statements, each found in the fetched original
    text = original()
    lines = [line.strip() for line in text.splitlines()]
    assert [b for b in BINDS if b not in lines] == []
    assert [e for e in ENDS if f"connect {e[0]} to {e[1]}" not in text] == []

    # When the model with the same parts and ports is translated
    result = translate(tmp_path, MODEL)

    # Then both binds are as in the original and both interfaces join the same ends
    assert result.text is not None, result.err
    written = [line.strip() for line in result.text.splitlines()]
    assert [s for s in written if s.startswith("bind ")] == list(reversed(BINDS))
    joined = re.findall(r"interface \w+ connect (\S+) to (\S+?);", result.text)
    assert joined == ENDS

    # And exit code 0 and exactly two warnings, one for each interface, naming its
    # two definitions
    assert result.code == 0, result.err
    found = problems(result.err)
    assert [(line, kind) for line, kind, _ in found] == [
        (line_of(MODEL, statement), "warning") for statement, _ in WARNED
    ]
    for (_, _, message), (_, names) in zip(found, WARNED, strict=True):
        for name in names:
            assert re.search(rf"\b{re.escape(name)}\b", message), message
