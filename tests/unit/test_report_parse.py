"""Unit tests of the pilot transcript parser (REQ-CHK-002, REQ-CHK-003)."""

import pytest

from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.report import parse_transcript


def test_error_message_gets_line_and_column() -> None:
    """The error line of a transcript yields severity, line, column and text.

    Example: `ERROR:Bad (1.sysml line : 3 column : 20)` is ERROR at 3/20.
    """
    # Given a transcript with one error
    text = "== f -> REJECTED\nERROR:Bad thing (1.sysml line : 3 column : 20)\n"

    # When it is parsed
    report = parse_transcript(text)

    # Then the message carries severity, position and text
    (message,) = report.messages
    assert (message.severity, message.line, message.column) == ("ERROR", 3, 20)
    assert message.text == "Bad thing"
    assert not report.accepted


def test_warning_alone_does_not_reject() -> None:
    """A transcript with only a warning is accepted.

    Example: `WARNING:Dup (1.sysml line : 4 column : 5)`.
    """
    # Given a transcript with one warning
    text = "== f -> ACCEPTED\nWARNING:Dup (1.sysml line : 4 column : 5)\n"

    # When it is parsed
    report = parse_transcript(text)

    # Then it is accepted and the warning is listed
    assert report.accepted
    assert [m.severity for m in report.messages] == ["WARNING"]


def test_library_loading_lines_are_ignored() -> None:
    """Lines the pilot prints while loading its libraries are not messages.

    Example: `Reading /w/lib/Base.kerml...`.
    """
    # Given a raw transcript with loading and logging lines
    text = "Reading /w/lib/Base.kerml...\nlog4j:WARN x\n== f -> ACCEPTED\n"

    # When it is parsed
    report = parse_transcript(text)

    # Then no message is reported
    assert report.messages == []
    assert report.accepted


def test_transcript_without_verdict_line_means_pilot_failure() -> None:
    """Output without the verdict line is a pilot failure, not a verdict.

    Example: an empty transcript.
    """
    # Given an empty transcript
    # When it is parsed
    # Then the pilot is reported as unavailable
    with pytest.raises(PilotUnavailable):
        parse_transcript("")
