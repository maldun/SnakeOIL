# SPDX-License-Identifier: MPL-2.0
"""The bill of materials lists the committed ports of the OMG examples (omg-examples)."""

import importlib.util
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]


def sbom_tool() -> ModuleType:
    """The program that writes the bill of materials."""
    spec = importlib.util.spec_from_file_location(
        "make_sbom", ROOT / "tools" / "make_sbom.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ports_component() -> dict[str, object]:
    """The component of the ports in a freshly built bill."""
    bill = sbom_tool().build(ROOT)
    components = bill["components"]
    assert isinstance(components, list)
    found = [c for c in components if "ports" in str(c["name"])]
    assert len(found) == 1
    component = found[0]
    assert isinstance(component, dict)
    return component


def test_the_ports_are_a_committed_epl_component() -> None:
    """The ports are listed once, under EPL-2.0, as committed in omg-examples.

    Example: `SnakeOIL ports of the OMG SysML v2 examples`, 10 files.
    """
    # Given the bill as the program builds it
    component = ports_component()

    # Then the ports carry their own licence and say where they are
    assert component["licenses"] == [{"license": {"id": "EPL-2.0"}}]
    properties = component["properties"]
    assert isinstance(properties, list)
    use = {p["name"]: p["value"] for p in properties}
    assert "omg-examples" in use["snakeoil:use"]
    assert "committed" in use["snakeoil:use"]
    assert "never" not in use["snakeoil:use"]


def test_the_ports_name_the_release_they_come_from() -> None:
    """The pedigree names the OMG release and its tag as the ancestor of the ports.

    Example: ancestor `SysML-v2-Release (examples)` 2026-09.1.
    """
    # Given the bill as the program builds it
    component = ports_component()

    # Then the ancestor is the pinned release
    pedigree = component["pedigree"]
    assert isinstance(pedigree, dict)
    ancestor = pedigree["ancestors"][0]
    assert ancestor["name"] == "SysML-v2-Release (examples)"
    assert ancestor["version"] == "2026-09.1"
