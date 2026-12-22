# SPDX-License-Identifier: MPL-2.0
"""What the person who runs the overlay asks for. A model cannot ask for any of it.

Time and chance are allowed (maldun). `--seed N` starts chance from N, so that a
result can be made again; without it a seed is chosen and noted in the plain model.
`--strict` refuses time, and chance without a given seed, and compares two runs: a
test of whether a model gives the same result every time. It is no protection, since a
model can get around it. The rules for files, network and programs always hold.
"""

from collections.abc import Iterator, Sequence
from dataclasses import dataclass, replace
from pathlib import Path

from snakeoil.constants import SUFFIX
from snakeoil.support.constants import PURE


@dataclass(frozen=True)
class Options:
    """One call of the overlay."""

    model: Path
    target: Path  # the plain model to write
    debug: bool = False
    seed: int | None = None  # the one the person gave
    strict: bool = False


class BadOutput(ValueError):
    """The place asked for with -o cannot hold a plain model of this model."""


@dataclass
class _Given:
    debug: bool = False
    seed: int | None = None
    strict: bool = False
    output: str | None = None
    model: str | None = None


def _value(given: _Given, option: str, value: str) -> _Given | None:
    if option == "-o":
        return replace(given, output=value)
    if not (value.isascii() and value.isdigit()):
        return None
    return replace(given, seed=int(value))


def _word(given: _Given, word: str, rest: Iterator[str]) -> _Given | None:
    if word == "--pdb":
        return replace(given, debug=True)
    if word == "--strict":
        return replace(given, strict=True)
    if word in ("--seed", "-o"):
        value = next(rest, None)
        return None if value is None else _value(given, word, value)
    if word.startswith("-") or given.model is not None:
        return None
    return replace(given, model=word)


def _given(argv: Sequence[str]) -> _Given | None:
    given: _Given | None = _Given()
    rest = iter(argv)
    for word in rest:
        given = _word(given, word, rest) if given else None
    return given


def _target(model: Path, output: str | None) -> Path:
    """Beside the model: the fingerprints and the imports are read from there."""
    if output is None:
        return model.with_name(f"{model.stem}{PURE}{SUFFIX}")
    target = Path(output).absolute()
    if not target.name.endswith(f"{PURE}{SUFFIX}"):
        raise BadOutput(
            f"-o {output}: the name of a plain model ends in {PURE}{SUFFIX}"
        )
    if target.parent.resolve() != model.parent:
        raise BadOutput(f"-o {output}: a plain model lies in the folder of its model")
    return model.parent / target.name


def parse(argv: Sequence[str]) -> Options | None:
    """The call; None for a bad one. BadOutput if only the output is wrong."""
    given = _given(argv)
    if given is None or not given.model:
        return None
    model = Path(given.model).resolve()
    if model.suffix != SUFFIX or model.name.endswith(f"{PURE}{SUFFIX}"):
        return None
    return Options(
        model,
        _target(model, given.output),
        given.debug,
        given.seed,
        given.strict,
    )
