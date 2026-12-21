"""Regression checks for the findings F-1 to F-3 of the slice 6 verification (amendment A-17).

Written before the fixes (TC-SRD-057, TC-SRD-058, TC-SWR-040).
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import PartDef, StateDef, StateMachineDef, StructureModel
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import Part, State, StateMachine, attribute, on_entry, on_exit, transition\n\n\n"
    "class G(Part):\n    ok: attribute[bool]\n\n\n"
)
STATES = "    class A(State):\n        initial = True\n\n    class B(State): ...\n\n"


def machine(body: str, states: str = STATES) -> str:
    return "class M(StateMachine):\n    subject = G\n\n" + states + body


def read(body: str) -> tuple[StructureModel, list[Problem], str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    return model, [p for p in diagnostics.problems if p.kind == "error"], source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


@pytest.mark.req("REQ-SRD-057")
def test_tc_srd_057_a_second_entry_or_exit_action_is_an_error() -> None:
    """TC-SRD-057: more than one entry action, or more than one exit action, in a state.

    Example: `one` and `two` under `@on_entry` in the same state; the second is the error.
    """
    # Given a state with two entry actions and two exit actions
    states = (
        "    class A(State):\n"
        "        initial = True\n\n"
        "        @on_entry\n"
        "        @staticmethod\n"
        "        def one(g: G) -> None: ...\n\n"
        "        @on_entry\n"
        "        @staticmethod\n"
        "        def two(g: G) -> None: ...\n\n"
        "        @on_exit\n"
        "        @staticmethod\n"
        "        def three(g: G) -> None: ...\n\n"
        "        @on_exit\n"
        "        @staticmethod\n"
        "        def four(g: G) -> None: ...\n\n"
    )

    # When it is read
    model, errors, source = read(machine("", states))

    # Then the second of each kind is one error at its line, and the first is kept
    assert {(p.name, p.line) for p in errors} == {
        ("two", line_of(source, "def two")),
        ("four", line_of(source, "def four")),
    }
    kept = [(a.name, a.kind) for a in model.state_machines[0].states[0].actions]
    assert kept == [("one", "entry"), ("three", "exit")]


@pytest.mark.req("REQ-SRD-058")
def test_tc_srd_058_constructs_that_would_be_lost_are_errors() -> None:
    """TC-SRD-058: a second transition decorator, async methods, a state action on a machine, two subjects.

    Example: `async def` under `@transition` is an error, not silently dropped.
    """
    # Given a machine with the four forms
    body = (
        "    @transition(A, B)\n"
        "    @transition(B, A)\n"
        "    @staticmethod\n"
        "    def twice(g: G) -> bool:\n        return g.ok\n\n"
        "    @transition(A, B)\n"
        "    async def later(g: G) -> bool:\n        return g.ok\n\n"
        "    @on_entry\n"
        "    @staticmethod\n"
        "    def misplaced(g: G) -> None: ...\n"
    )
    source = HEADER + machine(body) + "    subject = G\n"

    # When it is read
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)

    # Then there is one error each, with the name and the line
    found = {(p.name, p.line) for p in diagnostics.problems if p.kind == "error"}
    assert found == {
        ("twice", line_of(source, "def twice")),
        ("later", line_of(source, "async def later")),
        ("misplaced", line_of(source, "def misplaced")),
        ("M", line_of(source, "class M")),
    }


@pytest.mark.req("REQ-SRD-048")
def test_tc_srd_058_an_annotated_initial_is_seen() -> None:
    """TC-SRD-058: `initial: bool = True` marks the initial state like `initial = True`.

    Example: no message "has no initial state" for the annotated form.
    """
    # Given a machine whose initial state is written with an annotation
    states = "    class A(State):\n        initial: bool = True\n\n    class B(State): ...\n\n"

    # When it is read
    model, errors, _ = read(machine("", states))

    # Then A is the initial state and there is no problem
    assert errors == []
    assert [s.initial for s in model.state_machines[0].states] == [True, False]


@pytest.mark.req("REQ-SWR-036")
@pytest.mark.parametrize("subject", ["gadget", "do", "Gadget"])
def test_tc_swr_040_the_subject_reference_has_a_leading_underscore(
    subject: str,
) -> None:
    """TC-SWR-040 (A-58): the reference to the subject is `_` and the class name.

    Example: `class gadget(Part)` gives `ref _gadget : gadget;`, which the pilot accepts, where
    `ref gadget : gadget;` is rejected.
    """
    # Given a part and a machine on it
    model = StructureModel(
        "m",
        parts=[PartDef(subject, 1, [])],
        state_machines=[
            StateMachineDef("M", subject, [StateDef("A", True, [], 4)], [], 3)
        ],
    )

    # When it is written
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)

    # Then there is no problem and the reference is written with the underscore
    assert [p for p in diagnostics.problems if p.kind == "error"] == []
    quoted = "'do'" if subject == "do" else subject
    assert f"ref _{subject} : {quoted};" in text
