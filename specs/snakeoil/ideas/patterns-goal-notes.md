# Notes: goal "patterns" (metaprogramming and algorithmic modeling)

Status: idea of the owner (maldun), discussed 2026-11-24 and 2026-11-25, **not a goal yet** (no explore phase run, no TLS entry). Decided by the owner: it is a **new goal**, not a subgoal of G-MVP.

## What the owner wants
Use Python's capabilities for metaprogramming and dynamic typing to generate SysML more efficiently. Driving use cases (all of them): families of near-identical parts and ports (sensors 1 to N), reusable templates with parameters (a generic `Controller[T]`), generating a model from data (CSV, database, requirements table), computed names and attributes, and **algorithmic modeling with re-use of patterns**.

## What it collides with
DR-5 (models are never executed: safety for untrusted models, same result everywhere, NFR-2, NFR-3) and DR-1/FR-1 (models are valid, type-checkable Python that IDEs and mypy understand). Python's dynamic features are exactly what mypy and IDEs cannot see. DR-6's preparse step (source text to source text) was kept as an unused escape hatch.

## Levels considered
| Level | What | DR-5 | Typing |
|---|---|---|---|
| A: static templates | constructs `ast` can read and the reader expands: 3.12 generic classes `class Sensor[T](Part)`, decorators like `@repeat(3)`, inheritance | kept | mypy checks |
| B: own evaluator for a safe subset | the reader interprets a small subset (loops over `range(n)`, comprehensions, constants, f-strings for names) over the `ast`; no `exec`, no imports | kept in spirit | mypy sees real Python |
| C: real execution | sandboxed generator stage that writes an expanded plain `.pyoil` | broken: needs a new decision | weak: generated names invisible to mypy |

Levels A and B alone do not cover data-driven generation and algorithmic patterns.

## Candidate design (proposed by the assistant, not decided)
Separate code from models. A **pattern** is trusted code (an ordinary Python function or class in a pattern library; it may compute freely). A **model** stays data and is never executed: it only *invokes* a named pattern with literal arguments, in a declarative form the `ast` reader can read, e.g. `sensors = use(SensorArray, n=3)` inside a part class. The reader resolves the invocation by running the registered pattern, which returns an expansion in the form of the normal structure model (IF-002); writer and pilot check work unchanged.
- DR-5's safety argument survives: the trust boundary moves from "the model" to "the pattern library"; an untrusted model cannot run arbitrary code.
- Reproducibility (NFR-2): patterns must be pure and deterministic; run them in a subprocess without network or file access (NFR-7); record pattern version and a hash of its code in a header of the expansion.
- The expansion is a reviewable artifact for people and coding agents.
- Typing: a generated `.pyi` stub next to the model makes the generated names visible to mypy and the IDE; pattern signatures are typed. **Not tested yet** whether mypy copes with `use(...)`.
- Diagnostics need a provenance chain (`m.pyoil:12 (SensorArray n=3, pattern.py:40)`).
- New trusted component to verify: the pattern library. A malicious pattern can do anything; fine for the owner's own patterns, a new decision if patterns are ever shared.

## Open decisions for the owner
1. Trust model: patterns are the owner's trusted code and the model only invokes them (assistant recommends), or a model itself must be able to define computation (then DR-5 goes).
2. Place in the plan: owner decided 2026-11-25: a **new goal** (assistant suggested iteration 2, after G-MVP).
3. Visibility for typing: generated `.pyi` stub acceptable, or must mypy see the expansion natively?
4. What "efficient" must mean in the outcome criterion (fewer lines, fewer mistakes, speed?).
5. Which file is the source of truth for review and traceability: the model with `use(...)`, or the expansion?

## Proposed first steps (explore phase)
1. Requirements interview and a top-level spec entry (FR/NFR with technology independent outcome criteria; amend DR-5/DR-6 only after the owner's decision on question 1).
2. Throwaway spike (explore, not product code): one pattern `SensorArray(n)`, invoked from a model, expanded into the structure model, written by the writer, checked by the pilot; and mypy with a generated stub. Question to answer: how does the result read for a person, mypy and the pilot?
3. Then goal.md, plan package, and the usual phases.
