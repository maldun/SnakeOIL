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
from typing import cast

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


def test_a_connection_is_proposed_below_both_of_its_parts() -> None:
    # A connection above the class of one end is refused by SnakeOIL (REQ-SRD-020):
    # the new line goes below the last connection and below both classes.
    printer = '''
    class Printer(Part):
        """Prints them."""

        paper: Conjugate[Titles]
'''
    text = LIST.replace(
        '    """The application."""\n', '    """The application."""\n' + printer
    )
    found = diagram.check(text, "list.pyoil", "Printer.paper", "Window.more")
    assert found["ok"], found["reason"]
    assert found["after"] == line_of(
        text, "    show = connect(Window.books, ReadingList.window)"
    )
    # Printer below the connection: the new line goes below Printer.
    text = LIST + printer
    found = diagram.check(text, "list.pyoil", "Printer.paper", "Window.more")
    assert found["ok"], found["reason"]
    assert found["after"] == line_of(text, "        paper: Conjugate[Titles]")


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


# REQ-EMC-017 (nested parts), 025 to 028 (arrowheads, region, opening, removing)

NESTED = '''"""Parts inside parts."""

from snakeoil import Conjugate, In, Out, Part, Port, PortDef, connect


class Titles(PortDef):
    """Both ways."""

    add: Port[Out, str]
    shown: Port[In, str]


class Ping(PortDef):
    """Out only."""

    ping: Port[Out, bool]


class Ask(PortDef):
    """In only."""

    answer: Port[In, bool]


class Outer(Part):
    """The whole."""

    class Hub(Part):
        """Has parts of its own."""

        feed: Ping
        asked: Ask

        class Left(Part):
            """Sends."""

            out: Titles
            more: Titles

        class Right(Part):
            """Receives."""

            back: Conjugate[Titles]
            spare: Conjugate[Titles]

        link = connect(
            Left.out, Right.back
        )

    class Screen(Part):
        """Shows."""

        view: Conjugate[Ping]
        asks: Conjugate[Ask]

    class Spare(Part):
        """Stands aside."""

        bell: Ping

    show = connect(Hub.feed, Screen.view)
    ask = connect(Hub.asked, Screen.asks)
'''


def lines_by_name(found: diagram.Json) -> dict[str, diagram.Json]:
    return {str(x["name"]): x for x in cast("list[diagram.Json]", found["lines"])}


@NEEDS_NODE
def test_the_innermost_part_with_inner_parts_is_drawn() -> None:
    hub = line_of(NESTED, "    class Hub(Part):")
    outer = line_of(NESTED, "class Outer(Part):")
    found = diagram.draw(
        NESTED, "n.pyoil", line=line_of(NESTED, "            out: Titles")
    )
    assert (found["part"], found["line"], found["parent"]) == ("Hub", hub, outer)
    assert sorted(b["name"] for b in found["boxes"]) == ["Left", "Right"]
    assert list(lines_by_name(found)) == ["link"]
    top = diagram.draw(NESTED, "n.pyoil", line=outer)
    assert (top["part"], top["parent"]) == ("Outer", None)
    opens = {b["name"]: b["opens"] for b in top["boxes"]}
    assert opens == {"Hub": hub, "Screen": None, "Spare": None}


@NEEDS_NODE
def test_each_line_says_where_its_arrowheads_are() -> None:
    [show] = diagram.draw(LIST, "list.pyoil")["lines"]
    assert show["heads"] == ["start", "end"]  # Titles goes both ways
    found = lines_by_name(diagram.draw(NESTED, "n.pyoil"))
    assert found["show"]["heads"] == ["end"]  # Ping: out only, toward the conjugate
    assert found["ask"]["heads"] == ["start"]  # Ask: in only, toward the definition


def test_plain_ports_get_an_arrowhead_at_the_input() -> None:
    sender = diagram.End("A", "level", "out", "float", 1)
    receiver = diagram.End("B", "shown", "in", "float", 2)
    assert diagram.heads(sender, receiver, {}) == ["end"]


@NEEDS_NODE
def test_a_region_draws_only_the_parts_in_it() -> None:
    first = line_of(NESTED, "    class Screen(Part):")
    last = line_of(NESTED, "        bell: Ping")
    found = diagram.draw(NESTED, "n.pyoil", region=(first, last))
    assert found["part"] == "Outer"
    assert found["only"] == ["Screen", "Spare"]
    assert sorted(b["name"] for b in found["boxes"]) == ["Screen", "Spare"]
    assert {p["id"].split(".")[0] for p in found["ports"]} == {"Screen", "Spare"}
    assert found["lines"] == []  # Hub is not drawn, so neither are its connections
    again = diagram.draw(NESTED, "n.pyoil", line=found["line"], only=["Hub", "Screen"])
    assert sorted(lines_by_name(again)) == ["ask", "show"]
    # A region that begins at a part marks that part, not its inside.
    hub = line_of(NESTED, "    class Hub(Part):")
    marked = diagram.draw(NESTED, "n.pyoil", region=(hub, hub + 1))
    assert (marked["part"], marked["only"]) == ("Outer", ["Hub"])


def test_a_region_without_inner_parts_is_refused() -> None:
    line = line_of(NESTED, "        bell: Ping")
    with pytest.raises(diagram.DrawError, match="no inner part"):
        diagram.draw(NESTED, "n.pyoil", region=(line, line))


def test_a_connection_inside_a_nested_part_is_proposed_there() -> None:
    hub = line_of(NESTED, "    class Hub(Part):")
    found = diagram.check(NESTED, "n.pyoil", "Left.more", "Right.spare", line=hub)
    assert found["ok"], found["reason"]
    assert found["text"] == "        more_to_spare = connect(Left.more, Right.spare)"
    assert found["after"] == line_of(NESTED, "        )")


def test_a_connection_is_found_for_removal() -> None:
    hub = line_of(NESTED, "    class Hub(Part):")
    found = diagram.remove(NESTED, "n.pyoil", "link", line=hub)
    assert found["ok"], found["reason"]
    assert (found["first"], found["last"]) == (
        line_of(NESTED, "        link = connect("),
        line_of(NESTED, "        )"),
    )
    assert found["text"] == "link = connect(Left.out, Right.back)"
    missing = diagram.remove(NESTED, "n.pyoil", "show", line=hub)
    assert not missing["ok"]
    assert "no connection named show in Hub" in str(missing["reason"])


def test_the_new_options_from_the_command_line(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    hub = str(line_of(NESTED, "    class Hub(Part):"))
    monkeypatch.setattr(sys, "stdin", io.StringIO(NESTED))
    assert diagram.main(["remove", "n.pyoil", "link", "--line", hub]) == 0
    assert json.loads(capsys.readouterr().out)["ok"]
    calls: list[tuple[object, ...]] = []

    def record(*given: object, **named: object) -> diagram.Json:
        calls.append((given[2:], named))
        return {}

    monkeypatch.setattr(diagram, "draw", record)
    monkeypatch.setattr(sys, "stdin", io.StringIO(NESTED))
    diagram.main(["draw", "n.pyoil", "--from", "3", "--to", "9"])
    diagram.main(["draw", "n.pyoil", "--line", "5", "--only", "A,B"])
    assert calls == [
        ((), {"line": None, "region": (3, 9), "only": None}),
        ((), {"line": 5, "region": None, "only": ["A", "B"]}),
    ]
