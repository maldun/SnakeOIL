# SPDX-License-Identifier: MPL-2.0
"""The names a model imports (IF-001, REQ-LIB-001 to REQ-LIB-005).

Models are valid Python: these names exist so editors and type checkers
understand a model. The translator never runs a model; it reads its syntax
tree, so nothing here has to do real work.
"""

import inspect
from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

# The lower-case name is part of the language: `attribute[int]` (REQ-LIB-002).
type attribute[V] = V  # noqa: PYI042
"""Annotation of an attribute of a part: `max_safe: attribute[float]`."""


class _Member:
    """Stands for a member that is only annotated, when a model runs (overlay)."""

    if not TYPE_CHECKING:  # a type checker must still see a wrong name as wrong

        def __getattr__(self, name):
            if name.startswith("__"):
                raise AttributeError(name)
            return _Member()


@dataclass(frozen=True)
class _Placeholder:
    """An annotated member of a part value, as `motor.speed` (REQ-LIB-042)."""

    instance: object
    name: str


def _annotated(cls: type, name: str) -> bool:
    """The class or a general class of it annotates the name."""
    return any(name in inspect.get_annotations(owner) for owner in cls.__mro__)


class _Body(dict[str, object]):
    """A class body in which `perform(x, a=port.f)` can name an annotated member."""

    def __missing__(self, key: str) -> object:
        notes = self.get("__annotations__")
        if isinstance(notes, dict) and key in notes:
            return _Member()
        raise KeyError(key)


class _Members(type):
    """Lets `Person.request_port` exist at run time, as `connect` needs it."""

    if not TYPE_CHECKING:

        @classmethod
        def __prepare__(mcs, name, bases, **keywords):
            return _Body()

        def __getattr__(cls, name):
            if _annotated(cls, name):
                return _Member()
            message = f"type object '{cls.__name__}' has no attribute '{name}'"
            raise AttributeError(message)


class Part(metaclass=_Members):
    """Base class of the parts of a model: `class Heater(Part)`.

    A call may take nested part usages as keywords: `System(sub1=Subsystem1())` (REQ-LIB-034).
    """

    def __init__(self, **usages: "Part") -> None:
        self._snakeoil_usages = usages  # no name a model can give a member

    if not TYPE_CHECKING:  # a type checker must still see a wrong name as wrong

        def __getattr__(self, name):
            if _annotated(type(self), name):
                return _Placeholder(self, name)
            message = f"'{type(self).__name__}' object has no attribute '{name}'"
            raise AttributeError(message, name=name, obj=self)


class In:
    """Direction marker: the port receives."""


class Out:
    """Direction marker: the port sends."""


class Port[D, T]:
    """Annotation of a declarative port: `power_on: Port[In, bool]`."""


class Attribute(metaclass=_Members):
    """Base class of the definitions of attribute types: `class Light(Attribute)` (REQ-LIB-013)."""


class PortDef(metaclass=_Members):
    """Base class of port definitions: `class LightPort(PortDef)` (REQ-LIB-014).

    Its members are annotated `Port[direction, T]`.
    """


type Conjugate[P] = P
"""Annotation of the opposite side of a port: `light_port: Conjugate[LightPort]`.

SysML writes `~LightPort`; a type checker rejects that in an annotation (REQ-LIB-015).
"""


type Ref[P] = P
"""Annotation of a reference part: `driver: Ref[Person]` is `ref part driver : Person;` (REQ-LIB-025)."""

type Many[P, *Bounds] = P
"""Annotation of a part usage with a multiplicity (REQ-LIB-025).

`Many[P]` is `[*]`, `Many[P, Literal[4]]` is `[4]`, `Many[P, Literal[4], Literal[6]]` is
`[4..6]`; the bounds are `Literal` types because `Many[P, 4]` fails strict mypy.
"""


def abstract[C: type](cls: C) -> C:
    """Mark a part class as abstract: `@abstract class Vehicle(Part)`. Returned unchanged (REQ-LIB-026)."""
    _mark(cls, "__snakeoil_abstract__", True)
    return cls


def subsets(member: str) -> Any:
    """Value of a member that subsets another member of the same class: `eng: Engine = subsets("parts")`.

    The name is a string because the member is no name in the class body. Never evaluated in
    a translation; typed `Any` so that it fits every annotation (REQ-LIB-027).
    """
    return None


