"""A-52: hashes in the lock file, the base image by digest, the bill of materials.

REQ-ENV-009, REQ-ENV-010 and REQ-REP-006 (N-6 and the system).
"""

import importlib.util
import json
import re
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[3]
HASH = re.compile(r"\s+--hash=sha256:[0-9a-f]{64}( \\)?")
REQUIREMENT = re.compile(r"[A-Za-z0-9_.\-]+==[0-9][^\s\\]* \\")


def lock_problems(text: str) -> list[str]:
    """The requirement lines of a lock file that have no hash, and loose lines."""
    problems: list[str] = []
    lines = [x for x in text.splitlines() if x.strip() and not x.startswith("#")]
    for index, line in enumerate(lines):
        if REQUIREMENT.fullmatch(line):
            following = lines[index + 1] if index + 1 < len(lines) else ""
            if not HASH.fullmatch(following):
                problems.append(f"{line.split('==')[0]}: no hash")
        elif not HASH.fullmatch(line):
            problems.append(f"not a pinned requirement with hashes: {line}")
    return problems


def sbom_tool() -> ModuleType:
    """The program that writes the bill of materials."""
    path = ROOT / "tools" / "make_sbom.py"
    spec = importlib.util.spec_from_file_location("make_sbom", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.req("REQ-ENV-009")
def test_tc_env_009_every_package_of_the_lock_has_hashes() -> None:
    """TC-ENV-009: each lock entry carries SHA-256 hashes and pip must check them.

    Example: `pytest==9.2.0 \\` is followed by `--hash=sha256:` and 64 hex digits.
    """
    # Given the lock file and the container recipe as committed
    lock = (ROOT / "requirements-dev.lock").read_text()
    recipe = (ROOT / "containers" / "Containerfile").read_text()

    # When they are read
    # Then every package has at least one hash and no loose line is left
    assert lock_problems(lock) == []
    # And pytest, ruff and mypy are listed
    names = {
        m.split("==")[0].lower() for m in re.findall(r"^\S+==", lock, re.MULTILINE)
    }
    assert {"pytest", "ruff", "mypy"} <= names
    # And the recipe installs from the lock with hash checking switched on
    assert re.search(
        r"pip install[^\n]*--require-hashes[^\n]*requirements-dev\.lock", recipe
    )
    # And the check reports a package without a hash and a malformed hash
    planted = lock.replace("--hash=sha256:", "--hash=md5:", 1)
    assert lock_problems(planted) != []
    assert lock_problems("pytest==9.2.0\n") != []


@pytest.mark.req("REQ-ENV-010")
def test_tc_env_010_the_base_image_is_fixed_by_digest() -> None:
    """TC-ENV-010: the FROM line names the base image with a SHA-256 digest.

    Example: `FROM docker.io/library/eclipse-temurin:21-jdk-noble@sha256:06c1f157...`.
    """
    # Given the container recipe as committed
    recipe = (ROOT / "containers" / "Containerfile").read_text()

    # When its FROM lines are read
    froms = re.findall(r"^FROM (\S+)", recipe, re.MULTILINE)

    # Then there is one and it carries a digest of 64 hex digits
    assert len(froms) == 1
    assert re.fullmatch(r"\S+@sha256:[0-9a-f]{64}", froms[0])
    # And the tag stays in the name, so a reader sees which image it is
    assert "temurin:21-jdk-noble@" in froms[0]
    # And a line with a tag only is not accepted by the same pattern
    assert not re.fullmatch(r"\S+@sha256:[0-9a-f]{64}", "eclipse-temurin:21-jdk-noble")


@pytest.mark.req("REQ-REP-006")
def test_tc_rep_006_the_bill_of_materials_matches_its_sources() -> None:
    """TC-REP-006: sbom.cdx.json lists the lock file, the downloads and the image.

    Example: the component `pytest` 9.2.0 with its hashes.
    """
    # Given the committed bill and the program that writes it
    tool = sbom_tool()
    committed = json.loads((ROOT / "sbom.cdx.json").read_text())

    # When the bill is made again from the lock file, the pins and the recipe
    fresh = tool.build(ROOT)

    # Then the committed file is the same
    assert committed == fresh
    # And every package of the lock file is a component with its version and hashes
    lock = (ROOT / "requirements-dev.lock").read_text()
    by_name = {c["name"]: c for c in committed["components"]}
    for name, version in re.findall(r"^(\S+)==(\S+) \\$", lock, re.MULTILINE):
        assert by_name[name.lower()]["version"] == version
        assert by_name[name.lower()]["hashes"]
    # And the two OMG downloads and the base image are listed
    names = " ".join(by_name)
    assert "Pilot-Implementation" in names and "Release" in names
    assert "eclipse-temurin" in by_name

    # And a changed lock file makes the bill differ
    changed = lock.replace("pytest==9.2.0", "pytest==9.2.1", 1)
    other = tool.lock_components(changed)
    assert next(c for c in other if c["name"] == "pytest")["version"] == "9.2.1"
    assert other != tool.lock_components(lock)
