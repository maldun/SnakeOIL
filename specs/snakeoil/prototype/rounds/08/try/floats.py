"""Runs the model: with ordinary computer numbers, or exactly to find where a claim is false.

Runs inside the closed box, because a model is Python code.
"""

import importlib.machinery
import importlib.util
import json
import sys
from fractions import Fraction

sys.path.insert(0, "/m/stub")
sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("model", "/m/model.pyoil")
module = importlib.util.module_from_spec(importlib.util.spec_from_loader("model", loader))
sys.modules["model"] = module
loader.exec_module(module)
ask = json.loads(sys.argv[1])
Model = getattr(module, ask["name"])
out = next(n for n, f in vars(Model).items() if getattr(f, "is_output", False))


def holds(o, claim):
    try:
        getattr(o, claim)()
    except AssertionError:
        return False
    return True


def fails_at(o, claim):
    """The line of the model whose `assert` is false, or None."""
    try:
        getattr(o, claim)()
    except AssertionError as e:
        line, tb = None, e.__traceback__
        while tb:
            if tb.tb_frame.f_code.co_filename.endswith("model.pyoil"):
                line = tb.tb_lineno
            tb = tb.tb_next
        return line
    except ArithmeticError:
        return None
    return None


def counterexample(claim):
    """Exact fractions, few steps, small numbers first. None says nothing about the claim being true."""
    for steps in range(6):
        for a in (2, 3, 9, Fraction(1, 4), 100):
            for first in (max(a, 1), 10 * max(a, 1), Fraction(1), Fraction(1, 10)):
                for tol in (Fraction(1, 10**9), Fraction(1, 10), Fraction(1), Fraction(10)):
                    values = {"a": a, "first_guess": first, "tol": tol, "max_steps": steps}
                    o = Model(**{k: Fraction(v) if k != "max_steps" else v for k, v in values.items()})
                    if o.assumptions() and (line := fails_at(o, claim)):
                        return {"line": line, "values": {k: str(v) for k, v in values.items()}}
    return None


if ask.get("exact"):
    print(json.dumps({claim: counterexample(claim) for claim in ask["claims"]}))
elif ask["values"]:
    o = Model(**ask["values"])
    value = getattr(o, out)() if o.assumptions() else None
    print(json.dumps({"out": out, "met": o.assumptions(), "value": value}))
else:
    rows = []
    for a in (2.0, 3.0, 2e10):
        for tol in (1e-9, 1e-17):
            for claim in ask["claims"]:
                # the number of steps is an input: the smallest one for which a claim fails names the step
                step = next(
                    (n for n in range(61) if not holds(Model(a=a, first_guess=a, tol=tol, max_steps=n), claim)),
                    None,
                )
                # a claim about the result says nothing if no number of steps gives one: do not call that "holds"
                if step is None and out in getattr(Model, claim).__code__.co_names:
                    models = (Model(a=a, first_guess=a, tol=tol, max_steps=n) for n in range(61))
                    if all(getattr(m, out)() is None for m in models):
                        step = "no result"
                rows.append([a, tol, claim, step])
    print(json.dumps(rows))
