# SPDX-License-Identifier: MPL-2.0
"""Writing a structure model as SysML text (N-3).

N-3 wires its children: the document writer (N-3.1) gets the requirement writer
(N-3.2) and the state writer (N-3.3) from here, so it imports neither.
`write_structure(model, diagnostics, requirements=None, file=None)` is that of
`writer.structure` with the writers given.
"""

from functools import partial

from snakeoil.writer import structure
from snakeoil.writer.requirements import requirement_blocks
from snakeoil.writer.states import state_machine_block

write_structure = partial(
    structure.write_structure,
    fragments=structure.Fragments(requirement_blocks, state_machine_block),
)

__all__ = ["write_structure"]
