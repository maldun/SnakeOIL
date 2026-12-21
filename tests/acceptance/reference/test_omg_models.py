"""The ports of the OMG examples mean the same as the originals (TC-REF-014, amendment A-31).

Ports and originals are not committed; without one the check is skipped, not passed
(TR-A22-001). The differences the dialect needs are listed in tests/helpers/omg_rewrites.toml.
"""

import ast
import io
import shutil
import sys
import tomllib
from pathlib import Path

import pytest

from snakeoil.refcheck.pins import read_pins
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from model_compare import compare
from model_names import to_original_style

pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

RULES = tomllib.loads((ROOT / "tests/helpers/omg_rewrites.toml").read_text("utf-8"))


def rewritten(name: str, text: str) -> str:
    for rule in RULES[name]["rewrites"]:
        assert text.count(rule["old"]) == 1, (
            f"{name} {rule['deviation']}: {rule['old']!r}"
        )
        text = text.replace(rule["old"], rule["new"])
    return text


def without_docstring(port: Path, folder: Path) -> Path:
    """A copy of the port under its name, without the module docstring."""
    lines = port.read_text("utf-8").splitlines(keepends=True)
    first = ast.parse("".join(lines)).body[0]
    assert isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
    copy = folder / port.name
    copy.write_text(
        "".join(lines[: first.lineno - 1] + lines[first.end_lineno :]), "utf-8"
    )
    return copy


@pytest.mark.req("REQ-REF-013")
@pytest.mark.parametrize("name", list(RULES))
def test_tc_ref_014_a_port_means_what_its_original_means(
    name: str, tmp_path: Path
) -> None:
    """TC-REF-014: the translated port equals the rewritten original.

    Example: package_example.
    """
    # Given the port and the fetched original
    port = ROOT / "third_party/omg-ports" / f"{name}.pyoil"
    tag = read_pins(ROOT).examples_tag
    original = (
        ROOT / "third_party/omg-examples" / tag / "sysml/src" / RULES[name]["original"]
    )
    if not port.is_file() or not original.is_file():
        pytest.skip(f"not compared: the port or the original of {name} is not fetched")

    if RULES[name].get("drop_port_docstring"):
        port = without_docstring(port, tmp_path)

    # When the port is translated and the deviations are applied to the original
    translated, expected = tmp_path / "port.sysml", tmp_path / "original.sysml"
    status = translate(
        [str(port), "-o", str(translated)], stdout=io.StringIO(), stderr=io.StringIO()
    )
    assert status == 0
    translated.write_text(to_original_style(translated.read_text("utf-8")), "utf-8")
    expected.write_text(rewritten(name, original.read_text("utf-8")), "utf-8")

    # Then the two models are equal
    assert compare([(expected, translated)]) == [[]]
