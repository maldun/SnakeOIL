# Top-Level Specification, addendum: models that use other models (imports)

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-21
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md` (Approved 2026-11-16): new top-level items FR-14 to FR-19, NFR-8, NFR-9, NFR-10, NFR-11, STAB-1, one candidate goal and its proposed split. On approval the items move into `top-level-spec.md` (section 3 and section 2); until then this file is the draft. Technology independent. The facts behind it: `ideas/cross-file-imports-notes.md` (spike of 2026-12-21).

Merged into `top-level-spec.md` on 2026-12-22 (items, constraints, scenarios, risks, prototype decision, candidate goals). This file stays as the record and for section 7 (notes for Plan), which is not part of the top-level spec.

Approved by: Mal'Dun Finsterschreck, 2026-12-28

## 1. Context and goal
Today one model is one file. Models grow (the concept `input/snake_oil.pyoil` is already long), and parts such as an engine should be written once and used in many models, by one person or by several. Goal: a model can use what another model file defines, with the same ease and the same rules a Python programmer knows from Python imports, and the result is still one precise, checkable description. Modules may later come from a trusted library of verified modules (SnakeLib in the concept); that library itself is not part of this addendum.

Decisions of the interview (maldun, 2026-12-21):
- Splitting one model and reusing parts across models are equally important.
- Everything the language can name must be importable (parts, definitions, requirements, actions, state machines). If that proves too much, the minimum is: whole modules/parts come along with their requirements and actions, and those stay hidden.
- By default an importer sees only what the module marks public.
- Sources are the project's own folders, or a trusted library; no arbitrary downloaded models. This lowers the threat.
- Hidden requirements still count in the importer's traces (maldun 2026-12-21): hiding limits what the importer can name or change, not what the checks and traces include.
- Cycles between files: an error (option A, maldun 2026-12-21). Python allows some cycles and fails on others depending on the order in which code runs; a model file is never run, so that rule cannot be copied and would make the result depend on the file translated first (NFR-8). Allowing cycles later (the files checked together) breaks no model that works today.
- How files are found follows Python: a path variable names the folders, and a folder with a front-page file (`__init__.pyoil`) is a package that holds the files below it.
- Result: one result per model file by default, a combined single result on request (a flag).
- Failures follow Python: the first problem stops the run, names file, line and reason, and nothing is written.

## 2. Scope
### In scope
FR-14 to FR-19, NFR-8, NFR-9, STAB-1 below, also those for later iterations; the iteration is decided by its goal in Plan.
### Out of scope (non-goals)
- The library of verified modules (SnakeLib: search by function, ranked by maturity and trust). Own later goal (FR-20 below only records it).
- Downloading or fetching models from outside the machine.
- Changing or checking the *content* of an imported module (that is the module's own goal).
### Candidate goals (increments) and proposed first split
Goal structure (maldun, 2026-12-21): imports are their own goal, **G-IMPORT** (`goals/G-IMPORT/goal.md`), not part of G-CONCEPT. The concept model `input/snake_oil.pyoil` is a very rough draft and only an artifact for discussion and one more example (G-IMPORT.CONCEPT); the focus is the core language. The rows below are the subgoals of G-IMPORT. Decision of maldun (2026-12-21): the work is split into **subgoals, one per example**, and the living prototype is built up from them, round by round. An example is a set of model files with the result a person expects; once tried and accepted it becomes an accepted case. The parent goal G-IMPORT freezes the shared requirements (FR-14, FR-19, NFR-8); each subgoal adds what its example needs. The examples below are **proposals** for maldun to correct.

| Candidate goal | Example (what users get, outcome) | Likely in scope | Why this cut (what it lets us check early) |
|---|---|---|---|
| G-IMPORT.PAIR (first) | `engine.pyoil` and `car.pyoil` in one folder: the car has an engine of the imported type. Translated, the pair gives a correct result that the reference tooling accepts together; a missing file, a wrong name and a cycle are each reported with file, line and reason | FR-14, FR-17 (same folder), FR-19, NFR-8 | The central risk: files that depend on each other pass the reference tooling in a stable order. Thin and end to end |
| G-IMPORT.HIDING | The engine module with a requirement and an action, only the engine public: the car cannot name them, they still show in checks and traces | FR-15 | Own risk: what hidden means for each kind of element; maldun's decision on traces (OQ-11) is tested here |
| G-IMPORT.PACKAGES | A `parts/` folder with a front-page file and a `piston` file below it, used by a model outside the folder; search folders named by the user | FR-16, FR-17 (search folders), NFR-9 | Folder and path rules, and the safety rule against reading outside the named places |
| G-IMPORT.CONCEPT | maldun's own `input/snake_oil.pyoil` split into several files that belong together | FR-14, FR-15, FR-16, FR-18 (combined result), STAB-1 | A real model, not a toy: shows whether the rules are enough for the use that started this |
| G-IMPORT.OMG | One public OMG example written as several files, compared with the original | FR-14, FR-16, FR-18 | Independent external reference, as G-MVP.CORE did |
| G-SNAKELIB (later, own goal) | A programmer finds a module by function and maturity and imports it | FR-20 | Needs the import to be stable first; separate product part (database, trust rating) |
Split check: G-IMPORT.PAIR first, because it needs nothing but the core. Each subgoal can be tried by a person and builds on the one before. Shared requirements frozen at G-IMPORT (FR-14, FR-19, NFR-8) are agreed by all subgoals in Plan.

## 3. Top-level requirements

### 3.1 Functional requirements
- FR-14: The system shall let a model use definitions that are written in another model file of the same project.
  - Outcome: Given a file `engine` that defines an engine and a file `car` that has a car with an engine of that type, when the programmer translates `car`, then the result shows the car using the engine of `engine` (the origin is visible), the reference tooling accepts the files together, and changing the engine file changes what the car refers to.
- FR-15: The system shall let a module decide what other models may use, and an importing model shall see only what the module marks public; a module's requirements and actions stay hidden unless published, but still belong to the module and to every check and report of the whole model set.
  - Outcome: Given an engine module with a requirement and an action, neither marked public, when a car model tries to name that requirement, then the user is told it is not public (naming module, name and line); and when the whole set is checked, the engine's requirement is still checked, still listed, and still appears in the traces of the importing model (hidden means not nameable, not absent).
- FR-16: The system shall let folders hold models, so that a folder with a front-page file is a package that contains the files below it.
  - Outcome: Given a folder `parts` with a front-page file and a file `piston` below it, when another model uses something from `parts.piston`, then the result shows the folder as an enclosing level of the piston's contents, and a folder without a front-page file cannot be imported from.
- FR-17: The system shall look for imported models only in places the project names (its own folder, and further folders the user names), and nowhere else.
  - Outcome: Given a model that imports a file which lies outside all named places, when translated, then the user is told it was not found there, and the file has not been read.
- FR-18: The system shall give, for a set of model files, one result per file by default and one combined result when the user asks for it.
  - Outcome: Given the engine/car pair, when translated by default, then each file has its own result and the car's result only names the engine; when translated with the combined option, then one result holds both, and the reference tooling accepts either form.
- FR-19: The system shall report a problem with an import (file not found, name not in the module, name not public, a cycle between files, a file name that cannot be used as a module name) by stopping with a message that names the file, line and reason, and the chain of files that led to it; nothing is written for the set. (Extends FR-13.)
  - Outcome: Given a car that imports the engine, which imports a missing file, when translated, then the user sees the engine file and line that is wrong and that the car asked for it, and no result file exists for either.
- FR-20 (later, not scoped here): The system shall let people find verified modules in a library by what they do and how mature and trusted they are, and import them like project modules.
  - Outcome: Given a library with two engine modules of different maturity, when a programmer searches for "engine", then both are listed with their ratings, and an import of the chosen one works like FR-14.

### 3.2 Non-functional requirements
- NFR-8 (Reproducibility, extends NFR-2): The result for a model set does not depend on where the project folder lies, on the machine, or on the order in which files were opened.
  - Outcome: Given one project copied to two machines and to two different folders, when translated, then all results are identical.
- NFR-9 (Safety): A model cannot make the system read files it was not meant to read, and a model from outside the named places is never imported.
  - Outcome: Given a model whose import names a path outside the named places (including by a link or a relative step upwards), when translated, then nothing outside is read and the user is told so.

- NFR-10 (Modularity): Each component of the core is described so completely, and every interface between components so completely defined, that a component can be taken out of the project and worked on, checked and replaced on its own. (Draft item from the goal G-CONCEPT.SPLIT; maldun, 2026-12-21; long-run aim: SnakeOIL one day replaces the current way of working with skills, which is not a requirement here.)
  - Outcome: Given one component of the core, when a person copies only its description and the definitions of its interfaces (with stand-ins for its neighbours) to an empty place, then they can read what it must do, run its checks there, and see them pass, without opening anything else of the project; and when an interface is changed, the places that must change with it are named.

- NFR-11 (Productivity, draft, maldun 2026-12-21): A system described in SnakeOIL is built with less development time than the same system built the current way of working (with skills), and does the same.
  - Outcome: Given one chosen example system, when it is built once the current way and once from its SnakeOIL description, each with the same acceptance checks written beforehand, then both programs pass the same checks and the SnakeOIL way took less development time, the time of writing the description included. If so, the aim of replacing the current way of working has succeeded for this example. First example: a fresh game, Tetris (maldun, 2026-12-21; the snake game was considered and dropped, because its model already exists and would not be a fresh build for both ways); more examples may follow for a firmer proof, by the same procedure.

### 3.3 Stability criteria
- STAB-1: A model set ten times larger than the largest project we have still translates and checks with the same results, and a project moved to another folder or machine gives identical results.
  - Outcome: Given a generated set of many files in several folders, when translated on two machines, then it finishes without a noticeable wait for one edited file (hard bound in the high-level spec) and the results are identical.

### 3.4 Given constraints
| Constraint | Source | Why it cannot be changed |
|---|---|---|
| Behaves like Python imports where possible (names, packages, failure) | maldun, interview 2026-12-21; `input/Concept.md:5-7` (dialect of Python) | Product purpose: programmers use what they know |
| Output stays SysML v2 textual notation that the reference tooling accepts | `top-level-spec.md` 3.3 | Same as before |
| Sources are the project's folders or a trusted library | maldun, interview 2026-12-21 | Keeps the threat low |

### 3.5 Target environment, quality, security and sharing
- Environment and lifetime: as in `top-level-spec.md` 3.4 (developer machines, no server; maintained).
- Quality: functional suitability and security are the characteristics that move (hiding, safe reading); reliability for the failure rule. To be added to `quality.md` by Plan.
- Security: material read by the system now includes other model files; they must be inside named places (NFR-9). New entries for `threat-model.md` in Plan (path escape, links, very large or deeply nested sets, THR-002 size limit still open).
- Sharing, license, maintained/frozen, path to product: unchanged.
- Scale and decomposition: touches reader, translator, command line and reference check; confirm in Plan whether it stays inside the existing nodes.

## 4. Context view
The system stays one part. New flows: model file set in (several files from the project's named places), result files out. The library of verified modules is a possible external system for FR-20 only. No change to `architecture.sysml` until the TLS is merged.

## 5. Acceptance scenarios (end to end)
- AC-3: A programmer writes `engine.pyoil` (an engine with a requirement and an action, only the engine itself public) and `car.pyoil` (a car with a motor of that type). They translate `car`; they get a result for the car that names the engine's origin, a result for the engine, and the reference tooling accepts both together. The engine's requirement is listed in the report of the set, though the car cannot name it.
- AC-4: The same project with `engine.pyoil` importing `car.pyoil` back (a cycle) is translated; the programmer sees both files and the line of each import, is told it is a cycle, and no result file is written.
- AC-5: A programmer moves the project to another folder and machine and translates again; the results are identical.

## 6. Risks and open questions
| Risk / question | Impact | Mitigation / owner |
|---|---|---|
| R-14: The reference tooling checks files only one at a time today and in a fixed order; files that depend on each other fail (spike) | High: FR-14, FR-18 | Plan: new check mode, files in dependency order; measured in the spike |
| R-15: A rule of "everything importable" is large (requirements, actions, state machines each have their own hiding) | Medium | Thin first goal; fallback to whole modules with hidden contents (maldun's decision) |
| OQ-7 | Does "from m import *" and a renamed import (`as`) belong to the first goal? | Low | Plan; default: only named imports in G-IMPORT.PAIR |
| OQ-8 | Names of the same module imported twice by different paths (a "diamond"): must be one thing | Medium | Plan; Python rule: the module counts once |
| OQ-9 | Cycles between files | Medium | RESOLVED 2026-12-21 by maldun: option A, any cycle is an error naming the files (FR-19). Allowing cycles is a possible later goal. |
| OQ-10 | Interplay with the reverse translation (G-REVERSE, amendment A-55): SysML result files must give back the files | Medium | Plan of G-REVERSE; keep one result per file as default |
| OQ-11 | What "hidden" means for a requirement the importer must satisfy or trace | Medium | RESOLVED 2026-12-21 by maldun: hidden requirements still count in the importer's traces (FR-15). Open for Plan: how a trace shows a requirement the importer cannot name |

### Prototype decisions
| Item | Decision | Report or reason |
|---|---|---|
| Behaviour of the reference tooling for dependent files (R-14) | not needed | Answered by a throwaway spike 2026-12-21, `ideas/cross-file-imports-notes.md` (feasibility only) |
| Imports, hiding, folders (FR-14 to FR-19) | accepted | maldun 2026-12-21: one living prototype for G-IMPORT, built up round by round from the subgoals' examples (round per example, in the order of the table in section 2); every example tried and accepted becomes an accepted case. Not started: it needs the approved TLS and a `run.md` filled by a person (no report yet; path `prototype/rounds/<nn>/prototype-report.md`) |

## 7. Notes for Phase 2 (technology, not part of the outcomes)
- The path variable and the folder front-page file `__init__.pyoil` are maldun's wish; the exact names and the flag for the combined result are decided in Plan.
- Spike facts: the pilot keeps earlier files in one session, imported files must come first, a missing member is rejected, cycles pass inside a single text. The Java checker needs no change; `refcheck` runs one file per session today.
- A module name must be a valid Python name; `my-engine.pyoil` cannot be imported (message FR-19).
- Library features from `snakeoil.lib` keep working as they do (REQ-SYN-030 to 033); `public_import` and `@private`/`@public` are the existing forms of visibility (REQ-SYN-033).

## 8. References
- `specs/snakeoil/ideas/cross-file-imports-notes.md`, `specs/snakeoil/top-level-spec.md`, `specs/snakeoil/threat-model.md`, `input/snake_oil.pyoil` (SnakeLib), `src/snakeoil/reader/packages.py`