def redefines(member: object) -> Any:
    """Value of a member that redefines a member of a general type: `= redefines(Vehicle.eng)`.

    Never evaluated in a translation; typed `Any` so that it fits every annotation (REQ-LIB-027).
    """
    return None


def private[C: type](cls: C) -> C:
    """Mark a definition class as private: `@private class Automobile(Part)`. Returned unchanged (REQ-LIB-031)."""
    _mark(cls, "__snakeoil_private__", True)
    return cls


def public[C: type](cls: C) -> C:
    """Mark a definition class as public: `@public class Automobile(Part)`. Returned unchanged (REQ-LIB-031)."""
    _mark(cls, "__snakeoil_public__", True)
    return cls


def public_import(*names: object) -> None:
    """Make the import of a library name public: `public_import(TorqueValue)` (REQ-LIB-032).

    Never evaluated in a translation; the reader looks at the syntax only.
    """


def comment(text: str, *, about: object = None) -> Any:
    """A comment of the package: `comment("text")`, `Comment1 = comment("text")`, `comment("text", about=Car)`.

    Typed `Any` so that the result can be assigned to a name (REQ-LIB-032).
    """
    return None


def doc(text: str, *, about: object) -> None:
    """The documentation of an alias: `doc("text", about=Car)` (REQ-LIB-032)."""


class Requirement:
    """Base class of a requirement definition without constraint: `class Req1(Requirement)` (REQ-LIB-034)."""


class Original[R: Requirement]:
    """Annotation of the original end of a derivation: `r1: Original[Req1]` (REQ-LIB-034)."""


class Derived[R: Requirement]:
    """Annotation of a derived end of a derivation: `r1_1: Derived[Req1_1]` (REQ-LIB-034)."""


class Derivation:
    """Base class of a derivation definition; a call is a derivation usage (REQ-LIB-034).

    `D(r1=req1, r1_1=req1_1)` in a usage context binds each end to a `satisfy` declaration.
    """

    def __init__(self, **ends: Requirement) -> None:
        self.ends = ends


def usage[C: type](cls: C) -> C:
    """Mark a part class as a part usage without a type: `@usage class Context(Part)` (REQ-LIB-034)."""
    _mark(cls, "__snakeoil_usage__", True)
    return cls


def ref[T](target: T) -> T:
    """A reference to a module-level usage in a context: `system = ref(system)` (REQ-LIB-034)."""
    return target


def satisfy[R: Requirement](requirement: type[R], *, by: str) -> R:
    """A satisfy declaration in a context: `r = satisfy(Req1, by="system.sub1")`.

    The path is a string, as for `subsets("parts")`; it is never evaluated in a translation
    (REQ-LIB-034). The result stands for the requirement usage.
    """
    return requirement()


class Interface:
    """What `connect` returns: the interface between two ports (REQ-LIB-016)."""


def connect(first: object, second: object, *, perform: object = None) -> Interface:
    """Connect two ports of nested parts: `link = connect(User.out_port, Lamp.in_port)`.

    The keyword `perform=usage.flow` names a flow of an action usage that the interface
    performs (REQ-LIB-020). The reader looks at the syntax only; the arguments are never
    evaluated in a translation (REQ-LIB-016).
    """
    return Interface()


def bind(first: object, second: object) -> None:
    """Bind two values or two ports: `bind(motor.speed, gearbox.input_speed)`.

    A statement in a part class (REQ-LIB-041). The reader looks at the syntax only; the
    arguments are never evaluated in a translation.
    """


def assert_constraint[F: Callable[..., bool]](formula: F) -> F:
    """State a relation that holds for every such part (REQ-LIB-043).

    `geared = assert_constraint(lambda g: g.a == g.b)`, a bare call, or over a method
    with `self`. The reader looks at the syntax only; the formula is never evaluated in
    a translation.
    """
    return formula


class Expression:
    """A formula as the value of an attribute (REQ-LIB-043).

    `total: attribute[float] = Expression(lambda g: g.a + g.b)`. The reader looks at
    the syntax only; the formula is never evaluated in a translation.
    """

    def __new__(cls, formula: Callable[[Any], object]) -> Any:
        """The value that stands for the formula when the model runs as Python."""
        return super().__new__(cls)


