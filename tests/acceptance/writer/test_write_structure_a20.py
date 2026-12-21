"""Checks of the structure writer for amendment A-20 (N-3, N-3.1, stage 1): names and comment text.

Finding F-6 of the slice 8 verification: quoting of alias and comment names and the text form
of comments were not pinned. Hand-made models (IF-002 v6); exact lines (TR-SL8-003). The text
of these models was accepted by the real pilot on 2026-11-30.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import AliasDecl, CommentDecl, PartDef, StructureModel
from snakeoil.writer import write_structure


def write(model: StructureModel) -> list[str]:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text.splitlines()


@pytest.mark.req("REQ-SWR-047")
@pytest.mark.req("REQ-SWR-050")
def test_tc_swr_058_alias_and_comment_names_are_quoted() -> None:
    """TC-SWR-058: names that are SysML keywords are quoted in aliases and comments (REQ-SWR-013).

    Example: `alias 'item' for 'part';`, `comment 'comment' /* ... */`.
    """
    # Given a part named part, an alias item of it, a comment named comment and one about part
    model = StructureModel(
        "m",
        parts=[PartDef("part", 3)],
        aliases=[AliasDecl("item", "part", 5)],
        comments=[
            CommentDecl(["Named."], 6, "comment"),
            CommentDecl(["About."], 7, None, "part"),
        ],
    )

    # When it is written
    lines = write(model)

    # Then every one of these names is in single quotes
    assert "    alias 'item' for 'part';" in lines
    assert "    comment 'comment' /* Named. */" in lines
    assert "    comment about 'part' /* About. */" in lines


@pytest.mark.req("REQ-SWR-054")
def test_tc_swr_059_comment_text_has_no_comment_mark_and_no_trailing_space() -> None:
    """TC-SWR-059: comment text has the form of REQ-RQW-014 and REQ-RQW-015 (REQ-SWR-054).

    Example: `*/` in a text becomes `* /`; spaces at the end of a line are removed.
    """
    # Given a one-line comment with `*/`, a two-line comment with trailing spaces and `*/`,
    # and an alias with a one-line comment with `*/`
    model = StructureModel(
        "m",
        parts=[PartDef("Automobile", 3)],
        aliases=[AliasDecl("Car", "Automobile", 5, comments=[["a */ b"]])],
        comments=[
            CommentDecl(["x */ y"], 6, "One"),
            CommentDecl(["first   ", "second */"], 7, "Multi"),
        ],
    )

    # When it is written
    lines = write(model)

    # Then no comment mark is left inside a text and no line ends with a space
    assert "        comment /* a * / b */" in lines
    assert "    comment One /* x * / y */" in lines
    start = lines.index("    comment Multi /*")
    assert lines[start : start + 4] == [
        "    comment Multi /*",
        "     * first",
        "     * second * /",
        "     */",
    ]
    assert all(line == line.rstrip() for line in lines)
