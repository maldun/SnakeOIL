# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from typing import Final

USAGE: Final = "usage: python -m snakeoil.refcheck check FILE... | corpus LIST | fetch"

RELEASE_URL: Final = "https://github.com/Systems-Modeling/SysML-v2-Release/archive/refs/tags/{tag}.tar.gz"

FETCH_FAILED: Final = 2

IMAGE: Final = "snakeoil-dev"

KERNEL_URL: Final = (
    "https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/"
    "releases/download/{tag}/{zip}"
)
