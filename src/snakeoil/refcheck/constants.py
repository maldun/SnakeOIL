# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from typing import Final

USAGE: Final = "usage: python -m snakeoil.refcheck check [--together] FILE... | corpus LIST | fetch"

RELEASE_URL: Final = "https://github.com/Systems-Modeling/SysML-v2-Release/archive/refs/tags/{tag}.tar.gz"

FETCH_FAILED: Final = 2

IMAGE: Final = "snakeoil-dev"

# Every container command of the check (REQ-CHK-015, A-60): no network, no capabilities, no gain of
# privileges, a read-only root file system and a writable /tmp.
CONTAINER_OPTIONS: Final[tuple[str, ...]] = (
    "--network",
    "none",
    "--cap-drop",
    "all",
    "--security-opt",
    "no-new-privileges",
    "--read-only",
    "--tmpfs",
    "/tmp",  # noqa: S108 - the folder inside the container
)

KERNEL_URL: Final = (
    "https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/"
    "releases/download/{tag}/{zip}"
)

HASH_BLOCK_BYTES: Final = 1 << 20  # a file is hashed in blocks of 1 MiB
DOWNLOAD_TIMEOUT_SECONDS: Final = 300
