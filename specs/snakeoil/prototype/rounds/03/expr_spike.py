from __future__ import annotations
from typing import NewType, Union

Celsius = NewType("Celsius", float)


class Expr:
    """Boolean expression node (what the translator would see)."""
    def implies(self, other: BoolLike) -> Expr: ...
    def __and__(self, o: BoolLike) -> Expr: ...
    def __invert__(self) -> Expr: ...


BoolLike = Union[bool, Expr]


def implies(a: BoolLike, b: BoolLike) -> Expr: ...
def always(p: BoolLike) -> Expr: ...
def expr(b: bool) -> Expr: ...


class Heater:
    power_on: bool
class Sensor:
    celsius: Celsius
class Thermostat:
    sensor: Sensor
    heater: Heater
    max_safe: Celsius


# Form A: plain bool operands, function form
def c_function(t: Thermostat) -> Expr:
    too_hot = t.sensor.celsius > t.max_safe
    return always(implies(too_hot, not t.heater.power_on))

# Form B: method directly on a comparison (plain bool)
def c_method_plain(t: Thermostat) -> Expr:
    too_hot = t.sensor.celsius > t.max_safe
    return too_hot.implies(not t.heater.power_on)

# Form C: method on an explicit wrapper
def c_method_wrapped(t: Thermostat) -> Expr:
    too_hot = expr(t.sensor.celsius > t.max_safe)
    return always(too_hot.implies(not t.heater.power_on))
