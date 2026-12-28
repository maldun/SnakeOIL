# SPDX-License-Identifier: MPL-2.0
"""Reading a model file into a structure model (N-2).

N-2 wires its children: the structure reader (N-2.1) gets the state reader (N-2.3)
from here, so the children import each other nowhere. `read_source(source, file,
diagnostics)` and `read_model(path, diagnostics)` are those of `reader.structure`
with the state reader given.
"""

from functools import partial

from snakeoil.reader import structure
from snakeoil.reader.relations import FormulaReader
from snakeoil.reader.requirements import read_requirements
from snakeoil.reader.states import StateReader

read_source = partial(
    structure.read_source, machines=StateReader, formulas=FormulaReader
)
read_model = partial(structure.read_model, machines=StateReader, formulas=FormulaReader)

__all__ = ["read_model", "read_requirements", "read_source"]
