# SPDX-License-Identifier: MPL-2.0
"""The one kind of problem of the overlay: file, line and reason (NFR-3, FR-13)."""


class Refused(Exception):
    """The model cannot become a plain model; nothing is written."""

    def __init__(self, file: str, line: int, reason: str) -> None:
        super().__init__(f"{file}:{line}: error: {reason}")
        self.file, self.line, self.reason = file, line, reason
