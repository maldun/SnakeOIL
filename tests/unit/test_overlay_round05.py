# SPDX-License-Identifier: MPL-2.0
"""The overlay: a model that builds definitions from a data file (G-OVERLAY.BUILD, round 05)."""

import io
import json
import shutil
from pathlib import Path
from types import TracebackType

import pytest

from snakeoil.overlay.build import main
from snakeoil.translate import main as translate

EXAMPLE = Path(__file__).parents[2] / "examples" / "overlay_sensors"

HEAD = """from snakeoil import Part, attribute, requirement, abstract, comment


class Tank(Part):
    level: attribute[float]
    on: attribute[bool]


def add(name, rule):
    check = type(name, (), {"subject": Tank, "constraint": staticmethod(rule)})
    globals()[name] = requirement(id=name)(check)


def make(name, **extra):
    notes = {"v": attribute[float]}
    globals()[name] = type(name, (Part,), {"__annotations__": notes, **extra})


"""


def overlay(model: Path) -> tuple[int, str]:
    stderr = io.StringIO()
    return main([str(model)], stderr=stderr), stderr.getvalue()


def plain(folder: Path, body: str) -> tuple[int, str, str]:
    """Run the overlay on HEAD and the body: exit code, messages, plain model."""
    model = folder / "m.pyoil"
    model.write_text(HEAD + body, encoding="utf-8")
    code, messages = overlay(model)
    target = folder / "m.pure.pyoil"
    return code, messages, target.read_text() if target.exists() else ""


def sensors(folder: Path) -> Path:
    shutil.copytree(EXAMPLE, folder, dirs_exist_ok=True)
    return folder / "sensors.pyoil"


def translated(model: Path) -> str:
    stdout = io.StringIO()
    assert translate([str(model)], stdout=stdout, stderr=io.StringIO()) == 0
    return stdout.getvalue()


@pytest.mark.req("FR-25")
def test_three_sensors_give_three_parts_and_requirements(tmp_path: Path) -> None:
    model = sensors(tmp_path)
    assert overlay(model)[0] == 0
    text = translated(tmp_path / "sensors.pure.pyoil")
    assert text.count("part def ") == 3
    assert text.count("requirement def ") == 3
    for limit in ("80.0", "6.0", "95"):
        assert f"s.value <= {limit}\n" in text


@pytest.mark.req("FR-25")
def test_a_fourth_sensor_needs_no_change_of_the_model(tmp_path: Path) -> None:
    model = sensors(tmp_path)
    before = model.read_bytes()
    assert overlay(model)[0] == 0
    data = tmp_path / "sensors.json"
    rows = json.loads(data.read_text())
    rows.append({"name": "Oil", "unit": "degC", "limit": -12.5})
    data.write_text(json.dumps(rows))
    assert overlay(model)[0] == 0
    assert "s.value <= -12.5" in translated(tmp_path / "sensors.pure.pyoil")
    assert model.read_bytes() == before


@pytest.mark.req("FR-2")
@pytest.mark.parametrize(
    ("rule", "finished"),
    [
        ("lambda t: 0 <= t.level <= A * 2", "0 <= t.level <= 14"),
        ("lambda t: not t.on or t.level < A", "not t.on or t.level < 7"),
        ("lambda t: t.level > -A", "t.level > -7"),
        ("lambda t, x=A: t.level < x", "t.level < 7"),
        ("lambda t: t.level < (A if A > 1 else 0)", "t.level < 7"),
    ],
)
def test_a_rule_is_finished(tmp_path: Path, rule: str, finished: str) -> None:
    code, messages, text = plain(tmp_path, f"A = 7\nadd('R', {rule})\n")
    assert code == 0, messages
    assert f": {finished}\n" in text


@pytest.mark.req("FR-2")
def test_two_lambdas_on_one_line_are_told_apart(tmp_path: Path) -> None:
    body = "a, b = lambda t: t.level < 1, lambda t: t.level > 2\nadd('A', a)\nadd('B', b)\n"
    code, messages, text = plain(tmp_path, body)
    assert code == 0, messages
    assert text.index("t.level < 1") < text.index("t.level > 2")


