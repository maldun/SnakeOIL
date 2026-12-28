"""Check of the arrow in the OMG Flashlight example (TC-CON-054, HR-029).

The order of the ends is read from the fetched original of the pinned release, and the
port of the structure half from `third_party/omg-ports` (EPL-2.0, never committed); a
missing file fails the check and does not skip it (TR-CON-023).
"""

import re
import tomllib
from pathlib import Path

import pytest
from tests.helpers.link_models import clean_text

ROOT = Path(__file__).resolve().parents[3]
ORIGINAL = "sysml/src/examples/Flashlight Example/Flashlight Example.sysml"
PORT = ROOT / "third_party" / "omg-ports" / "flashlight_structure.pyoil"
CONNECT = "connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port)"
ARROW = "User.on_off_cmd_port >> Flashlight.on_off_cmd_port"


def original() -> str:
    tag = tomllib.loads((ROOT / "tools" / "pins.toml").read_text())["examples_tag"]
    path = ROOT / "third_party" / "omg-examples" / tag / ORIGINAL
    assert path.is_file(), f"fetch the examples first: {path} is missing"
    return path.read_text("utf-8")


@pytest.mark.req("REQ-STR-056")
def test_tc_con_054_the_arrow_in_the_flashlight_example(tmp_path: Path) -> None:
    """TC-CON-054: the arrow gives the text of `connect`, ends in the original's order.

    Example: `user_to_flashlight = User.on_off_cmd_port >> Flashlight.on_off_cmd_port`.
    """
    # Given the order of the ends of `userToFlashlight` in the fetched original
    found = re.search(
        r"interface userToFlashlight connect (\w+)\.\w+ to (\w+)\.\w+", original()
    )
    assert found, "userToFlashlight is not in the original"
    order = [found[1], found[2]]

    # And the port, with the connect form, and a copy written with the arrow
    assert PORT.is_file(), f"the port is missing: {PORT}"
    port = PORT.read_text("utf-8")
    assert port.count(CONNECT) == 1
    arrow = port.replace(CONNECT, ARROW)

    # When both are translated
    longer = clean_text(tmp_path / "connect", port, "flashlight_structure")
    short = clean_text(tmp_path / "arrow", arrow, "flashlight_structure")

    # Then the two results are equal and hold the interface
    assert short == longer
    joined = re.findall(
        r"interface user_to_flashlight connect (\w+)\.\w+ to (\w+)\.\w+;", short
    )
    assert len(joined) == 1, short

    # And its ends are in the order of the original
    assert [name.lower() for name in joined[0]] == [name.lower() for name in order]
