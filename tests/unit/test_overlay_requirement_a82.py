# SPDX-License-Identifier: MPL-2.0
"""Other ways in which the overlay could lose a requirement (T-73, A-82).

The acceptance test of TC-DGN-041 has the plain forms. Here a requirement function is
made under another name, at another place or by a call, and a requirement class stands
where the plain model has no place for it.
The overlay runs a model only in a box: Linux and the program bwrap.
"""

import ast
import io
import sys
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay
from snakeoil.overlay.run import Run, _note_derived

HEAD = (
    "from snakeoil import Part, attribute, requirement, unsafe\n\n\n"
    "class Clock(Part):\n    limit: attribute[float]\n\n\n"
)
DEF = "def positive(c: Clock) -> bool:\n    return c.limit > 0.0\n"
MARK = '@requirement(id="R1")\n'
LOW = (
    MARK + "class Low:\n    subject = Clock\n    constraint = lambda c: c.limit > 0.0\n"
)


def indented(text: str) -> str:
    return "".join(f"    {x}" if x.strip() else x for x in text.splitlines(True))


def line_of(text: str, start: str) -> int:
    return next(
        number
        for number, line in enumerate(text.split("\n"), 1)
        if line.lstrip().startswith(start)
    )


def plain(folder: Path, text: str) -> tuple[int, str, str | None]:
    """Exit code, messages and the plain model of `m.pyoil` with this text."""
    model, target = folder / "m.pyoil", folder / "m.pure.pyoil"
    model.write_text(text, encoding="utf-8")
    err = io.StringIO()
    code = overlay([str(model)], stderr=err)
    written = target.read_text(encoding="utf-8") if target.exists() else None
    return code, err.getvalue(), written


FUNCTIONS = {
    "module alias": "import snakeoil as so\n\n" + '@so.requirement(id="R1")\n' + DEF,
    "name alias": (
        "from snakeoil import requirement as req\n\n" + '@req(id="R1")\n' + DEF
    ),
    "mark object": 'mark = requirement(id="R1")\n\n\n@mark\n' + DEF,
    "in a loop": "for n in (1,):\n" + indented(MARK + DEF),
    "in try that catches all": (
        "try:\n" + indented(MARK + DEF) + "except Exception:\n    pass\n"
    ),
    "in a helper": "def make():\n" + indented(MARK + DEF) + "\n\nmake()\n",
    "method of a class": "class Box:\n" + indented(MARK + DEF),
    "deleted later": MARK + DEF + "\n\ndel positive\n",
    "unsafe above": "@unsafe\n" + MARK + DEF,
    "unsafe below": MARK + "@unsafe\n" + DEF,
    "static method": MARK + "@staticmethod\n" + DEF,
    "wrapper": (
        "def wrap(f):\n    def inner(c):\n        return f(c)\n\n    return inner\n\n\n"
        + MARK
        + "@wrap\n"
        + DEF
    ),
    "async": MARK + "async " + DEF,
    "applied by a call": DEF + '\n\nrequirement(id="R1")(positive)\n',
}


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize("body", FUNCTIONS.values(), ids=FUNCTIONS.keys())
def test_a_requirement_function_is_named_however_it_is_made(
    tmp_path: Path, body: str
) -> None:
    """A requirement function that ran is refused at the line of its `def`.

    Example: `@so.requirement(id="R1")` above `def positive`.
    """
    # Given a requirement function
    text = HEAD + body

    # When the overlay makes the plain model
    code, messages, written = plain(tmp_path, text)

    # Then it is an error at the line of its `def` that names it, and there is no file
    assert (code, written) == (1, None), messages
    at = "async def" if "async def" in text else "def positive"
    assert f'm.pyoil", line {line_of(text, at)}' in messages
    assert "requirement 'positive':" in messages


@pytest.mark.req("REQ-DGN-041")
def test_a_requirement_function_made_by_exec_is_named(tmp_path: Path) -> None:
    """A function without source of its own is refused at the line that made it.

    Example: `exec('@requirement(id="R1")\\ndef positive(c): ...')`.
    """
    # Given
    text = HEAD + f"exec({MARK + DEF!r})\n"

    # When
    code, messages, written = plain(tmp_path, text)

    # Then
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, "exec")}' in messages
    assert "requirement 'positive':" in messages


@pytest.mark.req("REQ-DGN-041")
def test_an_imported_helper_marks_a_function_of_the_model(tmp_path: Path) -> None:
    """The function is of the named file, so it is refused.

    Example: `parts.mark(positive)`.
    """
    # Given a helper in an imported file that makes a requirement
    helper = (
        "from snakeoil import requirement\n\n\n"
        'def mark(f):\n    return requirement(id="R1")(f)\n'
    )
    (tmp_path / "parts.pyoil").write_text(helper, encoding="utf-8")
    text = "import parts\n" + HEAD + DEF + "\n\nparts.mark(positive)\n"

    # When
    code, messages, written = plain(tmp_path, text)

    # Then
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, "def positive")}' in messages
    assert "requirement 'positive':" in messages


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize(
    "body",
    ["if False:\n" + indented(MARK + DEF), "def make():\n" + indented(MARK + DEF)],
    ids=["if False", "maker never called"],
)
def test_a_function_that_never_runs_is_no_requirement(
    tmp_path: Path, body: str
) -> None:
    """Counter case: nothing is refused.

    Example: `def positive` inside `if False:`.
    """
    # Given / When
    code, messages, _ = plain(tmp_path, HEAD + body)

    # Then
    assert code == 0, messages


