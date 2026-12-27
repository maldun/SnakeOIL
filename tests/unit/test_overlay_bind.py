# SPDX-License-Identifier: MPL-2.0
"""`bind` leaves nothing behind when it runs, so the overlay must not lose it (F-2).

In building code it stops the run at its line (NFR-3); where the model writes it in a
class of its own it stays as written.
"""

import io
from pathlib import Path

import pytest

from snakeoil.overlay.build import main
from snakeoil.translate import main as translate

HEAD = """import snakeoil
from snakeoil import Part, attribute, bind
from snakeoil import bind as join


class Motor(Part):
    speed: attribute[float]


class Gearbox(Part):
    input_speed: attribute[float]


"""

ENDS = "(Motor.speed, Gearbox.input_speed)"

BUILT = """def make():
    class Box(Part):
        motor: Motor
        gearbox: Gearbox
        {call}{ends}

    globals()["Box"] = Box


make()
"""


def overlay(folder: Path, body: str) -> tuple[int, str, str]:
    """Exit code, messages and plain model of the overlay on HEAD and the body."""
    model = folder / "m.pyoil"
    model.write_text(HEAD + body, encoding="utf-8")
    stderr = io.StringIO()
    code = main([str(model)], stderr=stderr)
    target = folder / "m.pure.pyoil"
    return code, stderr.getvalue(), target.read_text() if target.exists() else ""


def line_of(body: str, text: str) -> int:
    lines = (HEAD + body).splitlines()
    return next(n for n, line in enumerate(lines, 1) if text in line)


@pytest.mark.parametrize("call", ["bind", "snakeoil.bind", "join"])
def test_a_bind_in_building_code_stops_the_run(tmp_path: Path, call: str) -> None:
    """A class built in a function cannot keep its `bind` (NFR-3).

    Example: `bind(Motor.speed, Gearbox.input_speed)` in `make`.
    """
    body = BUILT.format(call=call, ends=ENDS)

    # Given a bind in a built class / When the overlay runs
    code, messages, text = overlay(tmp_path, body)

    # Then it stops at that line and writes nothing
    assert (code, text) == (1, ""), messages
    assert "would be lost" in messages
    assert f'm.pyoil", line {line_of(body, ENDS)}\n' in messages


def test_a_bind_in_a_loop_stops_the_run(tmp_path: Path) -> None:
    """Also a `bind` directly in a loop.

    Example: `for n in [1]: bind(...)`.
    """
    # Given a bind in a loop / When the overlay runs / Then it stops
    body = f"for n in [1]:\n    bind{ENDS}\n"

    code, messages, text = overlay(tmp_path, body)

    assert (code, text) == (1, ""), messages
    assert "would be lost" in messages


def test_a_bind_of_a_plain_class_stays_beside_building_code(tmp_path: Path) -> None:
    """The kept class is copied with its statement.

    Example: `bind(motor.speed, gearbox.input_speed)` in `Drive`.
    """
    # Given a class with a bind, written beside building code
    body = (
        "class Drive(Part):\n    motor: Motor = Motor()\n"
        "    gearbox: Gearbox = Gearbox()\n"
        "    bind(motor.speed, gearbox.input_speed)\n\n\n"
        'for n in ["Spare"]:\n    globals()[n] = type(n, (Part,), {})\n'
    )

    # When the overlay runs
    code, messages, text = overlay(tmp_path, body)

    assert code == 0, messages
    assert "    bind(motor.speed, gearbox.input_speed)\n" in text

    # Then the written file keeps the bind, and the core translates it
    out = io.StringIO()
    plain = str(tmp_path / "m.pure.pyoil")
    assert translate([plain], stdout=out, stderr=io.StringIO()) == 0
    assert "bind motor.speed = gearbox.input_speed;" in out.getvalue()


def test_a_bind_at_the_top_level_is_told_by_the_core(tmp_path: Path) -> None:
    """It is kept, so the core reports it (REQ-DGN-039) and it is not dropped.

    Example: `bind(...)` after the classes, beside building code.
    """
    # Given a top level bind / When the overlay runs / Then the core's error
    body = f'bind{ENDS}\nfor n in ["A"]:\n    globals()[n] = type(n, (Part,), {{}})\n'

    code, messages, text = overlay(tmp_path, body)

    assert (code, text) == (1, ""), messages
    assert "bind must be" in messages


def test_a_function_of_the_model_named_bind_is_its_own(tmp_path: Path) -> None:
    """Only the `bind` of the language is meant.

    Example: the model defines `def bind(a)` and calls it in a loop.
    """
    # Given an own `bind` / When the overlay runs / Then no message about it
    body = (
        "def bind(name):\n    globals()[name] = type(name, (Part,), {})\n\n\n"
        'for n in ["A"]:\n    bind(n)\n'
    )

    code, messages, _ = overlay(tmp_path, body)

    assert code == 0, messages


@pytest.mark.parametrize("call", ["bind", "snakeoil.bind", "join"])
def test_the_message_for_a_lost_bind_asks_for_a_class_of_its_own(
    tmp_path: Path, call: str
) -> None:
    """At the top level itself `bind` is an error, so the message must not send the
    user there (REQ-DGN-039).

    Example: `bind(...)` in `make`.
    """
    # Given a bind in a built class / When the overlay runs
    _, messages, _ = overlay(tmp_path, BUILT.format(call=call, ends=ENDS))

    # Then the message names the place where it can be written
    assert (
        "'bind' inside building code would be lost: "
        "write it in a class of its own at the top level" in messages
    )


@pytest.mark.parametrize(
    ("name", "call"),
    [
        ("comment", 'comment("text")'),
        ("doc", 'doc("text", about=Motor)'),
        ("public_import", "public_import(Motor)"),
    ],
)
def test_the_message_for_other_lost_calls_asks_for_the_top_level(
    tmp_path: Path, name: str, call: str
) -> None:
    """These are written at the top level itself.

    Example: `comment("text")` in a loop.
    """
    # Given such a call in building code / When the overlay runs
    body = f"from snakeoil import {name}\n\nfor n in [1]:\n    {call}\n"
    code, messages, _ = overlay(tmp_path, body)

    # Then the message says the top level, without a class
    assert code == 1, messages
    wanted = f"'{name}' inside building code would be lost: write it at the top level"
    assert wanted in messages
    assert "class of its own" not in messages
