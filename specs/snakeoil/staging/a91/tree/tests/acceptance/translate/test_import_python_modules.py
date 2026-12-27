"""Checks of imports from Python's own dotted modules (A-91, G-IMPORT.PAIR, stage 1)."""

from pathlib import Path

import pytest

from tests.helpers.import_models import only_error, translate_set, translated


@pytest.mark.req("REQ-IMP-026")
@pytest.mark.parametrize(
    ("statement", "module"),
    [
        ("import os.path", "os.path"),
        ("from collections.abc import Sequence", "collections.abc"),
    ],
)
def test_tc_imp_028_a_dotted_module_of_python(
    tmp_path: Path, statement: str, module: str
) -> None:
    """TC-IMP-028: the core refuses such an import and points to the overlay.

    Example: `import os.path` in line 3.
    """
    # Given a model that translates, and the same with the import in line 3
    good = "\n\n\nfrom snakeoil import Part\n\n\nclass Car(Part): ...\n"
    translated(tmp_path / "good", {"car": good})
    source = good.replace("\n\n\n", f"\n\n{statement}\n", 1)

    # When it is translated
    result = translate_set(tmp_path / "bad", {"car": source})

    # Then one error at line 3 names the module and the overlay
    message = only_error(result, "car", 3)
    assert f"'{module}'" in message
    assert "overlay" in message
