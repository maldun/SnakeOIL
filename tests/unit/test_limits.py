# SPDX-License-Identifier: MPL-2.0
"""The limits of the translator (T-60, A-78): what the acceptance tests leave open."""

import io
import sys
from pathlib import Path

import pytest

from snakeoil.model import BinOp, Const, Expr
from snakeoil.model import Path as AttributePath
from snakeoil.overlay.build import main as overlay
from snakeoil.reader.demand import parts
from snakeoil.translate import main

CLOCK = "class Clock(Part):\n    limit: attribute[float]\n"
HEAD = "from snakeoil import Part, attribute, requirement\nimport snakeoil as so\n"


def deep(names: int = 400) -> str:
    """A requirement whose local names each add 1 to the one before."""
    lines = [f"    a{i} = a{i - 1} + 1.0\n" for i in range(1, names)]
    return (
        '\n\n@requirement(id="R1")\ndef deep(c: Clock) -> bool:\n    a0 = c.limit\n'
        + "".join(lines)
        + f"    return a{names - 1} > 1.0\n"
    )


def call(model: Path, text: str, *options: str) -> tuple[int, str]:
    """Exit code and messages of a translation of the text."""
    model.write_text(text, encoding="utf-8")
    err = io.StringIO()
    code = main([str(model), *options], stdout=io.StringIO(), stderr=err)
    return code, err.getvalue()


@pytest.mark.req("REQ-SYN-064")
def test_the_overlay_keeps_the_limits(tmp_path: Path) -> None:
    """The plain model of a large model needs the same limits.

    Example: `so.limits(max_parts=20000, recursion=5000)` above code that builds a part.
    """
    # Given a model with limits and a part that code builds, and the recursion limit
    model = tmp_path / "m.pyoil"
    model.write_text(
        HEAD + "\nso.limits(max_parts=20000, recursion=5000)\n\n\n"
        "def build(name):\n"
        "    globals()[name] = type(\n"
        '        name, (Part,), {"__annotations__": {"v": attribute[float]}}\n'
        "    )\n\n\n"
        'build("Bell")\n',
        encoding="utf-8",
    )
    before = sys.getrecursionlimit()

    # When the overlay makes the plain model
    err = io.StringIO()
    code = overlay([str(model)], stderr=err)

    # Then the call is in it, and this process has its old recursion limit
    assert code == 0, err.getvalue()
    text = (tmp_path / "m.pure.pyoil").read_text()
    assert "limits(max_parts=20000, recursion=5000)" in text
    assert sys.getrecursionlimit() == before


@pytest.mark.req("REQ-TRN-010")
def test_the_recursion_limit_of_an_imported_file_does_not_count(tmp_path: Path) -> None:
    """Python has one limit for the run: the one of the named file.

    Example: `parts.pyoil` says 20000, `m.pyoil` imports it and is nested 400 deep.
    """
    # Given an imported file with a recursion limit
    parts_file = tmp_path / "parts.pyoil"
    parts_file.write_text(HEAD + "\nso.limits(recursion=20000)\n\n\n" + CLOCK)

    # When a deep model that imports it is translated
    text = "from snakeoil import requirement\nfrom parts import Clock\n" + deep()
    code, messages = call(tmp_path / "m.pyoil", text)

    # Then the limit of Python counts
    assert code == 2
    assert "recursion limit of Python (1000)" in messages


@pytest.mark.req("REQ-TRN-010")
@pytest.mark.parametrize(
    ("line", "options"),
    [("", ("--recursion-limit", "1001")), ("so.limits(recursion=1001)\n", ())],
    ids=["option", "file"],
)
def test_the_old_recursion_limit_is_back_after_an_error(
    tmp_path: Path, line: str, options: tuple[str, ...]
) -> None:
    """A program that calls the translator keeps its own limit.

    Example: 1001 is too low for 400 names; afterwards the old limit is there again.
    """
    # Given / When a call that fails at a recursion limit of its own
    before = sys.getrecursionlimit()
    text = HEAD + line + "\n\n" + CLOCK + deep()
    code, messages = call(tmp_path / "m.pyoil", text, *options)

    # Then the message names that limit, and the old one is back
    assert code == 2
    assert "(1001)" in messages
    assert sys.getrecursionlimit() == before


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.req("REQ-TRN-013")
@pytest.mark.parametrize("setting", ["max_parts", "recursion"])
def test_a_number_that_python_cannot_take(tmp_path: Path, setting: str) -> None:
    """Python takes a recursion limit up to 2 ** 31 - 1; more is no crash.

    Example: `--recursion-limit 2147483648`.
    """
    # Given a number one above the largest
    number = str(2**31)
    option = {"max_parts": "--max-parts", "recursion": "--recursion-limit"}[setting]
    line = f"so.limits({setting}={number})\n"

    # When it stands in the file, and in the call
    in_file = call(tmp_path / "m.pyoil", HEAD + line + "\n\n" + CLOCK)
    in_call = call(tmp_path / "m.pyoil", HEAD + "\n\n" + CLOCK, option, number)

    # Then it is refused like any other wrong value
    assert in_file[0] == 1
    assert "whole number" in in_file[1]
    assert in_call[0] == 2
    assert in_call[1].startswith("usage: ")


