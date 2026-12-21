"""Check of the translation for amendment A-24 (stage 1): lost constructs stop the translation.

Finding G-1 of the second verification of G-MVP, the user's view (OC-5).
"""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

MODEL = """from snakeoil import Part, State, StateMachine, attribute, requirement


class Lamp(Part):
    level: attribute[int]


@requirement(id="R-1")
class InRange:
    subject = Lamp
    constraint = lambda lamp: lamp.level > 0

    @staticmethod
    def upper(lamp: Lamp) -> bool:
        return lamp.level < 100


class Flow(StateMachine):
    subject = Lamp

    class Off(State):
        initial = True

    class On(State):
        class Dim(State):
            pass

    @staticmethod
    def switch_on(lamp: Lamp) -> bool:
        return lamp.level > 0
"""
# Lines counted by hand in MODEL: def upper, class Dim, def switch_on.
LINES = (14, 25, 29)


@pytest.mark.req("REQ-SRD-112")
@pytest.mark.req("REQ-SRD-113")
@pytest.mark.req("REQ-RQR-030")
def test_tc_trn_011_lost_constructs_stop_the_translation(tmp_path: Path) -> None:
    """TC-TRN-011: exit 1, nothing written, one error for each of the three.

    Example: the state Dim inside On at line 25.
    """
    # Given the model with three constructs that were dropped before
    model = tmp_path / "lost.pyoil"
    model.write_text(MODEL, encoding="utf-8")
    target = tmp_path / "lost.sysml"
    err = io.StringIO()

    # When it is translated with -o
    code = main([str(model), "-o", str(target)], stdout=io.StringIO(), stderr=err)

    # Then exit 1, nothing written, and one error with file and line for each
    assert code == 1
    assert not target.exists()
    errors = [x for x in err.getvalue().splitlines() if " error: " in x]
    lines = sorted(int(x.split("lost.pyoil:")[1].split(":")[0]) for x in errors)
    assert lines == list(LINES)
