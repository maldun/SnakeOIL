# SPDX-License-Identifier: MPL-2.0
"""Top-level limits (T-72, A-81): what the acceptance tests leave open."""

import io
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay
from snakeoil.overlay.problems import DefinitionError
from snakeoil.overlay.run import Run, new_name, parse, run_steps, running
from snakeoil.translate import main

PARTS = "from snakeoil import Part, attribute, requirement\nimport snakeoil as so\n"
CLOCK = "\n\nclass Clock(Part):\n    limit: attribute[float]\n\n\n"
FROM = "from snakeoil import limits\n"
BUILD = (
    "def build(name):\n"
    "    globals()[name] = type(\n"
    '        name, (Part,), {"__annotations__": {"v": attribute[float]}}\n'
    "    )\n\n\n"
    'for n in ("Bell",):\n    build(n)\n'
)


def rule(text: str) -> str:
    """A requirement class with a lambda, which the overlay keeps."""
    head = '@requirement(id="R1")\nclass R1:\n    subject = Clock\n'
    return f"{head}    constraint = lambda c: {text}\n"


def plain(model: Path, text: str) -> tuple[int, str]:
    """Exit code and messages of the overlay for the text."""
    model.write_text(text, encoding="utf-8")
    err = io.StringIO()
    return overlay([str(model)], stderr=err), err.getvalue()


@pytest.mark.req("REQ-TRN-010")
def test_the_overlay_takes_the_recursion_limit_of_the_file(tmp_path: Path) -> None:
    """V-27 in the overlay.

    Example: a sum of 1000 terms below `so.limits(recursion=20000)`.
    """
    # Given a deep rule, the limit in the file, and building code
    text = PARTS + "so.limits(recursion=20000)" + CLOCK
    text += rule("c.limit > " + " + ".join(["1.0"] * 1000)) + "\n\n" + BUILD

    # When the overlay makes the plain model
    code, messages = plain(tmp_path / "m.pyoil", text)

    # Then it is written, with the call
    assert code == 0, messages
    written = (tmp_path / "m.pure.pyoil").read_text(encoding="utf-8")
    assert "limits(recursion=20000)" in written


@pytest.mark.req("REQ-SYN-064")
def test_the_overlay_sees_a_call_that_a_rule_computes_away(tmp_path: Path) -> None:
    """Today the plain model is written without the call, and nothing is said.

    Example: `lambda c: c.limit > 0.0 and so.limits(max_parts=1) is None`.
    """
    # Given / When a call in a rule that does not mention the subject
    text = PARTS + CLOCK + rule("c.limit > 0.0 and so.limits(max_parts=1) is None")
    code, messages = plain(tmp_path / "m.pyoil", text)

    # Then nothing is written
    assert code == 1, messages
    assert "'limits' inside building code would be lost" in messages
    assert not (tmp_path / "m.pure.pyoil").exists()


NEVER_RAN = "warning: this call of 'limits' never ran and is not in the plain model"
CALL = "so.limits(max_parts=1)"


@pytest.mark.req("REQ-SYN-064")
@pytest.mark.parametrize(
    "code",
    [
        f"def helper():\n    {CALL}\n\n\n" + BUILD,
        BUILD + f'    if n == "x":\n        {CALL}\n',
        rule(f"c.limit > 0.0 and (False and {CALL} is None)"),
    ],
    ids=["a helper never called", "a branch of the building loop", "short circuit"],
)
def test_the_overlay_warns_of_a_call_that_never_ran(tmp_path: Path, code: str) -> None:
    """The call is no setting and is not in the plain model: that is said.

    Example: `def helper(): so.limits(max_parts=1)`, never called.
    """
    # Given / When a call in code that the plain model does not copy, and that never runs
    text = PARTS + CLOCK + code
    status, messages = plain(tmp_path / "m.pyoil", text)

    # Then the plain model is written and the line of the call is named
    line = text[: text.index(CALL)].count("\n") + 1
    assert status == 0, messages
    assert f"m.pyoil:{line}: {NEVER_RAN}" in messages


@pytest.mark.req("REQ-SYN-064")
def test_the_overlay_refuses_a_helper_that_a_kept_statement_runs(
    tmp_path: Path,
) -> None:
    """The helper is building code, whichever statement runs it.

    Example: `satisfy(R1, by=helper())`, where `helper` calls `so.limits`.
    """
    # Given a helper with the call, run by a statement that the plain model copies
    helper = f"def helper():\n    {CALL}\n    return Clock\n\n\n"
    kept = "\n\nso.satisfy(R1, by=helper())\n"
    text = PARTS + CLOCK + helper + rule("c.limit > 0.0") + kept

    # When the overlay makes the plain model
    status, messages = plain(tmp_path / "m.pyoil", text)

    # Then nothing is written: the call ran, it is not one that never did
    assert status == 1, messages
    assert "'limits' inside building code would be lost" in messages
    assert "never ran" not in messages
    assert not (tmp_path / "m.pure.pyoil").exists()