NESTED = {
    "rule": "class Box:\n" + indented(LOW),
    "no rule": "class Box:\n" + indented(MARK + "class Low:\n    subject = Clock\n"),
    "in a loop": "for n in (1,):\n    class Box:\n" + indented(indented(LOW)),
}


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize("body", NESTED.values(), ids=NESTED.keys())
def test_a_requirement_class_inside_a_class_that_is_not_copied(
    tmp_path: Path, body: str
) -> None:
    """A nested requirement class would be lost: it is named at its line.

    Example: `class Low` inside `class Box`, which has no base class.
    """
    # Given
    text = HEAD + body

    # When
    code, messages, written = plain(tmp_path, text)

    # Then
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, "class Low")}' in messages
    assert "requirement 'Low':" in messages


@pytest.mark.req("REQ-DGN-041")
def test_a_requirement_class_built_in_a_loop_is_written(tmp_path: Path) -> None:
    """Counter case: a class that has its name in the module is written.

    Example: `class Low` inside `for n in (1,):`.
    """
    # Given / When
    code, messages, written = plain(tmp_path, HEAD + "for n in (1,):\n" + indented(LOW))

    # Then
    assert code == 0, messages
    assert written is not None
    assert 'id="R1"' in written


REFUSED_RULES = {
    "method without values": (
        MARK + "class Long:\n    def constraint(self, c: Clock) -> bool:\n"
        "        return c.limit > 0.0\n",
        "def constraint",
    ),
    "lambda": (
        MARK + "class Long:\n    subject = Clock\n"
        "    constraint = lambda c, d: c.limit > d\n",
        "constraint = lambda",
    ),
    "rule added after the decorator": (
        "def build():\n"
        + indented(MARK + "class Long:\n    subject = Clock\n")
        + "    Long.constraint = lambda c, d: c.limit > d\n"
        + '    globals()["Long"] = Long\n\n\nbuild()\n',
        "Long.constraint",
    ),
}


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize(
    ("body", "at"), REFUSED_RULES.values(), ids=REFUSED_RULES.keys()
)
def test_every_refusal_of_a_rule_names_the_requirement(
    tmp_path: Path, body: str, at: str
) -> None:
    """A rule that cannot be read back says whose it is.

    Example: `def constraint(self, c)` gives "requirement 'Long': ...".
    """
    # Given
    text = HEAD + body

    # When
    code, messages, written = plain(tmp_path, text)

    # Then
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, at)}' in messages
    assert "RuleError: requirement 'Long': the rule cannot be read back" in messages


# --- a version without the decorator (T-74) ---------------------------------------

BASE = (
    MARK + "class Long:\n    subject = Clock\n    longest = 1.0\n"
    "    constraint = lambda c: c.limit > 0.0\n\n\n"
)
BARE = "class Stricter(Long):\n    longest = 0.5\n"
DECORATED = '@requirement(id="R2")\n' + BARE
BUILD = (
    "\n\ndef build(name):\n"
    "    globals()[name] = type(\n"
    '        name, (Part,), {"__annotations__": {"v": attribute[float]}}\n'
    "    )\n\n\n"
    'build("Bell")\n'
)
TYPED = 'type("Stricter", (Long,), {"longest": 0.5})\n'

# text behind the base, the start of the line that is named, the name
VERSIONS = {
    "written": (BARE, "class Stricter", "Stricter"),
    "beside building code": (BARE + BUILD, "class Stricter", "Stricter"),
    "of a version": (
        DECORATED + "\n\nclass Third(Stricter):\n    longest = 0.2\n",
        "class Third",
        "Third",
    ),
    "below another": (
        BARE + '\n\n@requirement(id="R3")\nclass Third(Stricter):\n    pass\n',
        "class Stricter",
        "Stricter",
    ),
    "in a loop": (
        "for n in (1,):\n" + indented(BARE),
        "class Stricter",
        "Stricter",
    ),
    "by type": ("Stricter = " + TYPED, "Stricter = type", "Stricter"),
    "by type in a loop": (
        "for n in (1,):\n    Stricter = " + TYPED,
        "for n",
        "Stricter",
    ),
    "by type without a name": (TYPED, "type(", "Stricter"),
    "in a class": ("class Box:\n" + indented(BARE), "class Stricter", "Stricter"),
    "in a helper": (
        "def make():\n" + indented(BARE) + "\n\nmake()\n",
        "class Stricter",
        "Stricter",
    ),
    "overwritten later": (BARE + "\n\nStricter = 3\n", "class Stricter", "Stricter"),
    "deleted and collected": (
        BARE + "\n\ndel Stricter\nimport gc\n\ngc.collect()\n",
        "class Stricter",
        "Stricter",
    ),
    "beside a second base": (
        "class Extra:\n    pass\n\n\nclass Stricter(Extra, Long):\n    pass\n",
        "class Stricter",
        "Stricter",
    ),
}


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize(("body", "at", "name"), VERSIONS.values(), ids=VERSIONS.keys())
def test_a_version_without_the_decorator_is_named(
    tmp_path: Path, body: str, at: str, name: str
) -> None:
    """The class, its line and the missing decorator are said, nothing is written.

    Example: `class Stricter(Long)` without `@requirement(id="R2")`.
    """
    # Given a version that has no decorator
    text = HEAD + BASE + body

    # When
    code, messages, written = plain(tmp_path, text)

    # Then
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, at)}' in messages
    assert f"requirement '{name}': this version has no @requirement" in messages


