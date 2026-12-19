# SPDX-License-Identifier: MPL-2.0
"""Do two SysML files mean the same? (REQ-REF-011, REQ-REF-012)

The pinned OMG pilot resolves both files. Their models are compared as multisets of
elements, each with its owners: layout and the order of members do not count, the order
of connection ends and parameters does.
Usage: python tools/model_compare.py <expected.sysml> <actual.sysml>
"""

import difflib
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.runner import ContainerRunner

ROOT = Path(__file__).resolve().parents[1]


def _short(head: str) -> str:
    """What an element is called in the path of the elements it owns."""
    name = re.search(r"declaredName=(\S+)", head)
    kind = head.split()[0]
    position = re.search(r" position=(\d+)", head)
    if position:
        return f"{name[1] if name else kind}#{position[1]}"
    if name:
        return name[1]
    return "" if kind.endswith("Membership") else kind


def elements(dump: str) -> Counter[str]:
    """The lines of a dumped model, each as `owner / owner || element`."""
    stack: list[str] = []
    found: Counter[str] = Counter()
    for line in dump.splitlines():
        depth = (len(line) - len(line.lstrip())) // 2
        del stack[depth:]
        stack.append(line.strip())
        owners = " / ".join(x for s in stack[1:-1] if (x := _short(s)))
        found[f"{owners} || {line.strip()}"] += 1
    return found


def differences(expected: str, actual: str) -> list[str]:
    """`- element` for what only the expected model has, `+ element` for the actual.

    The dumps are canonical trees: equal models give equal texts. Where only the place of
    an element differs, under an element without a name, the lines of the trees are shown.
    """
    if expected == actual:
        return []
    one, other = elements(expected), elements(actual)
    found = sorted(f"- {n}x {e}" for e, n in (one - other).items()) + sorted(
        f"+ {n}x {e}" for e, n in (other - one).items()
    )
    if found:
        return found
    lines = difflib.unified_diff(
        expected.splitlines(), actual.splitlines(), lineterm="", n=2
    )
    return [f"moved: {line}" for line in list(lines)[2:]]


class ModelRunner(ContainerRunner):
    """Resolves SysML files with the pilot in the development container."""

    def models(self, files: list[Path], tag: str) -> list[str]:
        """The dumped model of each file, in the order given."""
        engine = shutil.which("podman") or shutil.which("docker")
        if engine is None:
            raise PilotUnavailable("no container engine found")
        pilot = self._ensure_pilot(tag)
        jar = next((pilot / "sysml").glob("*-all.jar"), None)
        if jar is None:
            raise PilotUnavailable(f"no pilot jar found in {pilot}")
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            shutil.copy(self.root / "tools" / "Dump.java", work)
            arguments: list[str] = []
            for index, file in enumerate(files):
                shutil.copy(file, work / f"{index}.sysml")
                arguments += [f"/work/{index}.sysml", f"/work/{index}.model"]
            mounts = [(pilot, "/pilot", True), (work, "/work", False)]
            classpath = f"/pilot/sysml/{jar.name}"
            output = self._container(
                engine,
                mounts,
                "java",
                "-cp",
                classpath,
                "/work/Dump.java",
                "/pilot/sysml/sysml.library",
                *arguments,
            )
            results = [work / f"{index}.model" for index in range(len(files))]
            if not all(r.is_file() for r in results):
                raise PilotUnavailable(f"the pilot did not resolve: {output[-2000:]}")
            return [r.read_text("utf-8") for r in results]


def compare(pairs: list[tuple[Path, Path]]) -> list[list[str]]:
    """The differences of each (expected, actual) pair of files."""
    files = [file for pair in pairs for file in pair]
    models = ModelRunner(ROOT).models(files, read_pins(ROOT).pilot_tag)
    return [differences(a, b) for a, b in zip(models[::2], models[1::2], strict=True)]


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print(
            "usage: model_compare.py <expected.sysml> <actual.sysml>", file=sys.stderr
        )
        return 2
    try:
        (found,) = compare([(Path(arguments[0]), Path(arguments[1]))])
    except (OSError, PilotUnavailable) as problem:
        print(f"model_compare: {problem}", file=sys.stderr)
        return 2
    print("\n".join(found) if found else "equal")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