@pytest.mark.req("REQ-SYN-064")
@pytest.mark.parametrize(
    "above",
    [
        '"""What the model is about."""\nimport snakeoil as so\n',
        (
            "import snakeoil as so\nfrom snakeoil import public_import\n"
            "from snakeoil.lib.isq import TorqueValue\npublic_import(TorqueValue)\n"
        ),
        "import snakeoil as so\nimport typing\nif typing.TYPE_CHECKING:\n    pass\n",
    ],
    ids=["docstring", "public import", "an if"],
)
def test_what_may_stand_above_the_limits(tmp_path: Path, above: str) -> None:
    """Only a definition ends the place of the call.

    Example: a docstring above `so.limits(max_parts=20000)`.
    """
    # Given / When a model with something else above the call
    call_line = "so.limits(max_parts=20000)\n"
    tail = "\n\nclass Bell(so.Part):\n    pass\n"
    code, messages = call(tmp_path / "m.pyoil", above + call_line + tail)

    # Then the call is accepted
    assert code == 0, messages
    assert "limits" not in messages


@pytest.mark.req("REQ-RQR-064")
def test_parts_are_counted_again_for_each_use() -> None:
    """A shared expression counts at every use, and depth is no obstacle.

    Example: 100000 additions on one value: 2 * 100000 + 1 parts.
    """
    # Given a value added to itself 60 times over, and a chain of 100000 additions
    doubled: Expr = AttributePath(["c", "limit"])
    for _ in range(60):
        doubled = BinOp("+", doubled, doubled)
    chain: Expr = Const(1.0)
    for _ in range(100_000):
        chain = BinOp("+", chain, Const(1.0))

    # When / Then: 60 levels of a full binary tree, and two parts for each addition
    assert parts(doubled) == 2**61 - 1
    assert parts(chain) == 200_001


@pytest.mark.req("REQ-DGN-030")
def test_limits_from_a_star_import_are_read(tmp_path: Path) -> None:
    """No setting is ignored in silence, however `limits` was imported.

    Example: `from snakeoil import *` and `limits(max_parts=0)`.
    """
    # Given / When a wrong setting below a star import
    text = "from snakeoil import *\n\nlimits(max_parts=0)\n\n\n" + CLOCK
    code, messages = call(tmp_path / "m.pyoil", text)

    # Then it is an error like any other
    assert code == 1
    assert "m.pyoil:3:1: error: 'limits' takes" in messages


