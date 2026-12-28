# SPDX-License-Identifier: MPL-2.0
"""Which names does the pinned pilot resolve to a feature of the library? (REQ-SWR-067)

A part, an action, a port or a requirement inherits features from the library, and the
pilot looks a name up among them before it looks in the package. For every feature name of
the kernel and systems libraries, and for every place in which the writer uses a name, this
writes a small model with a usage or a definition of that name and asks the pilot.
A place with a `Check` verdict hides a name if the pilot rejects the output; a place with a
`Dump` verdict hides it if the name resolves to a library feature and not to the model.

Usage: python tools/probe_library_features.py --write   (rewrites writer/library_constants.py)
       python tools/probe_library_features.py --check   (exit 1 if the module is out of date)
"""

import keyword
import re
import shutil
import sys
import tempfile
import textwrap
from collections.abc import Callable
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from snakeoil.diagnostics import Diagnostics
from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.runner import ContainerRunner
from snakeoil.translate import read_and_write

MODULE = ROOT / "src" / "snakeoil" / "writer" / "library_constants.py"
LIBRARIES = ("Kernel Libraries/Kernel Semantic Library", "Systems Library")
DECLARATION = re.compile(
    r"(?:feature|ref|part|item|action|state|port|attribute|connection|interface|calc|"
    r"constraint|requirement|occurrence|event|exhibit|perform|end|in|out|inout|step|expr|"
    r"inv|bool|connector|binding|succession|flow|concern|portion|view|viewpoint|rendering|verification|allocation|case|analysis|individual|snapshot|timeslice|message|enum|metadata|actor|stakeholder|objective|subject)\s+(?:all\s+)?(?:<[^>]*>\s*)?([a-z][A-Za-z0-9_]*)"
    r"\s*(?:[:;\[{=]|subsets|redefines|:>)"
)
KEYWORDS = {
    "def", "for", "the", "all", "not", "and", "xor", "ref", "part", "item", "action",
    "state", "port", "attribute", "connection", "interface", "calc", "constraint",
    "requirement", "occurrence", "event", "exhibit", "perform", "end", "inout", "step",
    "expr", "inv", "bool", "connector", "binding", "succession", "flow", "feature",
    "readonly", "derived", "var", "const", "out", "objects", "from", "then", "first",
    "if", "else", "accept", "send", "assert", "assume", "require", "satisfy", "verify",
    "view", "viewpoint", "allocate", "analysis", "case", "concern", "enum", "metadata",
    "package", "private", "public", "protected", "return", "render", "subject",
    "transition", "use", "variant", "variation", "individual", "snapshot", "timeslice",
    "standard", "library", "language", "comment", "doc", "dependency", "filter",
    "import", "alias", "about", "locale", "rep", "stakeholder", "actor", "conjugate",
    "message", "of", "to", "via", "by", "at", "is", "as", "in", "do", "entry", "exit",
}  # fmt: skip

PORT = "class MP(PortDef):\n    m: Port[Out, int]\n"
ACTION = "class A(Action):\n    class B(Action):\n        mp: Param[Out, int]\n"
IMPORTS = (
    "from snakeoil import (\n    Action, Attribute, assert_constraint, Conjugate, In, Out, Param, Part, Port, PortDef,"
    " Requirement, attribute, connect, flow, perform, ref, requirement, satisfy,"
    " usage,\n)\n\n\n"
)
Probe = Callable[[str], str]
CHUNK = 400  # files for the pilot in one run

