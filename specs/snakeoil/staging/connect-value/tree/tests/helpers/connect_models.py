"""Model sources and small tools of the connecting checks (G-CONNECT.VALUE, TR-CON-010).

The models are the Given of the scenarios TC-CON-001 to 025. Each check writes them into
a temporary folder of its own.
"""

import io
import re
from dataclasses import dataclass
from pathlib import Path

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, In, Out, Part, Port, PortDef, attribute, bind, connect,\n"
    ")\n\n\n"
)

MOTOR = "class Motor(Part):\n    speed: attribute[float]\n\n\n"
GEARBOX = "class Gearbox(Part):\n    input_speed: attribute[float]\n\n\n"
DRIVE_PARTS = MOTOR + GEARBOX
MEMBERS = "    motor: Motor = Motor()\n    gearbox: Gearbox = Gearbox()\n"

PORT_P = "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
INNER = "class Inner(Part):\n    pipe: Conjugate[P]\n\n\n"


def imports(names: str) -> str:
    """The import line of a model that the checkers read: exactly the names it uses."""
    return f"from snakeoil import {names}\n\n\n"


PORTS = "Conjugate, Out, Part, Port, PortDef"

# TC-CON-001: the drive
DRIVE = (
    imports("Part, attribute, bind")
    + DRIVE_PARTS
    + "class Bound(Part):\n"
    + MEMBERS
    + "    bind(motor.speed, gearbox.input_speed)\n"
)

# TC-CON-002: a value declared from a value
SHOWN = (
    imports("Part, attribute")
    + DRIVE_PARTS
    + "class Shown(Part):\n"
    + "    motor: Motor = Motor()\n"
    + "    shown_speed: attribute[float] = motor.speed\n"
)

# TC-CON-005: an own port as an end
BOX = (
    imports(f"{PORTS}, bind")
    + PORT_P
    + INNER
    + "class Box(Part):\n"
    + "    reader: Conjugate[P] = P()\n"
    + "    inner: Inner = Inner()\n"
    + "    bind(reader, inner.pipe)\n"
)

# TC-CON-008: connect through a part member
SKILLS = (
    imports(f"{PORTS}, connect")
    + PORT_P
    + "class VerificationSkill(Part):\n    reader: Conjugate[P] = P()\n\n\n"
    + "class Workflow(Part):\n"
    + "    verifier: VerificationSkill = VerificationSkill()\n"
    + "    second: VerificationSkill = VerificationSkill()\n\n"
    + "    class ExploreSkill(Part):\n        out_code: P\n\n"
    + "    check = connect(ExploreSkill.out_code, verifier.reader)\n"
)

RUNNABLE = {"drive": DRIVE, "shown": SHOWN, "box": BOX, "skills": SKILLS}


@dataclass(frozen=True)
class Result:
    """One translation with `-o`: exit code, standard error, the output (None: none)."""

    code: int
    err: str
    text: str | None


def translate(folder: Path, source: str, name: str = "model") -> Result:
    """Write the source into the folder and translate it with `-o`."""
    folder.mkdir(parents=True, exist_ok=True)
    model, output = folder / f"{name}.pyoil", folder / f"{name}.sysml"
    model.write_text(source)
    err = io.StringIO()
    code = main([str(model), "-o", str(output)], stdout=io.StringIO(), stderr=err)
    text = output.read_text("utf-8") if output.exists() else None
    return Result(code, err.getvalue(), text)


def clean(folder: Path, source: str) -> str:
    """The text of a model that translates without a message."""
    result = translate(folder, source)
    assert (result.code, result.err) == (0, "")
    assert result.text is not None
    return result.text


def line_of(source: str, snippet: str) -> int:
    """The line of the only place of the snippet, counted in the source."""
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def part_block(text: str, part: str) -> list[str]:
    """The lines of `part def part { ... }` of the package, head and end included."""
    lines = text.splitlines()
    start = lines.index(f"    part def {part} {{")
    return lines[start : lines.index("    }", start) + 1]


def problems(err: str) -> list[tuple[int, str, str]]:
    """(line, kind, message) of every line of the standard error."""
    found = []
    for text in err.splitlines():
        match = re.fullmatch(r".+?:(\d+):\d+: (error|warning): (.*)", text)
        assert match, text
        found.append((int(match[1]), match[2], match[3]))
    return found


def only_error(folder: Path, source: str, line: int) -> str:
    """The message of the single error at the line; exit 1 and no output file."""
    result = translate(folder, source)
    assert result.code == 1, result.err
    assert result.text is None
    ((found_line, kind, message),) = problems(result.err)
    assert (found_line, kind) == (line, "error"), message
    return message
