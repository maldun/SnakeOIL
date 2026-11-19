"""Checks of amendment A-05 (N-3.2, stage 1): prose lines and comment end in the doc comment.

Expected SysML lines are exact strings (TR-SL2-003).
"""

import pytest

from .test_write_requirements import a, req, write


@pytest.mark.req("REQ-RQW-014")
def test_tc_rqw_014_prose_of_several_lines_is_a_block_comment() -> None:
    """TC-RQW-014: one comment line per prose line, each with an asterisk, the end on its own line.

    Example: "First line.\\n\\nMore text." gives a five line block.
    """
    # Given a requirement with two-paragraph prose
    # When it is written
    lines, _ = write(req(a, prose="First line.\n\nMore text."))

    # Then the block lines follow each other, indented under the requirement definition
    start = lines.index("        doc /*")
    assert lines[start : start + 5] == [
        "        doc /*",
        "         * First line.",
        "         *",
        "         * More text.",
        "         */",
    ]


@pytest.mark.req("REQ-RQW-015")
def test_tc_rqw_015_comment_end_in_prose_is_broken() -> None:
    """TC-RQW-015: `*/` and `/*` inside prose are written `* /` and `/ *`.

    Example: "ends */ here" gives `doc /* ends * / here */`, "a /* b" gives `doc /* a / * b */`.
    """
    # Given a requirement with a comment end in its prose and one with a comment start
    # When they are written
    lines, _ = write(
        req(a, prose="ends */ here"),
        req(a, prose="a /* b", id="R2", name="D"),
        req(a, prose="x /**/ y", id="R3", name="E"),
    )

    # Then both marks are broken
    assert "        doc /* ends * / here */" in lines
    assert "        doc /* a / * b */" in lines
    assert "        doc /* x / * * / y */" in lines
    assert not any("*/ here" in line for line in lines)