WRONG = {
    "isinstance": ("add('R', lambda t: isinstance(t.level, float))\n", "call"),
    "is None": ("add('R', lambda t: t.level is not None)\n", "not a finite"),
    "helper": ("def f(x):\n    return x\nadd('R', lambda t: f(t.level))\n", "call"),
    "list": ("L = [1]\nadd('R', lambda t: t.level in L)\n", "not a finite"),
    "eval": ("add('R', eval('lambda t: t.level < 1'))\n", "cannot be found"),
    "failing": ("D = {}\nadd('R', lambda t: t.level < D['x'])\n", "KeyError"),
    "crash": ("for row in [{}]:\n    make(row['name'])\n", "KeyError"),
    "twice": ("make('A')\nmake('A')\n", "replaced"),
    "no name": ("type('Lost', (Part,), {})\n", "no name of its own"),
    "bad name": ("make('Room 1')\n", "cannot be the name"),
    "taken name": ("make('Part')\n", "already used"),
    "changed": ("Tank.__annotations__['x'] = float\n", "changes 'Tank'"),
    "marked later": (
        "for c in [Tank]:\n    abstract(c)\n",
        "changes 'Tank'",
    ),
    "method": ("make('A', stop=lambda self: 1)\n", "no annotation"),
    "comment": ("for n in ['x']:\n    comment(n)\n", "would be lost"),
    "usage": ("for n in ['x']:\n    globals()[n] = Tank()\n", "cannot be built"),
}


@pytest.mark.req("NFR-3")
@pytest.mark.parametrize("case", WRONG)
def test_a_wrong_model_is_told_and_nothing_is_written(
    tmp_path: Path, case: str
) -> None:
    body, reason = WRONG[case]
    code, messages, text = plain(tmp_path, body)
    assert (code, text) == (1, ""), messages
    assert reason in messages
    assert 'm.pyoil", line ' in messages


@pytest.mark.req("FR-13")
def test_the_line_is_the_one_of_the_model(tmp_path: Path) -> None:
    code, messages, _ = plain(tmp_path, "D = {}\nD['x']\n")
    line = HEAD.count("\n") + 2
    assert code == 1
    assert f'm.pyoil", line {line}' in messages


def test_a_refused_rule_of_built_classes_is_told_once_at_the_rule(
    tmp_path: Path,
) -> None:
    body = "def close(x):\n    return x\nfor n in ['A', 'B']:\n    add(\n        n,\n        lambda t: close(t.level),\n    )\n"
    code, messages, _ = plain(tmp_path, body)
    line = HEAD.count("\n") + 6
    assert code == 1
    assert messages.count("only implies and always") == 1
    assert f'm.pyoil", line {line}\n' in messages


def test_a_mark_of_a_built_class_is_kept(tmp_path: Path) -> None:
    body = "globals()['A'] = abstract(type('A', (Part,), {}))\n"
    code, messages, text = plain(tmp_path, body)
    assert code == 0, messages
    assert "@abstract\nclass A(Part):" in text


def test_wiring_written_by_hand_survives_beside_built_parts(tmp_path: Path) -> None:
    lamp = (EXAMPLE.parent / "lamp_actions.pyoil").read_text(encoding="utf-8")
    model = tmp_path / "lamp.pyoil"
    built = 'globals()["Spare"] = type("Spare", (Part,), {})'
    model.write_text(f"{lamp}\n\nfor n in [1]:\n    {built}\n", encoding="utf-8")
    code, messages = overlay(model)
    assert code == 0, messages
    result = translated(tmp_path / "lamp.pure.pyoil")
    assert "part def Spare" in result
    assert "interface " in result
    assert "perform " in result


def test_a_plain_model_is_left_alone(tmp_path: Path) -> None:
    model = tmp_path / "p.pyoil"
    model.write_text("from snakeoil import Part\n\n\nclass P(Part): ...\n")
    code, messages = overlay(model)
    assert code == 0
    assert "plain already" in messages
    assert not (tmp_path / "p.pure.pyoil").exists()


def test_every_example_is_plain_already(tmp_path: Path) -> None:
    """Accepted models run as Python and the overlay drops nothing of them."""
    shutil.copytree(EXAMPLE.parent, tmp_path, dirs_exist_ok=True)
    models = [*tmp_path.glob("*.pyoil"), *tmp_path.glob("import_pair/singly/*.pyoil")]
    assert len(models) > 10
    for model in models:
        code, messages = overlay(model)
        assert code == 0, messages
        assert "plain already" in messages, messages


