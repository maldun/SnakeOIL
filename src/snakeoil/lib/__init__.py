# SPDX-License-Identifier: LGPL-3.0-or-later
"""Library members of SysML that a model imports (REQ-LIB-030).

One module per SysML library package: `isq` is `ISQ`, `scalar_values` is `ScalarValues`. A name
is added when an example needs it; the reader knows the packages from `LIBRARY_PACKAGES`.
"""

LIBRARY_PACKAGES: dict[str, str] = {"isq": "ISQ", "scalar_values": "ScalarValues"}
