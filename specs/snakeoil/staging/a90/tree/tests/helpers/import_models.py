"""Sets of model files and small tools of the import checks (G-IMPORT.PAIR, TR-IMP-001).

A set is written as {"car": source, ...}; each check gives it a temporary folder.
"""

import io
import re
from dataclasses import dataclass
from pathlib import Path

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[2]
PAIR = ROOT / "examples" / "import_pair" / "singly"
GOLDEN = ROOT / "tests" / "helpers" / "golden" / "imports"

ENGINE = "from snakeoil import Part\n\n\nclass Engine(Part): ...\n"
CAR = (
    "from engine import Engine\n"
    "from snakeoil import Part\n\n\n"
    "class Car(Part):\n"
    "    motor: Engine\n"
)

# FB-01 and REQ-IMP-020: two files with a class of the same name
CARS = (
    "from snakeoil import Part, attribute\n\n\n"
    "class Engine(Part):\n    power: attribute[float]\n\n\n"
    "class Car(Part):\n    engine: Engine\n"
)
BOATS = (
    "from snakeoil import Part, attribute\n\n\n"
    "class Engine(Part):\n    mass: attribute[float]\n\n\n"
    "class Boat(Part):\n    motor: Engine\n"
)

# TC-IMP-019 and TC-IMP-026: `Mid` stands in both files, `eng` comes from `Root`
REDEFINED = {
    "left": (
        "from snakeoil import Part, attribute\n\n\n"
        "class E(Part):\n    mass: attribute[float]\n\n\n"
        "class Root(Part):\n    eng: E\n\n\n"
        "class Mid(Part):\n    other: attribute[float]\n"
    ),
    "right": (
        "from left import Root\n"
        "from snakeoil import Part, attribute\n\n\n"
        "class Mid(Root):\n    more: attribute[float]\n\n\n"
        "class B(Mid):\n    extra: attribute[float]\n"
    ),
    "top": (
        "from left import E, Mid, Root\n"
        "from right import B\n"
        "from snakeoil import Part, redefines\n\n\n"
        "class X(B):\n    eng: E = redefines(Root.eng)\n\n\n"
        "class Y(Part):\n    m: Mid\n"
    ),
}


@dataclass(frozen=True)
class Problem:
    """One error or warning of the standard error."""

    file: str  # without its folder
    line: int
    kind: str
    message: str


@dataclass(frozen=True)
class SetResult:
    """One run of the translate command and the files in the output folder."""

    code: int
    out: str
    err: str
    results: dict[str, str]

    @property
    def problems(self) -> list[Problem]:
        """The errors and warnings, in their order."""
        found = re.finditer(
            r"^(.+?):(\d+):\d+: (error|warning): (.*)$", self.err, re.MULTILINE
        )
        return [Problem(Path(m[1]).name, int(m[2]), m[3], m[4]) for m in found]


def write_set(folder: Path, files: dict[str, str]) -> None:
    """Write each source as `<name>.pyoil`; a name may hold a folder."""
    for name, source in files.items():
        path = folder / f"{name}.pyoil"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")


def run(model: Path, output: Path | None) -> SetResult:
    """Translate the model as the command does; read what the output folder holds."""
    out, err = io.StringIO(), io.StringIO()
    argv = [str(model)] if output is None else [str(model), "-o", str(output)]
    code = main(argv, stdout=out, stderr=err)
    found = output.parent.iterdir() if output is not None else ()
    results = {p.name: p.read_text("utf-8") for p in found}
    return SetResult(code, out.getvalue(), err.getvalue(), results)


def translate_set(
    folder: Path, files: dict[str, str], named: str = "car", output: str = ""
) -> SetResult:
    """Write the set, translate the named file with `-o` into the folder `out`."""
    write_set(folder, files)
    (folder / "out").mkdir(exist_ok=True)
    target = folder / "out" / (output or f"{named}.sysml")
    return run(folder / f"{named}.pyoil", target)


def translated(folder: Path, files: dict[str, str], named: str = "car") -> str:
    """The result of the named file of a set without a fault."""
    result = translate_set(folder, files, named)
    errors = [p for p in result.problems if p.kind == "error"]
    assert (result.code, errors) == (0, []), result.err
    return result.results[f"{named}.sysml"]


def only_error(result: SetResult, file: str, line: int) -> str:
    """The message of the single error, at that place; exit code 1 and no result."""
    assert result.code == 1, result.err
    assert result.results == {}
    ((problem),) = [p for p in result.problems if p.kind == "error"]
    assert (problem.file, problem.line) == (f"{file}.pyoil", line), result.err
    return problem.message


def line_of(source: str, snippet: str) -> int:
    """The line of the only place of the snippet, counted in the source."""
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1