@pytest.mark.req("REQ-DGN-041")
def test_a_version_of_an_imported_requirement_is_named(tmp_path: Path) -> None:
    """The version stands in the named file, its base in another one.

    Example: `from parts import Long` and `class Stricter(Long)`.
    """
    # Given
    (tmp_path / "parts.pyoil").write_text(HEAD + BASE, encoding="utf-8")
    text = "from parts import Long\n\n\n" + BARE

    # When
    code, messages, written = plain(tmp_path, text)

    # Then
    assert (code, written) == (1, None), messages
    assert f'm.pyoil", line {line_of(text, "class Stricter")}' in messages
    assert "requirement 'Stricter': this version has no @requirement" in messages


@pytest.mark.req("REQ-DGN-041")
def test_a_version_with_the_decorator_is_not_refused(tmp_path: Path) -> None:
    """Counter case: a written version stays as it is.

    Example: `@requirement(id="R2")` above `class Stricter(Long)`.
    """
    # Given / When
    code, messages, written = plain(tmp_path, HEAD + BASE + DECORATED + BUILD)

    # Then
    assert code == 0, messages
    assert written is not None
    assert "class Stricter(Long):" in written


NO_VERSIONS = {
    "a part below a part": "class Other(Clock):\n    pass\n",
    "classes of a helper": (
        "def make():\n    class A:\n        pass\n\n"
        "    class B(A):\n        pass\n\n\nmake()\n"
    ),
    "a version that never runs": "if False:\n" + indented(BARE),
}


@pytest.mark.req("REQ-DGN-041")
@pytest.mark.parametrize("body", NO_VERSIONS.values(), ids=NO_VERSIONS.keys())
def test_a_class_that_is_no_version_is_not_refused(tmp_path: Path, body: str) -> None:
    """Counter case: only a class that derives from a requirement is looked at.

    Example: `class Other(Clock)`, a part below a part.
    """
    # Given / When
    code, messages, _ = plain(tmp_path, HEAD + BASE + body)

    # Then
    assert code == 0, messages


@pytest.mark.req("REQ-DGN-041")
def test_a_version_in_an_imported_file_is_left_to_the_check(tmp_path: Path) -> None:
    """Counter case: the overlay looks at its own file, the core at the imported one.

    Example: `parts.pyoil` with `class Stricter(Long)`, imported by `m.pyoil`.
    """
    # Given
    (tmp_path / "parts.pyoil").write_text(HEAD + BASE + BARE, encoding="utf-8")

    # When
    code, messages, written = plain(
        tmp_path,
        "from snakeoil import Part, attribute\nfrom parts import Clock\n" + BUILD,
    )

    # Then the error is the core's, at the imported file
    assert (code, written) == (1, None), messages
    assert "PlainModelError: 'Stricter' is a version of a requirement" in messages
    assert "parts.pyoil" in messages


# --- long chains of versions (T-75) -----------------------------------------------


@pytest.mark.req("REQ-DGN-041")
def test_a_chain_of_versions_is_followed_once(tmp_path: Path) -> None:
    """The work after a statement grows with the versions, not with their square.

    Example: 50 versions, each from the one before; every class is looked at once.
    """
    # Given a chain in which every class has the decorator
    namespace: dict[str, object] = {"__name__": "chain"}
    classes: list[type] = [type("V0", (), {"__module__": "chain"})]
    for number in range(1, 50):
        classes.append(type(f"V{number}", (classes[-1],), {"__module__": "chain"}))
    tree = ast.parse("pass")
    run = Run(tmp_path / "m.pyoil", "pass", tree, namespace, requirements=classes)
    looked = 0

    def count(_frame: object, event: str, called: object) -> None:
        nonlocal looked
        name = getattr(called, "__name__", "")
        looked += event == "c_call" and name == "__subclasses__"

    # When
    sys.setprofile(count)
    try:
        _note_derived(run, tree.body[0])
    finally:
        sys.setprofile(None)

    # Then every version is noted, and no class was looked at twice
    assert set(run.derived) == set(classes[1:])
    assert looked == len(classes)
