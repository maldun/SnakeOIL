# Research: SnakeOIL (greenfield)

## Questions
- Which official reference exists for SysML v2 textual notation, and under which license?
- Which public examples can serve as a syntax test corpus?
- What exists in the repository today?

## Summary
- Repository is empty apart from the license files (`COPYING` = GPL v3 text, `COPYING.LESSER` = LGPL v3 text, license chosen: LGPL-3.0-or-later), a one-line `README.md` and `input/Concept.md`. No existing code to integrate.
- Official reference: the OMG SysML v2 Pilot Implementation (GitHub Systems-Modeling/SysML-v2-Pilot-Implementation), reported as LGPL-3.0 and built on Eclipse/Maven. Examples, specification documents and the model library live in Systems-Modeling/SysML-v2-Release. Source: web search, 2026-11-16, not yet verified by reading the repositories.
- LGPL-3.0 code can be used from an LGPL v3 project (same license family); the license of the *examples* (needed to ship them as a test corpus) is still unverified: open question OQ-1.
- Running the pilot implementation needs a Java toolchain: a dependency decision for Plan.
- Concept source: `input/Concept.md`. Stray files in `input/`: empty `sample.pyoil`, an editor swap file.

## Relevant files
- input/Concept.md:1-37 – the concept (motivation, flow, verification, three demos in three languages)
- COPYING, COPYING.LESSER – GPL v3 text and LGPL v3
- input/sample.pyoil – empty

## Current behavior / data flow
None, greenfield. Intended flow (`input/Concept.md:19-23`): write `.pyoil`, compile to SysML v2, check formally, hand model to a coding agent.

## Existing utilities and patterns to reuse
- OMG pilot implementation as reference parser/validator (to be confirmed).
- OMG public example models as syntax test corpus (license to be confirmed).

## Constraints and risks found
- Java/Eclipse dependency of the pilot implementation.
- Example license unknown (OQ-1).

## Not investigated
- Other SysML v2 parsers (Tree-sitter grammars, other open implementations).
- Contents and size of the OMG example set.
- Formal checking tools in detail (deferred to Plan).
- Content of the web results was treated as data and not read in full.

## OMG example models (researched 2026-11-16, GitHub API, not yet cloned)
Repository `Systems-Modeling/SysML-v2-Release`, path `sysml/src/`. Its root `LICENSE` is the Eclipse Public License 2.0 (GitHub reports EPL-2.0). The pilot implementation repo is reported LGPL-3.0 (different license, see above).
- `examples/` (22 folders): Analysis, Arrowhead Framework, Association, Camera, Cause and Effect, Comment, Flashlight, Geometry, Import Tests, Individuals, Interaction Sequencing, Mass Roll-up, Metadata, Packet, Requirements, Room Model, Simple Tests, State Space Representation, Timeslice and Snapshot, Variability, Vehicle, v1 Spec Examples.
- `training/`: numbered lessons from 01 Packages through 25 Transitions and beyond (part definitions, ports, interfaces, actions, states, ...). Only the first 25 were listed.
- `validation/`: not looked at.
- Small candidates: `Camera Example` (2 files, about 250 bytes each), `Flashlight Example` (1 file, 1.2 KB), `Requirements Examples` (3 files, about 1 KB each), `Simple Tests` (many one-construct files of 0.2 to 2.5 KB: Part, Constraint, Enumeration, Action, ...), the training lessons 01 to 10.
- Large: `Vehicle Example` (Annex A SimpleVehicleModel, 73 KB, plus 3 smaller files).
- OQ-1 (license) partly answered: examples are EPL-2.0, not public domain. Copying them into this LGPL repo is a legal question for the owner; the safe plan is a download script that fetches them into an untracked folder. Not legal advice.

## Decision 2026-11-16 (owner)
- First compile target of G-MVP.CORE: `examples/Flashlight Example/Flashlight Example.sysml`.
- OMG examples are fetched by a download script into an untracked folder (add to `.gitignore` in Plan), never committed.
- Open: shipping our own rewrite of Flashlight. Two routes, owner to choose: (a) a faithful port of the OMG model is a derivative work; ship it in its own folder under EPL-2.0 with the notice and a pointer to the original; (b) an original example (different domain, written by us, same constructs) shipped under our license, with the OMG model used only as a download-time test. Not legal advice.

## Decision 2026-11-16 (owner): shipped example is original (route B)
- We ship an original example model (own domain, e.g. a desk lamp; same constructs as Flashlight), written by us, under LGPL-3.0-or-later.
- No port of an OMG model is shipped. OMG models are only used as download-time compile tests (untracked folder).
- Rule for the author of the example: do not copy names, structure or text of the OMG Flashlight model; design from the requirements of FR-3, FR-4 and FR-5.

## Spike results 2026-11-16 (round 03, see prototype/rounds/03/prototype-report.md)
- Pilot implementation release 2026-09.1 runs headless in rootless podman (JDK 21 image) from a self-contained jar; Maven is not needed to run it. Flashlight accepted.
- The method form `a.implies(b)` does not type-check on plain comparisons; function form does.
