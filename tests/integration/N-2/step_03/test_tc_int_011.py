"""N-2 step 3: the real behavior reader (TC-INT-011; makes IF-007 real)."""

from pathlib import Path

import pytest
from tests.helpers.mocks.if_007_behavior_model import example_machines

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_model, read_source

ROOT = Path(__file__).resolve().parents[4]
BAD = (
    "from snakeoil import State, StateMachine\n\n\n"
    "class Flow(StateMachine):\n    subject = Nothing\n\n"
    "    class Idle(State):\n        initial = True\n"
)


@pytest.mark.req("IF-007")
def test_tc_int_011_the_real_behavior_reader() -> None:
    """TC-INT-011: machines as the stand-in; a wrong subject is an error.

    Example: `subject = Nothing` of the machine at line 4.
    """
    # Given the real reader
    good, bad = Diagnostics(), Diagnostics()

    # When the Snake example and a bad machine are read
    model = read_model(ROOT / "examples" / "snake.pyoil", good)
    read_source(BAD, "m.pyoil", bad)

    # Then the machines equal the stand-in
    assert good.problems == []
    assert model.state_machines == example_machines()
    # And one error names the machine and its line
    (problem,) = bad.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "Flow", 4)
