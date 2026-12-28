# OMG SysML v2 examples, ported to SnakeOIL (EPL-2.0)

The files in this folder are adaptations of example models from the OMG SysML v2 Release.
They are licensed under the Eclipse Public License 2.0 (`LICENSE` in this folder), not
under the MPL-2.0 of the rest of the repository. SPDX-License-Identifier: EPL-2.0

## Source
- Repository: https://github.com/Systems-Modeling/SysML-v2-Release
- Release: 2026-09.1
- Originals (below `sysml/src/` of the release):

| Port | Original |
|---|---|
| `flashlight.pyoil` | `examples/Flashlight Example/Flashlight Example.sysml` |
| `flashlight_structure.pyoil` | `examples/Flashlight Example/Flashlight Example.sysml` (structure only) |
| `package_example.pyoil` | `training/01. Packages/Package Example.sysml` |
| `comment_example.pyoil` | `training/01. Packages/Comment Example.sysml` |
| `documentation_example.pyoil` | `training/01. Packages/Documentation Example.sysml` |
| `part_definition_example.pyoil` | `training/02. Part Definitions/Part Definition Example.sysml` |
| `generalization_example.pyoil` | `training/03. Generalization/Generalization Example.sysml` |
| `subsetting_example.pyoil` | `training/04. Subsetting/Subsetting Example.sysml` |
| `redefinition_example.pyoil` | `training/05. Redefinition/Redefinition Example.sysml` |
| `requirement_derivation_example.pyoil` | `examples/Requirements Examples/RequirementDerivationExample.sysml` |

## Copyright of the originals
As listed in the README of the release:

Copyright © 2019-2021 California Institute of Technology (Jet Propulsion Laboratory)
Copyright © 2019-2026 DEKonsult
Copyright © 2019-2021 IncQuery Labs Ltd.
Copyright © 2019-2026 Intercax LLC
Copyright © 2019-2021 Itemis
Copyright © 2019-2026 Mgnite Inc.
Copyright © 2019-2026 Model Driven Solutions, Inc.
Copyright © 2019-2026 SAF Consulting
Copyright © 2022 Siemens AG
Copyright © 2021-2025 Twingineer LLC

## Changes
Copyright © 2026 Stefan Reiterer for the changes, under EPL-2.0.

The models were rewritten from SysML v2 textual notation into the SnakeOIL dialect (`.pyoil`).
Names are in snake case, and some forms are expressed differently. `docs/deviations.md`
lists each deviation, and `tests/helpers/omg_rewrites.toml` lists the rewrites applied to
an original before it is compared with the translation of its port.

## Use in the checks
The tests read the ports from `third_party/omg-ports/`. Run `tools/link_examples.sh` once
after cloning to make that path a link to this folder.

Note: some docstrings in the ports still say "never committed". They are left unchanged
so that the files the checks read stay exactly as they were.
