"""Stand-in of IF-003: replays expected SysML files that the pilot accepted.

Does: returns the recorded text of a named example.
Does not: translate anything.
"""

from pathlib import Path

GOLDEN = Path(__file__).resolve().parents[1] / "golden"


class ReplayedText:
    """The SysML text of an example, read from the recorded file."""

    def translate(self, example: str) -> str:
        return (GOLDEN / f"{example}.sysml").read_text(encoding="utf-8")
