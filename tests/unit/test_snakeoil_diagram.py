# SPDX-License-Identifier: MPL-2.0
"""The drawing of the Emacs mode: what is drawn, and which connections are refused.

REQ-EMC-017 to REQ-EMC-022 (`specs/snakeoil/emacs-mode.md`); the clicks are tested in
`tools/emacs/snakeoil-mode-tests.el`.
"""

import hashlib
import io
import json
import shutil
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import make_sbom
import snakeoil_diagram as diagram

LIST = '''"""A reading list."""

from snakeoil import Conjugate, In, Out, Part, Port, PortDef, connect


class Titles(PortDef):
    """Titles go out, the list comes back."""

    add: Port[Out, str]
    shown: Port[In, str]


class Other(PortDef):
    """Something else."""

    ping: Port[Out, bool]


class App(Part):
    """The application."""

    class ReadingList(Part):
        """Keeps the titles."""

        window: Conjugate[Titles]
        spare: Conjugate[Titles]

    class Window(Part):
        """Shows them."""

        books: Titles
        more: Titles
        bell: Other

    show = connect(Window.books, ReadingList.window)
'''

PLAIN = '''"""Plain ports."""

from snakeoil import In, Out, Part, Port


class Sensor(Part):
    """Measures."""

    level: Port[Out, float]
    alarm: Port[Out, bool]


class Plant(Part):
    """Two parts by usage."""

    first: Sensor
    second: Sensor

    class Probe(Part):
        """Measures inside."""

        level: Port[Out, float]
        alarm: Port[Out, bool]

    class Display(Part):
        """Shows."""

        shown: Port[In, float]
        lit: Port[In, float]
'''

NEEDS_NODE = pytest.mark.skipif(
    shutil.which("node") is None, reason="Node is not installed"
)


def line_of(text: str, wanted: str) -> int:
    return text.splitlines().index(wanted) + 1


@NEEDS_NODE
def test_the_part_is_drawn_with_its_inner_parts_ports_and_lines() -> None:
    found = diagram.draw(LIST, "list.pyoil")
    assert (found["part"], found["line"]) == ("App", line_of(LIST, "class App(Part):"))
    boxes = {b["name"]: b for b in found["boxes"]}
    assert sorted(boxes) == ["ReadingList", "Window"]
    assert boxes["Window"]["line"] == line_of(LIST, "    class Window(Part):")
    ports = {p["id"]: p for p in found["ports"]}
    # What goes out stands on the right, what comes in on the left.
    assert (ports["Window.books"]["side"], ports["ReadingList.window"]["side"]) == (
        "EAST",
        "WEST",
    )
    assert ports["ReadingList.window"]["type"] == "Conjugate[Titles]"
    [show] = found["lines"]
    assert (show["name"], show["ends"]) == (
        "show",
        ["Window.books", "ReadingList.window"],
    )
    assert show["line"] == line_of(
        LIST, "    show = connect(Window.books, ReadingList.window)"
    )
    start, end = show["points"][0], show["points"][-1]
    for point, port in (
        (start, ports["Window.books"]),
        (end, ports["ReadingList.window"]),
    ):
        assert port["x"] - 1 <= point[0] <= port["x"] + port["width"] + 1
        assert port["y"] - 1 <= point[1] <= port["y"] + port["height"] + 1
    for one, other in zip(show["points"], show["points"][1:], strict=False):
        assert one[0] == other[0] or one[1] == other[1]  # right angles only
    window, reading = boxes["Window"], boxes["ReadingList"]
    assert (
        window["x"] + window["width"] <= reading["x"]
    )  # the sender stands left of the receiver
    assert found["problems"] == []


@NEEDS_NODE
def test_the_part_at_a_line_is_drawn_and_usages_count_as_inner_parts() -> None:
    text = LIST + "\n\n" + PLAIN.split("\n", 3)[3]
    found = diagram.draw(text, "both.pyoil", line=line_of(text, "    first: Sensor"))
    assert found["part"] == "Plant"
    assert sorted(b["name"] for b in found["boxes"]) == [
        "Display",
        "Probe",
        "first",
        "second",
    ]
    assert {p["id"]: p["side"] for p in found["ports"]}["first.level"] == "EAST"


@NEEDS_NODE
def test_problems_of_the_reader_are_listed() -> None:
    text = LIST.replace("bell: Other", "bell: Missing")
    found = diagram.draw(text, "list.pyoil")
    assert any("Missing" in problem for problem in found["problems"])


