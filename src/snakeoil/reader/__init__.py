"""Reading a model file into a structure model (stub: real code in tasks T-09, T-10)."""

from pathlib import Path

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import StructureModel


def read_source(source: str, file: str, diagnostics: Diagnostics) -> StructureModel:
    """Read model source text (stub: returns an empty model)."""
    return StructureModel(module=Path(file).stem)


def read_model(path: Path, diagnostics: Diagnostics) -> StructureModel:
    """Read a model file (stub: returns an empty model)."""
    return StructureModel(module=path.stem)
