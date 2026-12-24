# SPDX-License-Identifier: MPL-2.0
"""The written form `snakeoil.unsafe` (V-5 of G-BEHAVIOR.DEMAND)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source


@pytest.mark.req("REQ-SRD-128")
@pytest.mark.parametrize("imports", ["from snakeoil import Part", "import snakeoil"])
def test_snakeoil_unsafe_is_reported_as_unsafe(imports: str) -> None:
    """V-5.

    Example: `@snakeoil.unsafe` without `import snakeoil`.
    """
    # Given a helper marked `@snakeoil.unsafe`
    source = f"{imports}\n\n\n@snakeoil.unsafe\ndef helper():\n    pass\n"
    diagnostics = Diagnostics()
    # When it is read
    read_source(source, "m.pyoil", diagnostics)
    # Then the one warning says that unsafe code remains
    assert [(p.kind, p.name, p.message) for p in diagnostics.problems] == [
        ("warning", "helper", "unsafe code remains: 'helper' is not checked")
    ]
