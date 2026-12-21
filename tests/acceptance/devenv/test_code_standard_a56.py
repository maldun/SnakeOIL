"""A-56: the code standard is a gate of the stage ladder.

REQ-REP-007 (the system, whole tree). The expectations come from the standard of the workflow
(`CLAUDE.md`, `dev-workflow/references/language-standards.md`), not from a run of the tools.
"""

import json
import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
STEP = re.compile(
    r"^\s*-\s*\{id:\s*(?P<id>[\w-]+),.*?cmd:\s*(?P<q>['\"])(?P<cmd>.*?)(?P=q),",
    re.MULTILINE,
)
# step id -> pieces that its command must contain
REQUIRED = {
    "format": ("ruff format --check", "src", "tools"),
    "lint": ("ruff check", "src", "tools"),
    "types": ("mypy", "src", "tools"),
    "pyright": ("pyright",),
    "ty": ("ty check", "src", "tools"),
    "constants": ("constants_check.py", "--src src"),
    "complexity": ("complexipy", "src", "tools", "--max-complexity-allowed 8"),
}


def ladder_problems(text: str) -> list[str]:
    """The gates of the code standard that a stage ladder lacks or has loosened."""
    steps = {m["id"]: m["cmd"] for m in STEP.finditer(text)}
    problems: list[str] = []
    for step, pieces in REQUIRED.items():
        if step not in steps:
            problems.append(f"{step}: no such step")
            continue
        problems += [f"{step}: '{p}' missing" for p in pieces if p not in steps[step]]
    return problems


def ignores(root: Path) -> list[str]:
    """The files under src and tools that switch a type checker off with `type: ignore`."""
    found: list[str] = []
    for folder in ("src", "tools"):
        for path in sorted((root / folder).rglob("*.py")):
            if "type: ignore" in path.read_text(encoding="utf-8"):
                found.append(str(path.relative_to(root)))
    return found


@pytest.mark.req("REQ-REP-007")
def test_tc_rep_007_the_ladder_has_every_gate_of_the_standard() -> None:
    """TC-REP-007: format, lint, types, pyright, ty, constants and complexity are steps.

    Example: `complexity` runs `complexipy src tools --max-complexity-allowed 8`.
    """
    # Given the stage ladder as committed
    text = (ROOT / "stages.yaml").read_text(encoding="utf-8")
    # When its steps are read
    # Then every gate is there, over src and tools, with the limit 8
    assert ladder_problems(text) == []


@pytest.mark.req("REQ-REP-007")
def test_tc_rep_007_the_configuration_keeps_limit_8_and_the_security_rules() -> None:
    """TC-REP-007: ruff.toml has complexity 8 and the `S` rules; pyright covers src and tools."""
    # Given the committed configuration files
    ruff = tomllib.loads((ROOT / "ruff.toml").read_text(encoding="utf-8"))
    pyright = json.loads((ROOT / "pyrightconfig.json").read_text(encoding="utf-8"))
    # When they are read
    lint = ruff["lint"]
    # Then complexity 8, the rule C901 and the bandit rules are on
    assert lint["mccabe"]["max-complexity"] == 8
    assert {"C901", "S"} <= set(lint["extend-select"])
    # And pyright looks at src and tools
    assert {"src", "tools"} <= set(pyright["include"])
    # And no `type: ignore` is left
    assert ignores(ROOT) == []


@pytest.mark.req("REQ-REP-007")
def test_tc_rep_007_a_loosened_ladder_and_an_ignore_are_reported(
    tmp_path: Path,
) -> None:
    """TC-REP-007: the check fails on planted changes (TR-A56-001)."""
    # Given the committed ladder
    text = (ROOT / "stages.yaml").read_text(encoding="utf-8")
    # When the complexity limit is raised to 12
    loose = text.replace("--max-complexity-allowed 8", "--max-complexity-allowed 12")
    # Then it is reported
    assert any("complexity" in p for p in ladder_problems(loose))
    # And a ladder without the step `ty` is reported
    without = re.sub(r"^.*\{id: ty,.*\n", "", text, flags=re.MULTILINE)
    assert ladder_problems(without) == ["ty: no such step"]
    # And a file with `type: ignore` is reported
    (tmp_path / "src").mkdir()
    (tmp_path / "tools").mkdir()
    (tmp_path / "src" / "x.py").write_text("x = 1  # type: ignore\n", encoding="utf-8")
    assert ignores(tmp_path) == ["src/x.py"]
