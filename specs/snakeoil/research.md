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
- Concept source: `input/Concept.md`. Stray files in `input/`: empty `sample.pyio`, an editor swap file.

## Relevant files
- input/Concept.md:1-37 – the concept (motivation, flow, verification, three demos in three languages)
- COPYING, COPYING.LESSER – GPL v3 text and LGPL v3
- input/sample.pyio – empty

## Current behavior / data flow
None, greenfield. Intended flow (`input/Concept.md:19-23`): write `.pyio`, compile to SysML v2, check formally, hand model to a coding agent.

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
