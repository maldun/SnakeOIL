"""A-23: port definitions of nested ports as a protected check (TC-SWR-023, finding F-13)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source
from snakeoil.writer import write_structure


@pytest.mark.req("REQ-SWR-008")
@pytest.mark.req("REQ-SWR-019")
def test_tc_swr_023_port_definitions_of_nested_ports_and_usage_names() -> None:
    """TC-SWR-023: the definition is named by the owner path, usages start lower-case.

    Example: `HeaterCoilPowerOnPort`.
    """
    # Given Heater with the nested parts Coil (a declarative port) and Spot
    source = (
        "from snakeoil import In, Part, Port\n\n\nclass Heater(Part):\n"
        "    class Coil(Part):\n        power_on: Port[In, bool]\n\n"
        "    class Spot(Part): ...\n"
    )

    # When it is read and written
    diagnostics = Diagnostics()
    text = write_structure(read_source(source, "m.pyoil", diagnostics), diagnostics)

    # Then definition, use and usage names are as in the scenario
    assert diagnostics.problems == []
    assert (
        "    port def Heater_Coil_power_on_Port {\n        in power_on : Boolean;\n"
        in text
    )
    assert "            port power_on : Heater_Coil_power_on_Port;\n" in text
    assert "        part Coil {\n" in text
    assert "        part Spot {\n" in text