class Action(metaclass=_Members):
    """Base class of the action definitions: `class IlluminateRegion(Action)` (REQ-LIB-018).

    A class nested in an action class is a nested action.
    """


class Param[D, T]:
    """Annotation of a typed action parameter: `light: Param[Out, Light]` (REQ-LIB-019).

    An untyped parameter is annotated with `In` or `Out` alone.
    """


class Flow:
    """What `flow` returns: a succession flow between two parameters (REQ-LIB-020)."""


def flow(first: object, second: object) -> Flow:
    """Connect the parameter of one nested action to the parameter of another.

    `light_flow = flow(Produce.light, Reflect.light)`; never evaluated in a translation.
    """
    return Flow()


def perform(action: object, **bindings: object) -> None:
    """Let a part perform a nested action of an action usage (REQ-LIB-020).

    `perform(illuminate.Press, request=request_port.request)`; the keyword arguments bind
    parameters to features of ports of the part. Never evaluated in a translation.
    """


class State:
    """Base class of the states of a machine: `class Idle(State)` nested in a StateMachine (REQ-LIB-022).

    `initial = True` marks the state the machine starts in.
    """

    initial: bool = False


class StateMachine:
    """Base class of the state machines: `class GameFlow(StateMachine)` (REQ-LIB-022).

    `subject = SnakeGame` names the part whose features the guards read. A class nested
    in it that derives from State is a state.
    """

    subject: type[Part]


def on_entry[F: Callable[..., None]](function: F) -> F:
    """Mark a method of a state as its entry action (REQ-LIB-023). The method is returned unchanged."""
    return function


def on_exit[F: Callable[..., None]](function: F) -> F:
    """Mark a method of a state as its exit action (REQ-LIB-023). The method is returned unchanged."""
    return function


def transition[F: Callable[..., bool]](
    source: type[State],
    target: type[State],
    *,
    trigger: Callable[[Any], bool] | None = None,
) -> Callable[[F], F]:
    """Mark a method of a machine as the transition from `source` to `target` (REQ-LIB-023).

    The method is the guard: a single `return` of a condition on the subject, which is its
    first parameter. `trigger` is an optional lambda; both are joined with `and`. The method
    is returned unchanged and never evaluated in a translation.
    """

    def apply(function: F) -> F:
        return function

    return apply


def _mark(target: object, marker: str, value: object) -> None:
    """Set a marker attribute that the reader looks for (not part of the type)."""
    setattr(target, marker, value)


def port[F: Callable[..., object]](function: F) -> F:
    """Mark a method as a signature port.

    The parameters of the method are the inputs of the port, its return type is
    the output. The reader looks for the marker `__snakeoil_port__`.
    """
    _mark(function, "__snakeoil_port__", True)
    return function


def unsafe[F: Callable[..., object]](function: F) -> F:
    """Mark a helper function that is not checked; the function is returned unchanged."""
    return function


def requirement[C: Callable[..., object]](*, id: str) -> Callable[[C], C]:
    """Mark a class or a function as a requirement of the model.

    `id` becomes the short name in the SysML text. The reader looks for the
    marker `__snakeoil_requirement__`; the class itself is returned unchanged.
    """

    def decorate(cls: C) -> C:
        _mark(cls, "__snakeoil_requirement__", id)
        return cls

    return decorate


def limits(*, max_parts: int | None = None, recursion: int | None = None) -> None:
    """The limits of the translator for this file (REQ-LIB-040); no effect when run."""


def implies(a: bool, b: bool) -> bool:
    """Implication: false only if a is true and b is false (REQ-LIB-010)."""
    return (not a) or b


def always(p: bool) -> bool:
    """The property that p holds in every state (REQ-LIB-011); returns p."""
    return p


__all__ = [
    "Action",
    "Attribute",
    "Conjugate",
    "Derivation",
    "Derived",
    "Flow",
    "In",
    "Interface",
    "Many",
    "Original",
    "Out",
    "Param",
    "Part",
    "Port",
    "PortDef",
    "Ref",
    "Requirement",
    "abstract",
    "always",
    "attribute",
    "bind",
    "comment",
    "connect",
    "doc",
    "flow",
    "implies",
    "limits",
    "perform",
    "port",
    "private",
    "public",
    "public_import",
    "redefines",
    "ref",
    "requirement",
    "satisfy",
    "subsets",
    "unsafe",
    "usage",
]