def test_the_licence_line_stays(tmp_path: Path) -> None:
    model = sensors(tmp_path)
    assert overlay(model)[0] == 0
    text = (tmp_path / "sensors.pure.pyoil").read_text()
    assert "# SPDX-License-Identifier: MPL-2.0\n" in text


def test_a_file_that_the_overlay_did_not_make_is_not_overwritten(
    tmp_path: Path,
) -> None:
    target = tmp_path / "m.pure.pyoil"
    target.write_text("# by hand\n")
    code, _, text = plain(tmp_path, "make('A')\n")
    assert (code, text) == (1, "# by hand\n")


def test_failing_code_is_shown_as_a_python_traceback(tmp_path: Path) -> None:
    body = "def f(row):\n    return row['x']\nf({})\n"
    code, messages, _ = plain(tmp_path, body)
    assert code == 1
    assert messages.startswith("Traceback (most recent call last):")
    assert "in f\n    return row['x']" in messages
    assert "KeyError: 'x'" in messages
    assert "snakeoil/overlay" not in messages


@pytest.mark.parametrize(
    ("case", "name"),
    [
        ("list", "RuleError: "),
        ("bad name", "DefinitionError: "),
        ("helper", "PlainModelError: "),
    ],
)
def test_a_refusal_names_its_exception(tmp_path: Path, case: str, name: str) -> None:
    assert f"\n{name}" in plain(tmp_path, WRONG[case][0])[1]


def test_pdb_starts_in_the_frame_of_the_model(tmp_path: Path) -> None:
    model = tmp_path / "m.pyoil"
    model.write_text(
        "def f():\n    wanted = 1\n    raise ValueError(wanted)\n\n\nf()\n"
    )
    seen: list[str] = []

    def debugger(frames: TracebackType) -> None:
        while frames.tb_next:
            frames = frames.tb_next
        seen.append(f"{frames.tb_frame.f_code.co_name} {frames.tb_frame.f_locals}")

    stderr = io.StringIO()
    assert main(["--pdb", str(model)], stderr=stderr, post_mortem=debugger) == 1
    assert seen == ["f {'wanted': 1}"]


def test_pdb_says_when_there_is_nothing_to_debug(tmp_path: Path) -> None:
    model = tmp_path / "m.pyoil"
    model.write_text(HEAD + WRONG["bad name"][0])
    stderr = io.StringIO()
    assert main(["--pdb", str(model)], stderr=stderr, post_mortem=pytest.fail) == 1
    assert "no model code was running" in stderr.getvalue()


LOOP = "for n in [80, 6]:\n    add(f'R{n}', lambda t: t.level <= n)\n"


@pytest.mark.req("FR-2")
def test_a_rule_takes_the_values_of_its_declaration(tmp_path: Path) -> None:
    code, messages, text = plain(tmp_path, LOOP + "n = 1\n")
    assert code == 0, messages
    assert "t.level <= 80\n" in text
    assert "t.level <= 6\n" in text
    assert "loop that has ended" not in messages


def test_a_rule_declared_after_its_loop_is_warned_about(tmp_path: Path) -> None:
    body = (
        "rules = []\nfor n in [80, 6]:\n    rules.append(lambda t: t.level <= n)\n"
        "for i, r in enumerate(rules):\n    add(f'R{i}', r)\n"
    )
    code, messages, text = plain(tmp_path, body)
    assert code == 0, messages
    assert text.count("t.level <= 6\n") == 2
    assert messages.count("loop that has ended") == 1


def test_a_rule_error_has_a_traceback_and_pdb_sees_the_values(tmp_path: Path) -> None:
    model = tmp_path / "m.pyoil"
    body = "def build(limit):\n    add('R', lambda t: t.level < limit)\nbuild([1])\n"
    model.write_text(HEAD + body)
    seen: list[object] = []

    def debugger(frames: TracebackType) -> None:
        step: TracebackType | None = frames
        while step:
            seen.append(step.tb_frame.f_code.co_name)
            step = step.tb_next

    stderr = io.StringIO()
    assert main(["--pdb", str(model)], stderr=stderr, post_mortem=debugger) == 1
    assert stderr.getvalue().startswith("Traceback (most recent call last):")
    assert "in build\n" in stderr.getvalue()
    assert "\nRuleError: " in stderr.getvalue()
    assert seen == ["<module>", "build", "add"]
