# SPDX-License-Identifier: LGPL-3.0-or-later
"""The requirement reader (N-2.2). Stub: real code comes with task T-16."""

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import RequirementModel, StructureModel


def read_requirements(
    source: str, file: str, structure: StructureModel, diagnostics: Diagnostics
) -> RequirementModel:
    """Read the requirement classes of a model (stub: returns no requirement)."""
    return RequirementModel()
