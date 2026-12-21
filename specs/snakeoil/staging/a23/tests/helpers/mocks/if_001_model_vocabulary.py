"""Stand-in of IF-001: the names a model may import, as bare placeholders.

Does: offers Part, Port, Requirement, StateMachine, implies and always.
Does not: check types, mark anything, run any behavior.
"""


class Part:
    """Placeholder of the part base class."""


class Port[D, T]:
    """Placeholder of the port annotation."""


class Requirement:
    """Placeholder of the requirement base class."""


class StateMachine:
    """Placeholder of the state machine base class."""


def implies(a: bool, b: bool) -> bool:
    """Placeholder: returns True whatever it gets."""
    return True


def always(p: bool) -> bool:
    """Placeholder: returns True whatever it gets."""
    return True