@pytest.mark.req("REQ-SYN-064")
def test_the_overlay_does_not_warn_of_other_left_out_code(tmp_path: Path) -> None:
    """Counter case: helpers and building code without the call say nothing.

    Example: `def helper(): return 1` beside the function that builds the parts.
    """
    # Given / When
    helper = "def helper():\n    return 1\n\n\n"
    status, messages = plain(tmp_path / "m.pyoil", PARTS + CLOCK + helper + BUILD)

    # Then
    assert status == 0, messages
    assert "limits" not in messages


@pytest.mark.req("REQ-TRN-010")
def test_a_rule_too_deep_for_the_overlay_keeps_its_message(tmp_path: Path) -> None:
    """Without a limit in the file it is refused as too deep, with exit code 2.

    Example: a lambda with a sum of 1000 terms.
    """
    # Given / When
    text = PARTS + CLOCK + rule("c.limit > " + " + ".join(["1.0"] * 1000))
    status, messages = plain(tmp_path / "m.pyoil", text)

    # Then
    assert status == 2, messages
    assert "the model is too large or too deeply nested" in messages
    assert not (tmp_path / "m.pure.pyoil").exists()


@contextmanager
def taken(numbers: range) -> Iterator[None]:
    """Hold the free monitoring tool numbers of Python among these."""
    held = [n for n in numbers if sys.monitoring.get_tool(n) is None]
    for number in held:
        sys.monitoring.use_tool_id(number, "a test")
    try:
        yield
    finally:
        for number in held:
            sys.monitoring.free_tool_id(number)


def steps(model: Path, text: str) -> None:
    """Run the model as the child of the overlay does, but in this process."""
    model.write_text(text, encoding="utf-8")
    tree = parse(model, text)
    with running(model, new_name()) as namespace:
        run_steps(Run(model, text, tree, namespace))


LOOP_CALL = PARTS + CLOCK + BUILD + "    so.limits(max_parts=2000)\n"


@pytest.mark.req("REQ-SYN-064")
def test_the_call_is_seen_when_a_tool_number_is_taken(tmp_path: Path) -> None:
    """The overlay takes another free number.

    Example: something else holds number 4.
    """
    # Given a taken number / When / Then the call in the loop is still refused
    with taken(range(4, 5)), pytest.raises(DefinitionError, match="would be lost"):
        steps(tmp_path / "m.pyoil", LOOP_CALL)


@pytest.mark.req("REQ-SYN-064")
def test_the_overlay_refuses_when_no_tool_number_is_free(tmp_path: Path) -> None:
    """It cannot watch, so it writes nothing instead of losing a call in silence.

    Example: all six numbers are held.
    """
    # Given all numbers taken / When / Then a refusal that says why
    with taken(range(6)), pytest.raises(DefinitionError, match="monitoring tool"):
        steps(tmp_path / "m.pyoil", PARTS + CLOCK + BUILD)


TAKES_ALL = (
    "import sys\nfor n in range(6):\n"
    "    sys.monitoring.use_tool_id(n, 'the model')\n\n\n"
)


@pytest.mark.req("REQ-SYN-064")
@pytest.mark.parametrize("options", [[], ["--pdb"]], ids=["plain", "pdb"])
def test_a_model_that_asks_for_a_held_number_fails(
    tmp_path: Path, options: list[str]
) -> None:
    """It is a failure of the model's code at its line, also with `--pdb`.

    Example: `sys.monitoring.use_tool_id(n, "the model")` for every number.
    """
    # Given a model that takes every number, and `q` typed for the debugger
    model, typed = tmp_path / "m.pyoil", tmp_path / "typed.txt"
    model.write_text(PARTS + CLOCK + TAKES_ALL + BUILD, encoding="utf-8")
    typed.write_text("q\n")

    # When the overlay runs it
    err = io.StringIO()
    with typed.open() as stdin:
        status = overlay([*options, str(model)], stderr=err, stdin=stdin)

    # Then nothing is written, and the message is that of Python
    assert status == 1, err.getvalue()
    assert "is already in use" in err.getvalue()
    assert ("(Pdb)" in err.getvalue()) == bool(options)
    assert not (tmp_path / "m.pure.pyoil").exists()


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    "above",
    [
        "from math import sqrt as limits\n",
        "if True:\n    def limits(y): ...\n",
        "for limits in (print,):\n    pass\n",
        "match print:\n    case limits:\n        pass\n",
        "try:\n    pass\nexcept ValueError as limits:\n    pass\n",
    ],
    ids=["another module", "under an if", "a loop", "a match", "a handler"],
)
def test_what_ends_the_meaning_of_the_name(tmp_path: Path, above: str) -> None:
    """V-29: a top-level `limits` of the author is not refused.

    Example: `for limits in (print,): pass` above `limits(3)`.
    """
    # Given a name that means something else by now
    model = tmp_path / "m.pyoil"
    model.write_text(FROM + above + "limits(3)\n", encoding="utf-8")

    # When the model is translated
    err = io.StringIO()
    main([str(model)], stdout=io.StringIO(), stderr=err)

    # Then there is no error of `limits`
    assert "[limits]" not in err.getvalue()
