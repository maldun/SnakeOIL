# SPDX-License-Identifier: MPL-2.0
"""Reading the pilot's transcript (REQ-CHK-002, REQ-CHK-003)."""

import re
from dataclasses import dataclass, field

from snakeoil.refcheck.errors import PilotUnavailable

_VERDICT = re.compile(r"^== .* -> (ACCEPTED|REJECTED)\s*$")
_MESSAGE = re.compile(
    r"^(ERROR|WARNING):(?P<text>.*?)"
    r"(?: \(\S+ line : (?P<line>\d+) column : (?P<column>\d+)\))?\s*$"
)


@dataclass(frozen=True)
class Message:
    """One error or warning of the pilot."""

    severity: str
    text: str
    line: int | None
    column: int | None

    def format(self) -> str:
        """The message as one output line."""
        if self.line is None:
            return f"  {self.severity}: {self.text}"
        position = f"line {self.line} column {self.column}"
        return f"  {self.severity} {position}: {self.text}"


@dataclass
class Report:
    """The verdict of the pilot for one file."""

    messages: list[Message] = field(default_factory=list)

    @property
    def accepted(self) -> bool:
        """Accepted if the pilot found no error; warnings do not reject."""
        return all(m.severity != "ERROR" for m in self.messages)


def _message(match: re.Match[str]) -> Message:
    """One `severity: text` line of a transcript, with its position if it has one."""
    line_no, column = match.group("line"), match.group("column")
    return Message(
        severity=match.group(1),
        text=match.group("text").strip(),
        line=int(line_no) if line_no else None,
        column=int(column) if column else None,
    )


def parse_transcript(text: str) -> Report:
    """Read a pilot transcript; output without a verdict line is a failure."""
    report = Report()
    seen_verdict = False
    for line in text.splitlines():
        if _VERDICT.match(line):
            seen_verdict = True
            continue
        match = _MESSAGE.match(line)
        if match:
            report.messages.append(_message(match))
    if not seen_verdict:
        raise PilotUnavailable("the pilot printed no verdict")
    return report