# Places where the pilot rejects the output of a name that means a library feature.
REJECT: dict[str, Probe] = {
    "perform": lambda n: (
        f"{PORT}\n\n{ACTION}\n\n{n} = A()\n\n\nclass Car(Part):\n    q: MP\n"
        f"    perform({n}.B, mp=q.m)  # noqa: F821\n"
    ),
    "interface": lambda n: (
        f"{PORT}\n\nclass Act(Action):\n    class P(Action):\n        o: Param[Out, int]\n\n"
        "    class Q(Action):\n        i: Param[In, int]\n\n    f = flow(P.o, Q.i)\n\n\n"
        f"{n} = Act()\n\n\nclass Room(Part):\n    class X(Part):\n        p: MP\n\n"
        "    class Y(Part):\n        p: Conjugate[MP]\n\n"
        f"    link = connect(X.p, Y.p, perform={n}.f)\n"
    ),
    "binding": lambda n: (
        f"{PORT}\n\n{ACTION}\n\na = A()\n\n\nclass Car(Part):\n    {n}: MP\n"
        f"    perform(a.B, mp={n}.m)  # noqa: F821\n"
    ),
    # inside a relation the pilot looks a name up in the constraint itself first
    "relation": lambda n: (
        "class W(Part):\n    w: attribute[float]\n\n\n"
        f"class Car(Part):\n    {n}: W\n"
        f"    assert_constraint(lambda c: c.{n}.w > 0.0)\n"
    ),
    "type_part": lambda n: f"class {n}(Part): ...\n\n\nclass Car(Part):\n    x: {n}\n",
    "type_port": lambda n: (
        f"class {n}(Attribute): ...\n\n\nclass MP(PortDef):\n    m: Port[Out, {n}]\n"
    ),
    "type_action": lambda n: (
        f"class {n}(Attribute): ...\n\n\nclass Act(Action):\n"
        f"    class P(Action):\n        r: Param[Out, {n}]\n"
    ),
    "type_attribute": lambda n: (
        f"class {n}(Attribute): ...\n\n\nclass V(Attribute):\n    x: attribute[{n}]\n"
    ),
    "subject_type": lambda n: (
        f"class {n}(Part):\n    v: attribute[int]\n\n\n"
        f'@requirement(id="R-1")\nclass R:\n    subject = {n}\n\n    @staticmethod\n'
        f"    def constraint(t: {n}) -> bool:\n        return t.v > 0\n"
    ),
    "subject_name": lambda n: (
        "class Th(Part):\n    v: attribute[int]\n\n\n"
        f'@requirement(id="R-1")\nclass R:\n    subject = Th\n\n    @staticmethod\n'
        f"    def constraint({n}: Th) -> bool:\n        return {n}.v > 0\n"
    ),
}


def candidates(library: Path) -> list[str]:
    """Every feature name that the kernel and systems libraries declare."""
    names: set[str] = set()
    for folder in LIBRARIES:
        for file in sorted((library / folder).glob("*.*ml")):
            text = re.sub(r"/\*.*?\*/", "", file.read_text("utf-8"), flags=re.DOTALL)
            names |= set(DECLARATION.findall(text))
    return sorted(
        n
        for n in names
        if len(n) > 2 and n.isidentifier() and not keyword.iskeyword(n)
        and n not in KEYWORDS
    )  # fmt: skip


def translate(source: str, folder: Path, name: str) -> str | None:
    """The SysML text of a probe, without the rule that is being measured."""
    file = folder / f"{name}.pyoil"
    file.write_text(IMPORTS + source, "utf-8")
    diagnostics = Diagnostics()
    with (
        mock.patch("snakeoil.writer.structure.report_hidden"),
        mock.patch("snakeoil.writer.requirements.report_captured"),
    ):
        text = read_and_write(file, diagnostics, sys.stderr)
    return None if diagnostics.has_errors or not text else text


class Pilot(ContainerRunner):
    """Runs the checker and the dump over many files in one container."""

    def run_many(self, files: list[Path], program: str, tag: str) -> str:
        engine = shutil.which("podman") or shutil.which("docker")
        if engine is None:
            raise PilotUnavailable("no container engine found")
        pilot = self._ensure_pilot(tag)
        jar = next((pilot / "sysml").glob("*-all.jar"))
        self._ensure_checker(engine, pilot, jar)
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            shutil.copy(ROOT / "tools" / f"{program}.java", work)
            arguments = []
            for file in files:
                shutil.copy(file, work / file.name)
                arguments.append(f"/work/{file.name}")
            if program == "Dump":
                arguments = [x for a in arguments for x in (a, a + ".model")]
            mounts = [(pilot, "/pilot", True), (work, "/work", False)]
            output = self._container(
                engine,
                mounts,
                "java",
                "-Xss512m",
                "-cp",
                f"/pilot/classes:/pilot/sysml/{jar.name}",
                f"/work/{program}.java",
                "/pilot/sysml/sysml.library",
                *arguments,
            )
            if program == "Dump":
                return (
                    "".join(
                        (work / f"{f.name}.model").read_text("utf-8") for f in files
                    )
                    or output
                )
            return output


def rejected(pilot: Pilot, tag: str, names: list[str], make: Probe) -> set[str]:
    """The names for which the pilot rejects the probe."""
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        files = []
        probes: dict[str, str] = {}
        for index, name in enumerate(names):
            # A neutral file name: the module name is the package, and a package named
            # like a library feature would change the verdict (A-57).
            key = f"P{index}"
            text = translate(make(name), work, key)
            if text is None:
                continue
            probes[key] = name
            file = work / f"{key}.sysml"
            file.write_text(text, "utf-8")
            files.append(file)
        if not files:
            raise PilotUnavailable("no probe of this place translates")
        output = ""
        for start in range(0, len(files), CHUNK):  # one long run overflows the stack
            output += pilot.run_many(files[start : start + CHUNK], "Check", tag)
    found = re.findall(r"== /work/(\w+)\.sysml -> (\w+)", output)
    if len(found) != len(files):
        raise PilotUnavailable(f"{len(found)} verdicts for {len(files)} probes")
    return {probes[key] for key, verdict in found if verdict == "REJECTED"}


