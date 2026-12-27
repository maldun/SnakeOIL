"""Stand-in for the names the sketch needs; shows how `for`, `iter` and `next` get their meaning."""

import dataclasses
from collections.abc import Callable, Iterator
from typing import Any, dataclass_transform

type Input[T] = T


@dataclass_transform(kw_only_default=True, frozen_default=True)
class VerifiedSystem:
    """A method with its inputs and claims."""

    def __init_subclass__(cls, **kw: Any) -> None:
        dataclasses.dataclass(frozen=True, kw_only=True)(cls)


class Steps[T](Iterator[T]):
    """What `iter(...)` returns: the only thing that changes. Each `iter` starts anew."""

    def __init__(self, of: "Iteration[T]") -> None:
        self._of, self._left, self._begun = of, of.max_steps + 1, False
        self._value = of.first

    def __next__(self) -> T:
        if self._left == 0:
            raise StopIteration
        if self._begun:
            self._value = self._of.step(self._value)
        self._begun, self._left = True, self._left - 1
        return self._value


@dataclasses.dataclass(frozen=True, kw_only=True)
class Iteration[T]:
    """How it begins, what one step is, and after how many steps it ends."""

    first: T
    step: Callable[[T], T]
    max_steps: int

    def __iter__(self) -> Iterator[T]:
        return Steps(self)


def theorem[F: Callable[..., bool]](f: F) -> F:
    return f


def output[F: Callable[..., object]](f: F) -> F:
    """Proposal (ASM-B): marks the method whose value is what comes out."""
    f.is_output = True  # type: ignore[attr-defined]
    return f
