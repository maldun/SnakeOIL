"""Unit checks of the state machine reader beyond the acceptance scenarios (slice 6, T-30, T-31)."""

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

SOURCE = (
    "from snakeoil import Part, State, StateMachine, attribute, on_entry, transition\n\n\n"
    "class G(Part):\n    ok: attribute[bool]\n\n\n"
    "class M(StateMachine):\n"
    '    """Doc."""\n\n'
    "    subject = G\n\n"
    "    class A(State):\n"
    '        """Doc."""\n\n'
    "        initial = True\n\n"
    "        @on_entry\n"
    "        @staticmethod\n"
    "        def up(g: G) -> None:\n"
    '            """Doc."""\n'
    "            g.ok = True\n"
    "            g.ok = False\n\n"
    "    class B(State): ...\n\n"
    "    @transition(A, B, trigger=3)\n"
    "    @staticmethod\n"
    "    def go(g: G) -> bool:\n"
    "        return g.ok\n"
)


def test_a_docstring_is_no_body_statement_and_a_bad_trigger_is_an_error() -> None:
    """A docstring is no body statement of an action, and a trigger that is no lambda is an error.

    Example: two statements `g.ok = True; g.ok = False` and the error for `trigger=3`.
    """
    # Given a machine whose action has a docstring and two statements and whose trigger is no lambda
    diagnostics = Diagnostics()

    # When it is read
    model = read_source(SOURCE, "m.pyoil", diagnostics)

    # Then the body holds the two statements without the docstring
    action = model.state_machines[0].states[0].actions[0]
    assert action.body == "g.ok = True; g.ok = False"
    # And the trigger that is no lambda is one error naming the transition; no transition is read
    assert [(p.name, p.kind) for p in diagnostics.problems] == [("go", "error")]
    assert model.state_machines[0].transitions == []