STAR = "from snakeoil import *\n"
FROM = "from snakeoil import limits\n"
MODULE = "import snakeoil as so\n"


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    "text",
    [
        STAR + "\n@unsafe\ndef limits(x): ...\n"
        "@unsafe\ndef helper(x):\n    return limits(x)\n",
        MODULE + "\ndef helper(so):\n    return so.limits(3)\n",
        FROM + "\n\ndef helper(limits):\n    return limits(3)\n",
        FROM + "\n\ndef limits(x): ...\n\n\nlimits(3)\n",
        FROM + "\n\ndef helper(x):\n    def limits(y): ...\n\n    return limits(x)\n",
        FROM + "\n\ndef helper(x):\n    return limits(x)\n\n\ndef limits(y): ...\n",
        MODULE + "\n\ndef outer(so):\n    def inner():\n        return so.limits(3)\n",
        FROM + "\n\ndef helper(x):\n    return lambda limits: limits(x)\n",
        FROM + "\n\ndef helper(x):\n    return [limits(1) for limits in x]\n",
        FROM + "\n\ndef helper(x):\n    limits = x\n    return limits(1)\n",
        FROM + "\n\nclass Bell:\n    limits = print\n    limits(3)\n",
    ],
    ids=[
        "own below a star import",
        "parameter so",
        "parameter limits",
        "own beside the import",
        "own in a function",
        "own further down",
        "parameter of the outer function",
        "parameter of a lambda",
        "comprehension",
        "local variable",
        "class body",
    ],
)
def test_another_limits_is_no_wrong_call(tmp_path: Path, text: str) -> None:
    """Only the function of the library is checked (V-21).

    Example: `def helper(so): return so.limits(3)`, where `so` is the parameter.
    """
    # Given / When a model that calls something else of this name
    _, messages = call(tmp_path / "m.pyoil", text)

    # Then there is no error of `limits`; an ignored own call may be warned of
    errors = [line for line in messages.splitlines() if ": error: " in line]
    assert not [line for line in errors if "[limits]" in line]


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    ("text", "line"),
    [
        (STAR + "limits(max_parts=0)\n", 2),
        (MODULE + "so.limits(max_parts=0)\n", 2),
        ("from snakeoil import limits as cap\ncap(max_parts=0)\n", 2),
        (FROM + "\n\nclass Bell:\n    pass\n\n\nlimits(max_parts=2000)\n", 8),
        (FROM + "limits(max_parts=2000)\nlimits(max_parts=2000)\n", 3),
        (FROM + "\n\ndef helper(x):\n    return limits(max_parts=x)\n", 5),
        (MODULE + "\n\ndef helper(x):\n    return so.limits(x)\n", 5),
        (FROM + "\n\nhelper = lambda x: limits(x)\n", 4),
        (FROM + "\n\nclass Bell:\n    limits(3)\n", 5),
        (FROM + "\n\nclass Bell:\n    limits = 1\n\n    def f(self):\n"
         "        limits(3)\n", 8),
        (FROM + "\n\ndef helper(x):\n    global limits\n    limits(x)\n"
         "    limits = 1\n", 6),
        (FROM + "limits(max_parts=0)\n\n\ndef limits(y): ...\n", 2),
        (STAR + "\n\ndef limits(y): ...\n\n\n" + STAR + "limits(3)\n", 8),
        (FROM + "\n\ndef helper(x):\n    limits(x)\n\n\ndef limits(y): ...\n\n\n"
         + FROM, 5),
        (FROM + "from parts import *\nlimits(max_parts=0)\n", 3),
        (FROM + "\n\nlimits: int\nlimits(max_parts=0)\n", 5),
    ],
    ids=[
        "star import",
        "module alias",
        "name alias",
        "too low down",
        "second call",
        "in a function",
        "module in a function",
        "in a lambda",
        "in a class body",
        "method beside a class name",
        "global",
        "above the own definition",
        "imported again",
        "imported again, in a function",
        "below another star import",
        "annotation without a value",
    ],
)  # fmt: skip
def test_every_wrong_call_of_the_library_stays_an_error(
    tmp_path: Path, text: str, line: int
) -> None:
    """Counter cases of V-21.

    Example: `def helper(x): return so.limits(x)` below `import snakeoil as so`.
    """
    # Given an imported file for the star import, and a wrong call of the library
    (tmp_path / "parts.pyoil").write_text(HEAD + "\n\n" + CLOCK)

    # When the model is translated
    code, messages = call(tmp_path / "m.pyoil", text)

    # Then it is an error at the line of the call
    assert code == 1
    assert f"m.pyoil:{line}:" in messages
    assert "[limits]" in messages


def condition_of_an_if(names: int) -> str:
    """A requirement whose doubling local names stand only in the condition of an if."""
    lines = [f"    a{i} = a{i - 1} + a{i - 1}\n" for i in range(1, names)]
    return (
        '\n\n@requirement(id="R1")\ndef doubled(c: Clock) -> bool:\n    a0 = c.limit\n'
        + "".join(lines)
        + f"    if a{names - 1} > 1.0:\n        assert c.limit > 0.0\n    return True\n"
    )


@pytest.mark.req("REQ-DGN-029")
@pytest.mark.req("REQ-RQR-064")
def test_the_condition_of_an_if_counts(tmp_path: Path) -> None:
    """The guard is part of each assert below it (V-26).

    The model is small: without the count it is translated, it does not hang.

    Example: 13 doubling names, about 16000 parts, only in the `if`.
    """
    # Given / When a large condition above a small assert
    text = HEAD + "\n\n" + CLOCK + condition_of_an_if(14)
    code, messages = call(tmp_path / "m.pyoil", text)

    # Then the constraint is too large
    assert code == 1
    assert "more than 10000 parts" in messages


def lambda_model(size: int) -> str:
    """A lambda constraint of this many parts, at least 6."""
    # a chain of `n` additions and one comparison has 2n + 3 parts, `not` adds one
    negations = 1 + (size % 2 == 0)
    additions = (size - negations - 2) // 2
    chain = "c.limit" + " + 1.0" * additions
    text = "not " * (negations - 1) + f"({chain} > 1.0)"
    return (
        HEAD
        + "\n\n"
        + CLOCK
        + '\n\n@requirement(id="R1")\nclass R:\n'
        + f"    subject = Clock\n    constraint = lambda c: {text}\n"
    )


