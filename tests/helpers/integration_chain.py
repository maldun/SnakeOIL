"""The thinnest chain of the translator, for the integration steps of N-0 (A-23).

structure model -> SysML text -> check report, with a problem sink beside it. Each part
is passed in, so a step can hand in the real part instead of its stand-in.
"""

from collections.abc import Callable
from typing import Any

from snakeoil.model import StructureModel
from snakeoil.refcheck.report import Report

EXAMPLE = "thermostat_structure"


def run_chain(
    structure: StructureModel,
    sink: Any,
    translate: Callable[[str], str],
    check: Callable[[str], Report],
) -> tuple[str, Report]:
    """Pass one model through the chain; every part of the model must be in the text."""
    text = translate(EXAMPLE)
    for part in structure.parts:
        assert f"part def {part.name} " in text, part.name
    assert not sink.has_errors
    return text, check(text)