def test_a_connection_that_fits_is_proposed_below_the_others() -> None:
    found = diagram.check(LIST, "list.pyoil", "ReadingList.spare", "Window.more")
    assert found["ok"], found["reason"]
    # The end that sends comes first.
    assert (
        found["text"] == "    more_to_spare = connect(Window.more, ReadingList.spare)"
    )
    assert found["after"] == line_of(
        LIST, "    show = connect(Window.books, ReadingList.window)"
    )
    without = LIST.replace("    show = connect(Window.books, ReadingList.window)\n", "")
    first = diagram.check(without, "list.pyoil", "Window.books", "ReadingList.window")
    assert first["after"] == line_of(
        without, "        bell: Other"
    )  # the end of the class


@pytest.mark.parametrize(
    ("text", "first", "second", "reason"),
    [
        (LIST, "Window.books", "Window.more", "both ends are on Window"),
        (LIST, "Window.books", "ReadingList.nothing", "ReadingList.nothing is no port"),
        (LIST, "Window.more", "Window.books", "both ends are on Window"),
        (
            LIST,
            "ReadingList.window",
            "ReadingList.spare",
            "both ends are on ReadingList",
        ),
        (
            LIST,
            "Window.bell",
            "ReadingList.spare",
            "Other does not fit Conjugate[Titles]",
        ),
        (LIST, "Window.books", "ReadingList.window", "already connected by show"),
        (PLAIN, "first.level", "second.level", "two outputs"),
        (PLAIN, "Display.shown", "Display.lit", "both ends are on Display"),
        (PLAIN, "Probe.alarm", "Display.lit", "bool does not fit float"),
        # SnakeOIL itself connects only ports of a port definition, of nested parts.
        (PLAIN, "Probe.level", "Display.shown", "SnakeOIL does not accept it: line"),
        (PLAIN, "first.level", "Display.shown", "SnakeOIL does not accept it: line"),
    ],
)
def test_a_connection_that_does_not_fit_is_refused(
    text: str, first: str, second: str, reason: str
) -> None:
    found = diagram.check(text, "model.pyoil", first, second)
    assert not found["ok"]
    assert reason in str(found["reason"])


def test_two_definitions_without_conjugate_are_refused() -> None:
    text = LIST.replace("spare: Conjugate[Titles]", "spare: Titles")
    found = diagram.check(text, "list.pyoil", "Window.more", "ReadingList.spare")
    assert not found["ok"]
    assert "one end must be Conjugate[Titles]" in str(found["reason"])


def test_a_name_that_is_taken_gets_a_number() -> None:
    text = LIST.replace(
        "    show = connect", "    more_to_spare = 1\n    show = connect"
    )
    found = diagram.check(text, "list.pyoil", "Window.more", "ReadingList.spare")
    assert (
        found["text"] == "    more_to_spare_2 = connect(Window.more, ReadingList.spare)"
    )


def test_without_node_it_says_so(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(shutil, "which", lambda _name: None)
    with pytest.raises(diagram.DrawError, match="Node"):
        diagram.draw(LIST, "list.pyoil")


def test_from_the_command_line(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "stdin", io.StringIO(LIST))
    assert (
        diagram.main(["check", "list.pyoil", "Window.more", "ReadingList.spare"]) == 0
    )
    assert json.loads(capsys.readouterr().out)["ok"]
    monkeypatch.setattr(sys, "stdin", io.StringIO("class (:"))
    assert diagram.main(["check", "list.pyoil", "A.b", "C.d"]) == 0
    assert "syntax" in json.loads(capsys.readouterr().out)["reason"]
    assert diagram.main(["fly"]) == 2


def test_the_copy_of_elk_is_pinned_and_listed() -> None:
    pins = tomllib.loads((ROOT / "tools/pins.toml").read_text("utf-8"))
    copy = ROOT / "tools/emacs/elk/elk.bundled.js"
    assert hashlib.sha256(copy.read_bytes()).hexdigest() == pins["elkjs_sha256"]
    written = json.loads(json.dumps(make_sbom.build()))
    listed = [c for c in written["components"] if c["name"] == "elkjs"]
    assert [(c["version"], c["hashes"][0]["content"]) for c in listed] == [
        (pins["elkjs_version"], pins["elkjs_sha256"])
    ]
    committed = json.loads((ROOT / "sbom.cdx.json").read_text("utf-8"))
    assert committed == written