@pytest.mark.req("REQ-DGN-029")
@pytest.mark.parametrize(("size", "expected"), [(10_000, 0), (10_001, 1)])
def test_a_lambda_at_the_limit(tmp_path: Path, size: int, expected: int) -> None:
    """The limit itself is allowed.

    Example: 10000 parts pass, 10001 are one too many.
    """
    # Given / When a lambda of this size, with a recursion limit that allows the depth
    model = tmp_path / "m.pyoil"
    code, messages = call(model, lambda_model(size), "--recursion-limit", "100000")

    # Then only the larger one is refused
    assert code == expected, messages
    assert ("too large" in messages) == bool(expected)


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    "settings",
    [
        "max_parts=0, max_parts=20000",
        "max_parts=20000, max_parts=30000",
        "recursion=2000, max_parts=20000, recursion=3000",
    ],
    ids=["a wrong one first", "two allowed ones", "recursion"],
)
def test_a_setting_twice_in_one_call(tmp_path: Path, settings: str) -> None:
    """Python refuses a repeated keyword only when it compiles (V-22).

    Example: `so.limits(max_parts=0, max_parts=20000)`.
    """
    # Given / When a call with one setting written twice
    text = HEAD + f"\nso.limits({settings})\n\n\n" + CLOCK
    code, messages = call(tmp_path / "m.pyoil", text)

    # Then it is an error of `limits` at its line
    assert code == 1
    assert "m.pyoil:4:1: error: 'limits' takes each setting once" in messages


BUILD = (
    "def build(name):\n"
    "    globals()[name] = type(\n"
    '        name, (Part,), {"__annotations__": {"v": attribute[float]}}\n'
    "    )\n\n\n"
)
PARTS = "from snakeoil import Part, attribute\n"


def plain(model: Path, text: str) -> tuple[int, str]:
    """Exit code and messages of the overlay for the text."""
    model.write_text(text, encoding="utf-8")
    err = io.StringIO()
    return overlay([str(model)], stderr=err), err.getvalue()


@pytest.mark.req("REQ-SYN-064")
@pytest.mark.parametrize(
    "text",
    [
        PARTS + "\n\ndef limits(x):\n    return x\n\n\n" + BUILD
        + 'for n in ("Bell",):\n    limits(n)\n    build(n)\n',
        "import snakeoil as so\n" + PARTS + "\n\nclass Own:\n    def limits(self, x):\n"
        "        return x\n\n\ndef helper(so, n):\n    so.limits(n)\n\n\n" + BUILD
        + 'for n in ("Bell",):\n    helper(Own(), n)\n    build(n)\n',
    ],
    ids=["own function", "parameter so"],
)  # fmt: skip
def test_the_overlay_lets_another_limits_build(tmp_path: Path, text: str) -> None:
    """Only the function of the library would be lost.

    Example: a loop that calls the author's own `limits(n)` and builds a part.
    """
    # Given / When building code that calls something else of this name
    code, messages = plain(tmp_path / "m.pyoil", text)

    # Then the plain model is written
    assert code == 0, messages
    assert "Bell" in (tmp_path / "m.pure.pyoil").read_text()


@pytest.mark.req("REQ-SYN-064")
@pytest.mark.parametrize(
    "text",
    [
        "from snakeoil import limits\n" + PARTS + "\n\n" + BUILD
        + 'for n in ("Bell",):\n    limits(max_parts=2000)\n    build(n)\n',
        "import snakeoil as so\n" + PARTS + "\n\n" + BUILD
        + 'for n in ("Bell",):\n    so.limits(max_parts=2000)\n    build(n)\n',
        "import snakeoil as so\n" + PARTS
        + "\n\ndef helper():\n    so.limits(max_parts=2000)\n\n\n" + BUILD
        + 'for n in ("Bell",):\n    helper()\n    build(n)\n',
    ],
    ids=["by name", "by module", "in a helper"],
)  # fmt: skip
def test_the_overlay_refuses_the_library_call_in_building_code(
    tmp_path: Path, text: str
) -> None:
    """The plain model would lose the call, and the translator refuses the file.

    Example: `so.limits(max_parts=2000)` in the loop that builds the parts.
    """
    # Given / When building code with a call of `snakeoil.limits`
    code, messages = plain(tmp_path / "m.pyoil", text)

    # Then nothing is written and the message names the call
    assert code == 1, messages
    assert "'limits' inside building code would be lost" in messages
    assert not (tmp_path / "m.pure.pyoil").exists()
