"""Stand-in for the names the sketch needs."""
from collections.abc import Callable
from typing import Any, dataclass_transform
import dataclasses

type Input[T] = T

@dataclass_transform(kw_only_default=True, frozen_default=True)
class VerifiedSystem:
    def __init_subclass__(cls, **kw: Any) -> None:
        dataclasses.dataclass(frozen=True, kw_only=True)(cls)

def theorem[F: Callable[..., bool]](f: F) -> F:
    return f