def resolved(pilot: Pilot, tag: str, names: list[str], place: str) -> set[str]:
    """The names that the pilot resolves to a feature of the library, in one model."""
    contexts: Callable[[str], str] = {
        "satisfy": lambda n: f'    s_{n} = satisfy(Stop, by="{n}")\n',
        "ref": lambda n: f"    {n} = ref({n})\n",
    }[place]
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        source = "class Stop(Requirement): ...\n\n\nclass Lamp(Part): ...\n\n\n"
        source += "".join(f"{n} = Lamp()\n\n\n" for n in names)
        source += "@usage\nclass Ctx(Part):\n" + "".join(contexts(n) for n in names)
        text = translate(source, work, "Probe")
        if text is None:
            raise PilotUnavailable("the probe model does not translate")
        file = work / "Probe.sysml"
        file.write_text(text, "utf-8")
        dump = pilot.run_many([file], "Dump", tag)
    pattern = "memberElement" if place == "satisfy" else "redefinedFeature"
    targets = re.findall(pattern + r"->(\S+)", dump)
    if len(targets) != len(names):
        raise PilotUnavailable(
            f"{place}: {len(targets)} of {len(names)} names resolved"
        )
    return {n for n in names if f"Probe::{n}" not in targets}


def derive(names: list[str] | None = None) -> dict[str, set[str]]:
    """The set of names for each place, asked of the pinned pilot."""
    tag = read_pins(ROOT).pilot_tag
    pilot = Pilot(ROOT)
    root = pilot._ensure_pilot(tag) / "sysml" / "sysml.library"
    names = names or candidates(root)
    found = {place: resolved(pilot, tag, names, place) for place in ("satisfy", "ref")}
    for place, make in REJECT.items():
        found[place] = rejected(pilot, tag, names, make)
    return found


def render(found: dict[str, set[str]]) -> str:
    """The text of the module for these sets."""
    lines = [
        "# SPDX-License-Identifier: MPL-2.0",
        '"""Names that the pinned pilot resolves to a feature of the library (REQ-SWR-067).',
        "",
        "A part, an action, a port or a requirement inherits features from the library; the",
        "pilot looks a name up among them first. Each set below is a place in which the",
        "writer uses a name, and holds the names that mean the feature there and not the",
        "usage or the definition of the model. Generated by `tools/probe_library_features.py`",
        "for the release in `tools/pins.toml`; do not edit by hand.",
        '"""',
        "",
        "",
        "from types import MappingProxyType",
        "from typing import Final",
        "",
        "",
        "def _names(text: str) -> frozenset[str]:",
        "    return frozenset(text.split())",
        "",
        "",
    ]
    for place in sorted(found):
        words = textwrap.wrap(" ".join(sorted(found[place])), 84)
        if not words:
            lines += [f"{place.upper()}: Final[frozenset[str]] = frozenset()", ""]
            continue
        lines.append(f"{place.upper()}: Final = _names(")
        lines += [
            f'    "{w} "' if i < len(words) - 1 else f'    "{w}"'
            for i, w in enumerate(words)
        ]
        lines += [")", ""]
    lines.append("PLACES: Final = MappingProxyType(")
    lines.append("    {")
    lines += [f'        "{p}": {p.upper()},' for p in sorted(found)]
    lines += ["    }", ")", ""]
    return "\n".join(lines)


def main(arguments: list[str]) -> int:
    if arguments not in (["--write"], ["--check"]):
        print("usage: probe_library_features.py --write | --check", file=sys.stderr)
        return 2
    try:
        found = derive()
    except PilotUnavailable as problem:
        print(f"probe_library_features: {problem}", file=sys.stderr)
        return 2
    if arguments == ["--write"]:
        MODULE.write_text(render(found), "utf-8")
        return 0
    from snakeoil.writer.library_constants import PLACES

    stale = False
    for place in sorted(set(found) | set(PLACES)):
        mine, pilot = set(PLACES.get(place, ())), found.get(place, set())
        if mine != pilot:
            stale = True
            print(
                f"{place}: only in the module {sorted(mine - pilot)}, "
                f"only in the pilot {sorted(pilot - mine)}",
                file=sys.stderr,
            )
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
