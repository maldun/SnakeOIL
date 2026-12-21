"""Stand-in of IF-005: check reports written down from the recorded transcripts.

Does: returns the reports of an accepted run, a run with a warning and a rejected run.
Does not: run the pilot or read a transcript.
"""

from snakeoil.refcheck.report import Message, Report


def accepted_report() -> Report:
    return Report([])


def warning_report() -> Report:
    text = "Duplicate of inherited member name 'start' from StateAction"
    return Report([Message("WARNING", text, 48, 20)])


def rejected_report() -> Report:
    return Report(
        [
            Message("ERROR", "mismatched input '<EOF>' expecting '}'", 3, 20),
            Message("ERROR", "Couldn't resolve reference to Type 'Undefined'.", 2, 30),
            Message("ERROR", "Couldn't resolve reference to Type 'Missing'.", 3, 12),
            Message(
                "ERROR", "An attribute must be typed by attribute definitions.", 2, 16
            ),
            Message(
                "ERROR",
                "An occurrence, item or part must be typed by occurrence definitions.",
                3,
                3,
            ),
        ]
    )
