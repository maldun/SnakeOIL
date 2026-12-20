# SPDX-License-Identifier: MPL-2.0
"""The pin file with the pilot and example releases (REQ-CHK-007, REQ-CHK-011)."""

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Pins:
    """Release tags fixed in tools/pins.toml."""

    pilot_tag: str
    examples_tag: str
    kernel_zip: str = ""


def read_pins(root: Path) -> Pins:
    """Read root/tools/pins.toml."""
    data = tomllib.loads((root / "tools" / "pins.toml").read_text())
    return Pins(
        pilot_tag=data["pilot_tag"],
        examples_tag=data["examples_tag"],
        kernel_zip=data.get("kernel_zip", ""),
    )
