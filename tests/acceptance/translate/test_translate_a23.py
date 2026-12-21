"""A-23: checks of the top-level syntax, structure, problem and reproducibility requirements.

Expected lines and exit codes are written by hand from the scenarios (TR-A23-001).
"""

import io
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from snakeoil.translate import main
from tests.helpers.lamp_model import LAMP, UNDEFINED, block, run

ROOT = Path(__file__).resolve().parents[3]
IMPORT = "    private import ScalarValues::*;"


def lamp(tmp_path: Path) -> str:
    code, text, messages = run(LAMP, tmp_path)
    assert code == 0, messages
    return text


@pytest.mark.req("REQ-SYN-001")
def test_tc_syn_001_only_valid_python_is_accepted(tmp_path: Path) -> None:
    """TC-SYN-001: a syntax error gives exit 1 and one error.

    Example: `class Lamp(:` at line 1.
    """
    # Given a file that is no Python / When it is translated
    code, text, messages = run("class Lamp(:\n", tmp_path)

    # Then exit 1, no output, one error with file, line and name
    assert (code, text) == (1, "")
    (line,) = messages.splitlines()
    assert "lamp.pyoil:1:" in line and "error" in line and "[syntax]" in line


@pytest.mark.req("REQ-SYN-002")
def test_tc_syn_002_model_code_is_not_executed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-SYN-002: statements of a model are never run.

    Example: `os.system("touch ran")` creates no file.
    """
    # Given a model that would create files, in an empty folder
    monkeypatch.chdir(tmp_path)
    source = 'import os\n\nos.system("touch ran")\nopen("ran2", "w")\n'

    # When it is translated
    code, _, _ = run(source, tmp_path)

    # Then it ends cleanly and no file was created
    assert code == 0
    assert not (tmp_path / "ran").exists()
    assert not (tmp_path / "ran2").exists()


@pytest.mark.req("REQ-SYN-003")
@pytest.mark.parametrize(
    ("source", "name", "line"),
    [
        ("from snakeoil import Part\n\n\nclass Lamp(Part):\n    on = 1\n", "on", 5),
        (
            (
                "from snakeoil import Part, port\n\n\nclass Lamp(Part):\n    @port\n"
                "    def status(self, setpoint) -> int:\n        raise NotImplementedError\n"
            ),
            "setpoint",
            6,
        ),
        (
            (
                "from snakeoil import Part, Requirement, attribute, requirement\n\n\n"
                "class Lamp(Part):\n    level: attribute[int]\n\n\n"
                '@requirement(id="R-1")\nclass Bright(Requirement):\n'
                '    """The lamp is bright."""\n\n    subject = Lamp\n\n'
                "    @staticmethod\n    def constraint(l) -> bool:\n"
                "        return l.level > 0\n"
            ),
            "l",
            15,
        ),
    ],
    ids=["attribute", "port parameter", "constraint parameter"],
)
def test_tc_syn_003_a_feature_without_annotation_is_reported(
    source: str, name: str, line: int, tmp_path: Path
) -> None:
    """TC-SYN-003: a missing type annotation is an error naming the feature.

    Example: `on = 1` at line 5.
    """
    # Given a model with a feature without annotation / When it is translated
    code, _, messages = run(source, tmp_path)

    # Then exit 1 and an error at its line naming it
    assert code == 1
    assert any(
        f"lamp.pyoil:{line}:" in m and " error: " in m and m.endswith(f"[{name}]")
        for m in messages.splitlines()
    ), messages


@pytest.mark.req("REQ-SYN-006")
def test_tc_syn_006_a_state_machine_is_a_class_with_states(tmp_path: Path) -> None:
    """TC-SYN-006: nested State classes are the states of the machine.

    Example: Off (initial) and On of LampFlow.
    """
    # Given a machine with two states
    source = (
        "from snakeoil import Part, State, StateMachine, attribute\n\n\n"
        "class Lamp(Part):\n    on: attribute[bool]\n\n\n"
        "class LampFlow(StateMachine):\n    subject = Lamp\n\n"
        "    class Off(State):\n        initial = True\n\n"
        "    class On(State):\n        pass\n"
    )

    # When it is translated
    code, text, messages = run(source, tmp_path)

    # Then the state definition has both states and the entry transition
    assert code == 0, messages
    inner = block(text, "state def LampFlow")
    assert {"entry; then Off;", "state Off;", "state On;"} <= set(inner)


@pytest.mark.req("REQ-SYN-007")
def test_tc_syn_007_a_declarative_port_is_read(tmp_path: Path) -> None:
    """TC-SYN-007: `Port[In, bool]` gives a port with one directed feature.

    Example: `port powerOn`.
    """
    # Given the lamp model / When it is translated
    text = lamp(tmp_path)

    # Then the port usage and the feature of its definition are written
    assert "port power_on : Heater_power_on_Port;" in block(text, "part def Heater")
    assert "in power_on : Boolean;" in block(text, "port def Heater_power_on_Port")


@pytest.mark.req("REQ-SYN-009")
def test_tc_syn_009_unit_types_of_the_four_base_types(tmp_path: Path) -> None:
    """TC-SYN-009: classes from int, float, bool and str are unit types.

    Example: `class Count(int)` gives `attribute def Count :> Integer;`.
    """
    # Given four unit types and an attribute of one of them
    source = (
        "from snakeoil import Part, attribute\n\n\n"
        "class Count(int):\n    pass\n\n\nclass Ratio(float):\n    pass\n\n\n"
        "class Flag(bool):\n    pass\n\n\nclass Tag(str):\n    pass\n\n\n"
        "class Box(Part):\n    count: attribute[Count]\n"
    )

    # When it is translated
    code, text, messages = run(source, tmp_path)

    # Then each is an attribute definition of its base and the attribute is typed
    assert code == 0, messages
    for line in (
        "attribute def Count :> Integer;",
        "attribute def Ratio :> Real;",
        "attribute def Flag :> Boolean;",
        "attribute def Tag :> String;",
    ):
        assert f"    {line}" in text.splitlines()
    assert block(text, "part def Box") == ["attribute count : Count;"]


@pytest.mark.req("REQ-SYN-010")
def test_tc_syn_010_a_signature_port_is_read(tmp_path: Path) -> None:
    """TC-SYN-010: parameters are inputs, the return type is the output.

    Example: `status(setpoint) -> Celsius`.
    """
    # Given the lamp model / When it is translated
    text = lamp(tmp_path)

    # Then the definition of status holds the input and the output
    assert block(text, "port def Heater_status_Port") == [
        "in setpoint : Celsius;",
        "out result : Celsius;",
    ]


@pytest.mark.req("REQ-STR-001")
def test_tc_str_001_one_package_named_after_the_module(tmp_path: Path) -> None:
    """TC-STR-001: the module lamp gives the one package Lamp.

    Example: `package Lamp {` ... `}`.
    """
    # Given the lamp model / When it is translated
    lines = lamp(tmp_path).splitlines()

    # Then there is one package and its brace closes the text
    assert [x for x in lines if x.startswith("package ")] == ["package lamp {"]
    assert lines[0] == "package lamp {" and lines[-1] == "}"


@pytest.mark.req("REQ-STR-002")
def test_tc_str_002_the_scalar_library_is_imported_first(tmp_path: Path) -> None:
    """TC-STR-002: the scalar import is the first import of the package.

    Example: with a module docstring only `doc` comes before it.
    """
    # Given the model without and with a module docstring
    plain = lamp(tmp_path).splitlines()
    code, text, _ = run('"""A lamp."""\n\n' + LAMP, tmp_path)
    documented = text.splitlines()

    # Then the first import is the scalar one in both
    assert code == 0
    for lines in (plain, documented):
        assert next(x for x in lines if " import " in x) == IMPORT
    # And only the documentation of the package comes before it
    assert plain[1] == IMPORT
    assert documented[1 : documented.index(IMPORT)] == ["    doc /* A lamp. */"]


@pytest.mark.req("REQ-STR-003")
def test_tc_str_003_scalar_types_are_mapped(tmp_path: Path) -> None:
    """TC-STR-003: int, float, bool, str give Integer, Real, Boolean, String.

    Example: `count: attribute[int]`.
    """
    # Given the lamp model / When it is translated
    inner = block(lamp(tmp_path), "part def Heater")

    # Then each attribute has the SysML type
    for line in (
        "attribute count : Integer;",
        "attribute gain : Real;",
        "attribute active : Boolean;",
        "attribute label : String;",
    ):
        assert line in inner


@pytest.mark.req("REQ-STR-004")
def test_tc_str_004_part_classes_are_part_definitions(tmp_path: Path) -> None:
    """TC-STR-004: Sensor and Heater, nothing else.

    Example: `part def Sensor {`.
    """
    # Given the lamp model / When it is translated
    lines = lamp(tmp_path).splitlines()

    # Then there are exactly the two part definitions
    assert [x.strip() for x in lines if x.strip().startswith("part def ")] == [
        "part def Sensor {",
        "part def Heater {",
    ]


@pytest.mark.req("REQ-STR-005")
def test_tc_str_005_a_part_typed_member_is_a_part_usage(tmp_path: Path) -> None:
    """TC-STR-005: `sensor: Sensor` is a part usage.

    Example: `part sensor : Sensor;`.
    """
    # Given the lamp model / When it is translated / Then the usage is written
    assert "part sensor : Sensor;" in block(lamp(tmp_path), "part def Heater")


@pytest.mark.req("REQ-STR-006")
def test_tc_str_006_scalar_and_unit_members_are_attributes(tmp_path: Path) -> None:
    """TC-STR-006: unit and scalar members are attribute usages.

    Example: `attribute maxValue : Celsius;`.
    """
    # Given the lamp model / When it is translated
    text = lamp(tmp_path)

    # Then both kinds are attributes
    assert block(text, "part def Sensor") == ["attribute max_value : Celsius;"]
    assert "attribute count : Integer;" in block(text, "part def Heater")


@pytest.mark.req("REQ-STR-007")
def test_tc_str_007_member_names_are_written_as_they_are(tmp_path: Path) -> None:
    """TC-STR-007: member and type names are written as they are (A-57).

    Example: `power_on` stays `power_on`.
    """
    # Given the lamp model / When it is translated
    text = lamp(tmp_path)

    # Then the member names are as written, not converted to camel case
    assert "max_value" in text and "maxValue" not in text
    assert "power_on" in text and "powerOn" not in text
    # And the type names are unchanged
    for line in (
        "attribute def Celsius :> Real;",
        "part def Sensor {",
        "part def Heater {",
    ):
        assert f"    {line}" in text.splitlines()


@pytest.mark.req("REQ-STR-008")
def test_tc_str_008_a_declarative_port(tmp_path: Path) -> None:
    """TC-STR-008: a port definition with one feature and a usage typed by it.

    Example: HeaterPowerOnPort.
    """
    # Given the lamp model / When it is translated
    text = lamp(tmp_path)

    # Then definition and usage are written
    assert block(text, "port def Heater_power_on_Port") == ["in power_on : Boolean;"]
    assert "port power_on : Heater_power_on_Port;" in block(text, "part def Heater")


@pytest.mark.req("REQ-STR-009")
def test_tc_str_009_a_signature_port(tmp_path: Path) -> None:
    """TC-STR-009: an in feature per parameter, then the out feature.

    Example: HeaterStatusPort.
    """
    # Given the lamp model / When it is translated
    text = lamp(tmp_path)

    # Then definition and usage are written
    assert block(text, "port def Heater_status_Port") == [
        "in setpoint : Celsius;",
        "out result : Celsius;",
    ]
    assert "port status : Heater_status_Port;" in block(text, "part def Heater")


@pytest.mark.req("REQ-STR-010")
def test_tc_str_010_a_unit_type_is_an_attribute_definition(tmp_path: Path) -> None:
    """TC-STR-010: the definition specializes the base type.

    Example: `attribute def Celsius :> Real;`.
    """
    # Given the lamp model / When it is translated / Then the definition is written
    assert "    attribute def Celsius :> Real;" in lamp(tmp_path).splitlines()


@pytest.mark.req("REQ-DGN-001")
def test_tc_dgn_001_a_problem_names_file_line_and_element(tmp_path: Path) -> None:
    """TC-DGN-001: file, line and name of the offending element.

    Example: `undef.pyoil`, line 5, Brightness.
    """
    # Given a model with an undefined type / When it is translated
    code, _, messages = run(UNDEFINED, tmp_path, "undef")

    # Then the message has all three
    assert code == 1
    assert "undef.pyoil:5:" in messages and "[Brightness]" in messages


@pytest.mark.req("REQ-DGN-002")
def test_tc_dgn_002_an_undefined_type_is_reported(tmp_path: Path) -> None:
    """TC-DGN-002: the message says the type is undefined.

    Example: `undefined type 'Brightness'`.
    """
    # Given the same model / When it is translated
    _, _, messages = run(UNDEFINED, tmp_path, "undef")

    # Then the message says so
    assert "error: undefined type 'Brightness'" in messages


@pytest.mark.req("REQ-DGN-003")
@pytest.mark.parametrize(
    ("source", "kind", "line"),
    [
        ("from snakeoil import Part\n\n\nclass Lamp(Part):\n    on = 1\n", "error", 5),
        ("from snakeoil import Part\n\n\nclass Wheel:\n    pass\n", "error", 4),
        ("from snakeoil import Part\n\n\ny = 5\n", "warning", 4),
    ],
    ids=["member without annotation", "class without base", "top-level statement"],
)
def test_tc_dgn_003_an_unsupported_construct_is_reported(
    source: str, kind: str, line: int, tmp_path: Path
) -> None:
    """TC-DGN-003: nothing outside the subset passes silently.

    Example: `class Wheel:` at line 4 is an error.
    """
    # Given a model with an unsupported construct / When it is translated
    code, _, messages = run(source, tmp_path)

    # Then it is reported at its line with its kind
    assert f"lamp.pyoil:{line}:" in messages and f" {kind}: " in messages
    assert code == (1 if kind == "error" else 0)


@pytest.mark.req("REQ-DGN-004")
def test_tc_dgn_004_a_reserved_name_is_reported(tmp_path: Path) -> None:
    """TC-DGN-004: `start` is used by the SysML libraries.

    Example: warning at line 5, exit 0.
    """
    # Given a part with an attribute named start
    source = "from snakeoil import Part, attribute\n\n\nclass Lamp(Part):\n    start: attribute[bool]\n"

    # When it is translated
    code, _, messages = run(source, tmp_path)

    # Then one warning names it
    assert code == 0
    assert "lamp.pyoil:5:" in messages and " warning: " in messages
    assert "SysML libraries [start]" in messages


@pytest.mark.req("REQ-DGN-005")
def test_tc_dgn_005_no_output_when_there_is_an_error(tmp_path: Path) -> None:
    """TC-DGN-005: neither standard output nor a file.

    Example: the undefined type Brightness.
    """
    # Given a wrong model
    model = tmp_path / "undef.pyoil"
    model.write_text(UNDEFINED)
    target = tmp_path / "undef.sysml"

    # When it is translated without and with -o
    out = io.StringIO()
    first = main([str(model)], stdout=out, stderr=io.StringIO())
    second = main([str(model), "-o", str(target)], stdout=out, stderr=io.StringIO())

    # Then nothing is written
    assert (first, second) == (1, 1)
    assert out.getvalue() == ""
    assert not target.exists()


def translate_process(model: Path, code: str = "", seed: str = "0") -> bytes:
    """Translate in a process of its own; `code` runs before the translator."""
    script = (
        f"{code}\nimport sys\nfrom snakeoil.translate import main\n"
        "sys.exit(main(sys.argv[1:], stdout=sys.stdout, stderr=sys.stderr))"
    )
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src"), "PYTHONHASHSEED": seed}
    done = subprocess.run(
        [sys.executable, "-c", script, str(model)],
        env=env,
        cwd=model.parent,
        capture_output=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr.decode()
    return done.stdout


@pytest.mark.req("REQ-REP-001")
@pytest.mark.parametrize("name", ["snake", "thermostat"])
def test_tc_rep_001_the_output_is_identical(name: str, tmp_path: Path) -> None:
    """TC-REP-001: other folder, other hash seed, same bytes.

    Example: `snake.pyoil` with PYTHONHASHSEED 1 and 2.
    """
    # Given two copies of the model in two folders
    copies = []
    for folder in ("one", "two"):
        (tmp_path / folder).mkdir()
        copies.append(
            Path(shutil.copy(ROOT / "examples" / f"{name}.pyoil", tmp_path / folder))
        )

    # When each is translated in its own process
    outputs = [translate_process(c, seed=s) for c, s in zip(copies, ("1", "2"))]

    # Then the outputs are equal byte for byte
    assert outputs[0] and outputs[0] == outputs[1]


@pytest.mark.req("REQ-REP-002")
def test_tc_rep_002_translation_needs_no_network(tmp_path: Path) -> None:
    """TC-REP-002: creating a socket raises, the translation still works.

    Example: the thermostat example.
    """
    # Given a copy of the example and a process without sockets
    model = Path(shutil.copy(ROOT / "examples" / "thermostat.pyoil", tmp_path))
    block_network = (
        "import socket\n"
        "def refuse(*a, **k): raise OSError('network used')\n"
        "socket.socket = refuse"
    )

    # When it is translated there and normally
    offline = translate_process(model, block_network)

    # Then the text is the same
    assert offline and offline == translate_process(model)
