# SPDX-License-Identifier: MPL-2.0
"""Checks of the structure reader for amendment A-66 (N-2.1, stage 1): example runs.

Found with the alarm clock of G-BEHAVIOR.SELF (`ideas/alarm-clock-gaps.md`): the function
`one_use(use: Usage)` was left out of the result, with exit code 0 and no warning (NFR-3).
Runs get a meaning in G-BEHAVIOR.RUNS; until then they are an error.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

MODEL = (
    "from snakeoil import Part, State, StateMachine, attribute\n\n\n"
    "class Clock(Part):\n    time: attribute[float] = 10.0\n\n\n"
    "class Usage(StateMachine):\n    subject = Clock\n\n"
    "    class Idle(State):\n        initial = True\n\n\n"
)


def problems(head: str) -> list[tuple[str, str, int]]:
    diagnostics = Diagnostics()
    source = MODEL + head + '\n    """Use the clock."""\n'
    read_source(source, "m.pyoil", diagnostics)
    return [(p.kind, p.name, p.line) for p in diagnostics.problems]


@pytest.mark.req("REQ-SRD-127")
@pytest.mark.parametrize(
    "head",
    [
        "def one_use(use: Usage) -> None:",
        "def one_use(clock: Clock) -> None:",
        "async def one_use(use: Usage) -> None:",
        'def one_use(use: "Usage") -> None:',
        "def one_use(count: int, *, use: Usage | None = None) -> None:",
        "def one_use(use: Usage, clock: Clock) -> None:",
    ],
    ids=["machine", "part", "async", "type as text", "keyword only", "two"],
)
def test_tc_srd_134_an_example_run_is_an_error(head: str) -> None:
    """TC-SRD-134: a top-level function that takes a part or a machine is one error.

    Example: `def one_use(use: Usage) -> None:` at line 15 names one_use.
    """
    # Given a model with an example run / When it is read
    found = problems(head)

    # Then there is one error at its line, naming it
    assert found == [("error", "one_use", MODEL.count("\n") + 1)]


@pytest.mark.req("REQ-SRD-127")
@pytest.mark.req("REQ-SRD-129")
@pytest.mark.parametrize(
    "head",
    ["def helper(use):", "def helper(count: int) -> int:", "def helper() -> Clock:"],
    ids=["no type", "a type outside the model", "only the result"],
)
def test_tc_srd_134_a_helper_is_no_example_run(head: str) -> None:
    """TC-SRD-134: a function without such a parameter is no error, only unmarked.

    Example: `def helper(use):`, which cannot be told from a helper (A-66, decision 2).
    """
    # Given a model with a helper / When it is read
    found = problems(head)

    # Then the only problem is the warning for a function without a mark (A-67)
    assert found == [("warning", "helper", MODEL.count("\n") + 1)]
