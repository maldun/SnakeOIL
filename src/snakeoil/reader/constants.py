# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from typing import Final

SCALARS: Final = ("int", "float", "bool", "str")

ALLOWED_MODULES: Final = (
    "snakeoil",
    "typing",
    "__future__",
)  # imports that are no warning

# The decorators each kind of class defines (REQ-SRD-109). A kind that is not listed here
# is not checked: it is reported as unsupported, or another reader checks it.
CLASS_DECORATORS: Final[dict[str, tuple[str, ...]]] = {
    "part": ("abstract", "private", "public"),
    "attribute": ("private", "public"),
    "portdef": ("private", "public"),
    "context": ("usage",),
    "unit": (),
    "action": (),
    "requirement": (),
    "derivation": (),
}
