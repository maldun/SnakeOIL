# Top-Level Specification: SnakeOIL

**Status:** Approved (2026-11-16, Stefan Reiterer)
**Owner:** Stefan Reiterer   **Date:** 2026-11-16
**Project / deliverable:** SnakeOIL (Snake Outcome and Intent Language), an agent-friendly modeling language: a Python dialect that translates into SysML v2. Source of ideas: `input/Concept.md`.

## 1. Context and goal
Python programmers should be able to write system models (architecture, requirements, behavior) in a language they already know, using their usual editors and style checkers, and get a standard SysML v2 model out of it. The model is written precisely enough that a coding agent can implement the program from it, and as much of the model as possible is checked formally before any code is written. Today SysML v2 is hard to reach for programmers, and models are rarely precise enough for an agent to work from.

## 2. Scope
### In scope
All items of section 3, also those for later iterations. The current iteration is decided by its goal in Plan.
### Out of scope (non-goals)
- Formal proof of the final program's correctness (concept: "out of scope yet").
- Full coverage of every SysML v2 construct in the first iterations.
- Graphical editing of models (only the third demo sketches models graphically, as a product of its own).
### Known shortcuts (prototype)
- Round 01 of the living prototype is paper only; the SysML snippets in it are unverified.
### Candidate goals (increments) and proposed first split
| Candidate goal | What users get (outcome) | Likely in scope | Why this cut (what it lets us check early) |
|---|---|---|---|
| G-MVP.CORE: compile an OMG example | A programmer takes the public OMG Flashlight example (chosen by the owner 2026-11-16), writes it in the language, and gets SysML v2 text accepted by the reference tooling | FR-1, FR-2, FR-3, FR-4, FR-10, FR-13 (only the constructs that example needs) | Checks the central risk, the syntax mapping, against an official example before anything else |
| G-MVP.SNAKE: snake prototype | The snake game model (structure, requirement, states, guards) translates to valid SysML v2 | FR-3, FR-4, FR-5, FR-11 (game, model only) | Own subgoal: exercises behavior (states, guards) that the OMG example may not need; no implementation by an agent yet |
| G-CHECK: formal checks | Contradicting requirements and unreachable or unsafe behavior are reported before coding | FR-6, FR-7, FR-28, NFR-14 | Needs a stable core language; separate risk (formal methods) |
| G-SNAKE: agent-ready demo | The game is implemented by an agent from the model alone | FR-9, FR-11 (game), FR-12 | Proves the model is complete enough; first end-to-end check |
| G-SELF: the compiler as demo | The compiler's own model exists and the compiler is rebuilt from it | FR-11 (compiler) | Hardest completeness test, after the language is stable |
| G-SKETCH: graphical app | Models can be sketched graphically and saved as models | FR-11 (graphical app) | Independent product; different supervision and environment |
| G-REVERSE: reverse translation | SysML v2 text turns back into the language | FR-8 | Explicitly later per owner |
| G-IMPORT (subgoals below): models use other models | A programmer splits a model into files and uses definitions of one in another, with Python's rules; one checkable model set | FR-14 to FR-19, NFR-8, NFR-9, STAB-1 | One subgoal per example; goal record `goals/G-IMPORT/goal.md`, draft items merged 2026-12-22 |
| G-IMPORT.PAIR (first) | `engine.pyoil` and `car.pyoil` in one folder: the car has an engine of the imported type. Translated, the pair gives a correct result that the reference tooling accepts together; a missing file, a wrong name and a cycle are each reported with file, line and reason | FR-14, FR-17 (same folder), FR-19, NFR-8 | The central risk: files that depend on each other pass the reference tooling in a stable order. Thin and end to end |
| G-IMPORT.HIDING | The engine module with a private requirement and a private action: the car cannot name them, they still show in checks and traces | FR-15 | Own risk: what hidden means for each kind of element; maldun's decision on traces (OQ-11) is tested here |
| G-IMPORT.PACKAGES | A `parts/` folder with a front-page file and a `piston` file below it, used by a model outside the folder; search folders named by the user | FR-16, FR-17 (search folders), NFR-9 | Folder and path rules, and the safety rule against reading outside the named places |
| G-IMPORT.CONCEPT | maldun's own `input/snake_oil.pyoil` split into several files that belong together | FR-14, FR-15, FR-16, FR-18 (combined result), STAB-1 | A real model, not a toy: shows whether the rules are enough for the use that started this |
| G-IMPORT.OMG | One public OMG example written as several files, compared with the original | FR-14, FR-16, FR-18 | Independent external reference, as G-MVP.CORE did |
| G-IMPORT.PROMISE (last) | A model uses a definition of another module by its promise and sees whether that promise was checked | FR-22, FR-14 | Needs marked code with a promise (FR-21) and the import itself |
| G-SNAKELIB (later, own goal) | A programmer finds a module by function and maturity and imports it | FR-20 | Needs the import to be stable first; separate product part (database, trust rating) |
| G-CONCEPT: the core in its own language (subgoals TL, SPLIT, PROOF) | The top-level spec and architecture of the core are mirrored in `snake_oil_core.pyoil`; the core can be split into modules; a fresh game (Tetris) built both ways shows whether SnakeOIL needs less development time | NFR-10, NFR-11 (and the items mirrored) | Measurable targets chosen by maldun; goal records in `goals/G-CONCEPT*/` |
| G-BEHAVIOR: a model says what happens (subgoals EFFECT, EVENT, LIST, UNSAFE, RUNS, SELF, MINISIM) | Events, time and changes of the data are stated so that nothing is left to guess unless marked as open; developed on a pomodoro app, tried on an app and a simulation written by maldun | FR-1 to FR-5, FR-9, FR-13, FR-21 | Goes first, in parallel with G-IMPORT (maldun, 2026-12-22); G-SNAKE and G-IMPORT.PROMISE need it; goal records in `goals/G-BEHAVIOR*/` |
| G-OVERLAY: Python builds the model, the core translates it (subgoals BUILD, RULES, PLAIN, PROMISE) | A programmer uses Python to build a model, also from data files, and gets a plain model that people can read and that the core translates without running anything | FR-23 to FR-27, NFR-13 | Keeps the core strict, so that translating back stays possible; goal records in `goals/G-OVERLAY*/` |
G-MVP is split by the owner into the two subgoals above (shared requirements FR-1, FR-2, FR-4 are frozen at G-MVP and agreed by both subgoals in Plan). Owner's decision 2026-11-16: the first prototype only needs to compile one OMG example; the full expression and function language follows in later goals.

## 3. Top-level requirements

### 3.1 Functional requirements
- FR-1: The system shall let people write models in a language that stays as close to Python as possible, so that standard Python editors and style checkers work on it.
  - Outcome: Given a model file, when a Python programmer opens it in an ordinary Python editor and runs the usual style check, then the file is highlighted and checked like Python code and any deviation from Python is limited to documented exceptions.
- FR-2: The system shall translate a model written in the language into SysML v2 textual notation with the same meaning. A rule takes the values it has at the moment its requirement is declared. A kind of data that has a counterpart in SysML v2 belongs to the language itself and is translated into that counterpart. Any other kind of data is first turned into such forms by the overlay (FR-24), by a transformation of its own.
  - Outcome: Given a valid model, when it is translated, then the result is accepted by the official SysML v2 reference tooling and a SysML-literate reviewer confirms it expresses the same structure, requirements and behavior. Given a limit of 80 that a rule uses, and a later line of the model that changes the limit to 90, when the model is processed, then the rule in the result says 80. Given a model with a fixed choice of values, when it is translated, then the result holds a fixed choice with the same values. Given a model that uses a kind of data without a counterpart in SysML v2, when the language itself translates it, then the user is told, with file and line, that the overlay has to turn it into one first, and nothing is written.
- FR-3: The system shall let people state the architecture of a system (parts, their attributes, ports and connections).
  - Outcome: Given a described system (e.g. a game with board, snake and input), when the model is translated, then every part and connection appears in the SysML result.
- FR-4: The system shall let people state functional and non-functional requirements with a formal statement, and allow explanatory prose that is clearly marked as not verifiable.
  - Outcome: Given a requirement with formal and prose parts, when the model is translated, then the formal part appears as a checkable constraint, the prose appears as documentation, and the user is warned that the prose is not verified.
- FR-5: The system shall let people state behavior of the system, including states and transitions and the executable kind of behavior expressible in SysML v2 (e.g. repetition).
  - Outcome: Given a described behavior (idle, running, over; restart on key), when translated, then states, transitions and the repetition appear in the SysML result.
- FR-6: The system shall check requirements of a model against each other for consistency.
  - Outcome: Given two contradicting formal requirements, when the check runs, then the contradiction is reported naming both requirements; given consistent ones, no contradiction is reported.
- FR-7: The system shall check state-based behavior for properties people state (e.g. a state is always left again).
  - Outcome: Given a behavior with a trap state, when the check runs, then the problem is reported with an example path.
- FR-8: The system shall translate SysML v2 textual models back into the language (later).
  - Outcome: Given a SysML v2 model from the official examples, when translated back and forth, then the result is semantically equal to the original.
- FR-9: The system shall produce a model complete enough that a coding agent can implement the program from it without further questions.
  - Outcome: Given the model of the demo game and no other description, when a coding agent implements it, then the product passes the acceptance scenarios of the game.
- FR-10: The system shall be checked against the official public SysML v2 example models for syntax correctness.
  - Outcome: Given the public example set, when each is expressed in the language and translated, then the share accepted by the reference tooling is reported per example; the accepted share required for a goal is stated in that goal.
- FR-11: The project shall ship three demonstrators: a snake game, the compiler itself, and a graphical application for sketching SysML v2 models.
  - Outcome: Each demonstrator has a model in the language, and the model translates and is checked.
- FR-12: Each demonstrator shall be implementable in three different programming languages (Python, C, Rust) by a coding agent, from the same model, and all three implementations fulfill the same specification.
  - Outcome: Given the same acceptance tests, when each of the three implementations is run, then all pass; a failing one points to a gap in the model.
- FR-13: The system shall report problems in a model with a message that names the place in the model and what is wrong.
  - Outcome: Given a model with a part that uses an undefined type, when translated, then the user sees the file, line and the name of the undefined type, and no SysML output is presented as valid.
- FR-14: The system shall let a model use definitions that are written in another model file of the same project.
  - Outcome: Given a file `engine` that defines an engine and a file `car` that has a car with an engine of that type, when the programmer translates `car`, then the result shows the car using the engine of `engine` (the origin is visible), the reference tooling accepts the files together, and changing the engine file changes what the car refers to.
- FR-15: The system shall let another model use what a module defines, and what stands inside a class through the name of that class, except what is private. What is private still belongs to the module and to every check and report of the whole model set.
  - Outcome: Given an engine module with a valve inside the engine, a private requirement and a private action, when a car model names the valve through the engine, then the result shows where it comes from; when it tries to name that requirement, then the user is told it is private (naming module, name and line); and when the whole set is checked, the engine's requirement is still checked, still listed, and still appears in the traces of the importing model (hidden means not nameable, not absent).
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
- FR-21: The system shall accept code it cannot check only where it is marked as such and states its promise: what it may change and what holds afterwards.
  - Outcome: Given a model with a marked piece of code that lacks either half of the promise, when translated, then the user is told which half is missing, with file and line, and no result is written; given the full promise, then the model is accepted and the promise is listed as not proven.
- FR-22: The system shall let a model rely on the promise of an imported definition without looking inside it, and shall show for each promise whether it was checked here, checked earlier in its own module, or only stated.
  - Outcome: Given a module whose countdown was verified and whose save step is only promised, when another model uses both, then its rules are checked against the two promises, the report shows the countdown as checked earlier and the save step as only stated, and after any change to the module the countdown no longer counts as checked until it is verified again.
- FR-23: The system shall let a model import a module as a whole, under its own name or a name the model chooses, and use everything it may import from that module through that name, with the same meaning as when the single name is imported.
  - Outcome: Given one model written with names imported singly, and the same model written with the language's own building blocks and another model file's definitions reached through a module name (`so.Part`, `e.Engine`), when both are translated, then the results are identical; and given a name the module does not have or does not publish, then the user is told the module, the name, the file and the line, and no result is written.
- FR-24: The system shall turn a model that uses Python features into a plain model that people can read, and shall translate exactly that plain model. Every plain model can also be run as ordinary Python without an error.
  - Outcome: Given a car model that reaches the engine through a module name, when it is processed, then a plain model appears beside it that names the engine directly; and when only the plain models are handed to someone else and translated there, then the result is the same. Given any plain model the system accepts, written by hand or by the overlay, when it is run with Python, then it ends without an error.
- FR-25: The system shall let a model build its definitions by running Python code, also from data files of the project.
  - Outcome: Given a data file with three sensors (name, unit, limit) and a model that builds one part and one requirement for each, when it is processed, then the plain model holds three parts and three requirements with the numbers of the data file, and the reference tooling accepts the result; and given a fourth sensor in the data file, then processing again adds it without a change to the model.
- FR-26: The system shall let the behavior of a model use a function of a Python module only together with its promise (FR-21), and shall keep that promise in the plain model.
  - Outcome: Given a step that uses a square root from a Python module, when no promise is stated for it, then the user is told the function, the file and the line, and nothing is written; given the promise, then the result shows the function with its promise, listed as not proven.
- FR-27: The system shall translate a plain model without running anything in it, and shall refuse whatever has no place in the result.
  - Outcome: Given a plain model with an import of a Python module or a loop that builds parts, when it is translated, then the user is told file, line and that this needs the overlay, no result is written, and nothing of the model has run.
- FR-28: The system shall let people state what a calculation guarantees, and shall show for each such claim whether it was proved by a proof that a machine has checked.
  - Outcome: Given a method for the square root with the claim that its error shrinks with every step, when the model is checked together with a valid proof, then the claim is shown as proved, with everything that was assumed; given the same claim marked as proved but without a valid proof, then the run stops with a message that names the claim and the reason; and given a claim that only refers to a publication, then it is shown as stated, not as proved.

### 3.2 Non-functional requirements
- NFR-1 (Usability): A programmer who knows Python and has never written SysML can write a small model.
  - Outcome: A Python programmer from the project group, using only the documentation and examples, writes the model of a small system and gets valid SysML without asking anyone.
- NFR-2 (Reproducibility): Translating the same model twice gives identical results. Processing the same model with the same data and seed gives the same plain model, unless it read the clock or used chance that no seed repeats, which the plain model says; on request time and chance are refused.
  - Outcome: Given one model, when translated twice, on two machines, then the SysML outputs are identical; given a model that uses chance, when it is processed again with the seed its plain model names, then the two plain models are identical; given a model that read the clock or used chance that no seed repeats, then its plain model says so; and given the request to refuse time and chance, when a model uses them, then the user is told what and where and no plain model is written.
- NFR-3 (Robustness): Invalid or unsupported input never produces output that looks valid.
  - Outcome: Given a model that uses an unsupported construct, when translated, then the user is told it is unsupported and no partial result is mistaken for a complete one.
- NFR-4 (Performance): Translation of a typical model feels instant while the author works.
  - Outcome: The author can translate after every edit without waiting noticeably; the hard bound is set in the high-level spec.
- NFR-5 (Interoperability): The results can be used by any tool that understands SysML v2 textual notation.
  - Outcome: Given the translated model, when opened in the reference tooling, then it loads.
- NFR-6 (Maintainability and agent-friendliness): The language and error messages are regular enough that a coding agent writes models correctly after reading the documentation.
  - Outcome: Given the documentation only, a coding agent writes the demo game's model and it translates without human edits (measured over several attempts; rate set in Plan).
- NFR-7 (Data handling): No model content leaves the machine.
  - Outcome: The system works without any network connection once installed.
- NFR-8 (Reproducibility, extends NFR-2): The result for a model set does not depend on where the project folder lies, on the machine, or on the order in which files were opened.
  - Outcome: Given one project copied to two machines and to two different folders, when translated, then all results are identical.
- NFR-9 (Safety): A model cannot make the system read files it was not meant to read, and a model from outside the named places is never imported.
  - Outcome: Given a model whose import names a path outside the named places (including by a link or a relative step upwards), when translated, then nothing outside is read and the user is told so.

- NFR-10 (Modularity): Each component of the core is described so completely, and every interface between components so completely defined, that a component can be taken out of the project and worked on, checked and replaced on its own. (Draft item from the goal G-CONCEPT.SPLIT; maldun, 2026-12-21; long-run aim: SnakeOIL one day replaces the current way of working with skills, which is not a requirement here.)
  - Outcome: Given one component of the core, when a person copies only its description and the definitions of its interfaces (with stand-ins for its neighbours) to an empty place, then they can read what it must do, run its checks there, and see them pass, without opening anything else of the project; and when an interface is changed, the places that must change with it are named.

- NFR-11 (Productivity, draft, maldun 2026-12-21): A system described in SnakeOIL is built with less development time than the same system built the current way of working (with skills), and does the same.
  - Outcome: Given one chosen example system, when it is built once the current way and once from its SnakeOIL description, each with the same acceptance checks written beforehand, then both programs pass the same checks and the SnakeOIL way took less development time, the time of writing the description included. If so, the aim of replacing the current way of working has succeeded for this example. First example: a fresh game, Tetris (maldun, 2026-12-21; the snake game was considered and dropped, because its model already exists and would not be a fresh build for both ways); more examples may follow for a firmer proof, by the same procedure.

- NFR-13 (Safety, reproducibility): Python code of a model runs only by the rules 1 to 3, 5 and 6 in section 3 of `tls-addendum-overlay.md`; rule 4 (time and chance) is part of NFR-2.
  - Outcome: Given a model whose code tries to read a file outside the project, to delete a file, or to reach the network, when it is processed, then the user is told what was tried and where, no plain model is written, and nothing outside has changed.

- NFR-14 (Safety): Checking a proof cannot read or change anything that was not given for the check, and a proof cannot change the claim it is meant to prove or the judgement about it.
  - Outcome: Given a proof that tries to read a file of the user, to reach the network, or to replace the claim by an easier one, when it is checked, then the claim is not shown as proved, the user is told so, and nothing outside the check has changed.

### 3.3 Given constraints
| Constraint | Source | Why it cannot be changed |
|---|---|---|
| The language is a dialect of Python | Project owner, `input/Concept.md:5-7` | It is the product's purpose |
| Output is SysML v2 textual notation | Project owner, `input/Concept.md:5`, OMG SysML v2 standard | Standard format of the target |
| The product is licensed MPL-2.0 | Project owner (2026-12-15; before LGPL-3.0-or-later, before that GPL v3), `LICENSE` | License of the repository |
| Demonstrators are implemented in Python, C and Rust | Project owner, `input/Concept.md:32-35` | Proof that the method is language independent |
| Public OMG example models are the syntax test corpus | Project owner, `input/Concept.md:27` | Independent external reference |
| Behaves like Python imports where possible (names, packages, failure) | maldun, interview 2026-12-21; `input/Concept.md:5-7` (dialect of Python) | Product purpose: programmers use what they know |
| Output stays SysML v2 textual notation that the reference tooling accepts | `top-level-spec.md` 3.3 | Same as before |
| Sources are the project's folders or a trusted library | maldun, interview 2026-12-21 | Keeps the threat low |

### 3.4 Target environment and lifetime
Used by Python programmers and coding agents on developer machines (Linux in this project); no server. Maintained as an open source project. No running deployment of the current version exists (nothing built yet); a command-line install on the developer machine is cheap, so Plan sets it up as an early task. Validation runs on the owner's machine.

### 3.5 Quality, security and sharing (Explore decisions)
- Quality model: ISO/IEC 25010:2023; context of use and characteristics to be walked in `quality.md` (draft pending the gate).
- Security: untrusted material agents read: model files, OMG example files, web content (treated as data); no credentials, no external effects; approval by the owner.
- Security (imports, 2026-12-22): the system also reads other model files named by an import; they must lie inside places the project names (NFR-9); sources are the project's own folders or a trusted library, not downloaded models; new entries for `threat-model.md` are made in Plan (path escape, links, large or deeply nested sets; THR-002 size limit still open).
- Sharing: public open source, MPL-2.0 (changed 2026-12-15 by maldun); AI use is disclosed in the repository; license of the OMG example models must be checked before copying them in (OQ-1).
- Maintained or frozen: maintained (runbook later).
- Path to product: undecided; shortcuts register to be started in Plan.
- Scale and first split: decomposed (decomposition) once the high-level spec exists; first cuts suggested by the pipeline stages (read model, translate, check) and by the demonstrators.

### 3.6 Stability criteria
- STAB-1: A model set ten times larger than the largest project we have still translates and checks with the same results, and a project moved to another folder or machine gives identical results.
  - Outcome: Given a generated set of many files in several folders, when translated on two machines, then it finishes without a noticeable wait for one edited file (hard bound in the high-level spec) and the results are identical.

## 4. Context view and overall architecture (technology independent)
### 4.1 Overview
The system takes a model from an author (programmer or agent), returns messages about problems, and delivers a SysML v2 model to a coding agent and to the official reference tooling, which answers with a check result.
### 4.2 SysML context model
See `architecture.sysml` (system as one part, author, coding agent, reference validator, flows, FR-1..FR-3 with `satisfy`; the rest follows in Plan).
### 4.3 Overall architecture
> In the long run an architecture written in `.pyoil` supersedes this one, as proof of concept (maldun, 2026-12-22). Until then this section and the package `SnakeOILOverall` in `architecture.sysml` are the source. First form in the language: `ideas/overall_architecture.pyoil`.

No technology here: the picture stays the same if everything is built differently.

| Part | Responsibility | Gets | Gives | State |
|---|---|---|---|---|
| Vocabulary | The words a model is written with | – | words | exists (`vocabulary.py`, `lib/`) |
| Model finding | Finds the files that belong to a model, puts them in order and knows what each one offers to others | model files, plain models | the set of files, problems | new (first form in prototype round 04, `model_set.py`) |
| Overlay | Turns a model that uses Python into a plain model; the only part that runs code of a model | words, set of files, data files, the Core's verdict on its draft | plain models, problems | new (first form in prototype round 05, `overlay/`) |
| Core | Turns plain models into the result; never runs anything and refuses what has no place in the result | words, set of plain models, drafts of the Overlay to check | result, problems | exists as `reader/` and `writer/`, becomes strict |
| Messages | Tells the author what is wrong and where | problems of the three parts above | messages | exists (`diagnostics.py`) |
| Reference check | Asks the official tool whether it accepts a result | result | verdict | exists (`refcheck/`), learns to check files together |
| Model checking | Finds out which claims of a model hold, and says what each answer rests on; changes neither the model nor the result | the understood model, evidence (a proof) | findings for each claim, problems | new (first form in `prototype/iteration/`) |

```text
author ── model ──> Model finding ── files ──> Overlay <── data files ── author
                      ^      |                    |
                      └──────┼── plain models ────┘
                             └── plain set ──> Core ── result ──> coding agent, Reference check
Vocabulary ── words ──> Overlay, Core          Model finding, Overlay, Core ── problems ──> Messages ──> author

Core ── understood model ──> Model checking <── evidence ── author (written by anyone, never trusted)
Model checking <── claims and evidence, judgements ──> Prover (outside of SnakeOIL)
Model checking ── findings ──> author          Model checking ── problems ──> Messages
```

A model that is already plain goes from Model finding straight to the Core.

Model checking gets the understood model from the Core and does not read the model a second time, so that what is proved is what is translated. The prover and whoever writes a proof are outside.

The Overlay writes no plain model that the Core would refuse: it shows the Core a draft first, and turns a refusal into a message about the author's own line.

**Untrusted input enters at** Overlay (runs the model's code, reads data files; held by the rules of NFR-13), Model finding (opens the files a model names, NFR-9), Core (takes in the text of plain models, runs nothing), and Model checking (evidence is foreign code, NFR-14).

**Later parts,** drawn when their goal starts: Way back (FR-8, SysML to a plain model); with it the first level would have more than 7 parts, so the cut is looked at again then. Which part answers for FR-22 is decided with G-IMPORT.PROMISE. The library of modules (FR-20) and the sketching application (FR-11) are products of their own.

**Which part answers for what**

| Part | Requirements |
|---|---|
| Vocabulary | FR-1, FR-3, FR-4, FR-5 (what can be written) |
| Model finding | FR-14, FR-15, FR-16, FR-17, FR-19, NFR-8, NFR-9 |
| Overlay | FR-23, FR-24, FR-25, FR-26, NFR-13 |
| Core | FR-2, FR-18, FR-21, FR-27, NFR-2, NFR-5 |
| Messages | FR-13 |
| Reference check | FR-10 |
| Model checking | FR-28, NFR-14; FR-6 and FR-7 when their goals start |
| The whole system | FR-9, FR-11, FR-12, NFR-1, NFR-3, NFR-4, NFR-6, NFR-7, NFR-10, NFR-11, STAB-1 |

Where two parts work on one item, the one named here answers for it. FR-24: the Overlay writes the plain model, the Core translates it. FR-26: the Overlay finds a missing promise, the Core keeps the promise in the result.

Decided cuts (maldun, 2026-12-22): reading and writing together in one Core; Model finding as a part of its own. Alternatives, open questions with their defaults and what is left to the high-level spec: `tls-addendum-overall-architecture.md`, sections 3 and 4.

### 4.4 Integration with the existing system
The package `SnakeOILArchitecture` in `architecture.sysml` is the detailed node tree of version 0.1.0 (N-1 to N-6), made before this section. Plan refines the overall architecture into it: reader (N-2) and writer (N-3) come under Core; Model finding, Overlay and Model checking are new.

## 5. Acceptance scenarios (end to end)
- AC-1: A Python programmer writes the model of the snake game: board, snake, a key input, a requirement "the game ends on hitting a wall" with a formal condition and a prose hint, and three states (idle, running, over). They translate it; they get SysML v2 text with all of these, a warning that the prose hint is unverified, and the reference tooling accepts it.
- AC-2: The same model with the requirement's condition referring to an undefined part is translated; the programmer sees the line and the name of the undefined part and gets no SysML output.
- AC-3: A programmer writes `engine.pyoil` (an engine with a private requirement and a private action) and `car.pyoil` (a car with a motor of that type). They translate `car`; they get a result for the car that names the engine's origin, a result for the engine, and the reference tooling accepts both together. The engine's requirement is listed in the report of the set, though the car cannot name it.
- AC-4: The same project with `engine.pyoil` importing `car.pyoil` back (a cycle) is translated; the programmer sees both files and the line of each import, is told it is a cycle, and no result file is written.
- AC-5: A programmer moves the project to another folder and machine and translates again; the results are identical.
- AC-6: A programmer describes the square root by Newton's method with its claims and puts the proofs beside it. They check the model and see each claim as proved, what was assumed, and that this holds for exact numbers. They change the formula and check again: the run stops and names the claims whose proof no longer fits.

## 6. Risks and open questions
| Risk / question | Impact | Mitigation / owner |
|---|---|---|
| R-1: Behavior and formal constraints may not fit valid Python syntax without losing IDE support | High: central promise (FR-1) | Prototype round 01; spike in Plan; owner decides trade-offs |
| R-2: Reference tooling needs a Java environment | Medium: dependency for validation | Plan: decide dependency and CI |
| OQ-1: License of the OMG example models | Medium: FR-10 | RESOLVED 2026-11-16: examples are EPL-2.0. Owner decision: they are fetched by a download script into an untracked folder, not copied into the repo. RESOLVED: the shipped example is an original model under our license, not a port (research.md) |
| OQ-2: Exact SysML v2 syntax of snippets in round 01 | Low | First spike with reference tooling |
| OQ-3: Form of formal constraints | High: FR-1, FR-4 | RESOLVED 2026-11-16 by owner: constraints are written as ordinary function definitions; a lambda is the shorthand for one-liners. Strings are not used. Details and limits of the allowed subset are settled in Plan |
| OQ-4: Which SysML v2 constructs belong to the core set of G-MVP? | Medium | Decide in Plan step 0 (goal) |
| OQ-5: Required accepted share of OMG examples for G-MVP | Medium | Decide in Plan step 0 |
| OQ-6: Scope of "executable behavior" | Medium: FR-5 | RESOLVED 2026-11-16 by owner: expressions and functions as well as loops are in scope of the language; the first goal restricts itself (see candidate goals). Guards and triggers are functions or lambdas like constraints. State machines are dedicated classes built with inheritance and decorators in the style of the Python standard library's context-manager tools (owner decision 2026-11-16) |
| R-14: The reference tooling checks files only one at a time today and in a fixed order; files that depend on each other fail (spike) | High: FR-14, FR-18 | Plan: new check mode, files in dependency order; measured in the spike |
| R-15: A rule of "everything importable" is large (requirements, actions, state machines each have their own hiding) | Medium | Thin first goal; fallback to whole modules with hidden contents (maldun's decision) |
| OQ-7: Does "from m import *" and a renamed import (`as`) belong to the first goal? | Low | RESOLVED 2026-12-27 by maldun: wanted, but not in the first goal; both come with G-IMPORT.HIDING. Until then an error says "not supported yet" |
| OQ-8: Names of the same module imported twice by different paths (a "diamond"): must be one thing | Medium | Plan; Python rule: the module counts once |
| OQ-9: Cycles between files | Medium | RESOLVED 2026-12-21 by maldun: option A, any cycle is an error naming the files (FR-19). Allowing cycles is a possible later goal. |
| OQ-10: Interplay with the reverse translation (G-REVERSE, amendment A-55): SysML result files must give back the files | Medium | Plan of G-REVERSE; keep one result per file as default |
| OQ-11: What "hidden" means for a requirement the importer must satisfy or trace | Medium | RESOLVED 2026-12-21 by maldun: hidden requirements still count in the importer's traces (FR-15). Open for Plan: how a trace shows a requirement the importer cannot name |
| OQ-12: Which goal builds FR-21 (marked code)? | High | Proposed: G-BEHAVIOR.UNSAFE |
| OQ-13: Who may call a module verified, and what record proves it? | High: FR-22 | Plan of G-IMPORT.PROMISE; the record names the exact content of the module |
| OQ-14: Is a promise that is only stated passed on through a chain of modules? | Medium: FR-22 | Yes, the report shows it through the whole chain |
| OQ-15: Is a promise public although the inside of the definition is hidden (FR-15)? | Medium | Yes: whoever may name a definition sees its promise |
| OQ-16: Which subgoal of G-IMPORT builds FR-23? | Medium | RESOLVED 2026-12-27 by maldun: G-OVERLAY.PLAIN (replaces the decision of 2026-12-22, G-IMPORT.PAIR) |
| OQ-17: Is renaming a single name (`from m import Engine as E`) also wanted? | Low | RESOLVED 2026-12-27 by maldun: with G-IMPORT.HIDING, as OQ-7 |
| R-16: A rule built by running code gives back only its source text, not the finished rule | High: FR-25 | Prototype of G-OVERLAY.BUILD |
| R-17: Python cannot hold Python code to the rules of NFR-13; the operating system has to separate it | High: NFR-13 | Prototype of G-OVERLAY.RULES, Plan |
| OQ-18: Which one does an import mean if a model and the plain model made from it both exist? | Medium: FR-24 | The plain one for the core; it is reported if it is outdated |
| OQ-19: Are plain models kept under version control? | Low | Yes, they are what is reviewed and translated |
| R-18: Models, provers and their libraries only fit together in certain versions; a proof may fail after an update although nothing in the model changed | Medium: FR-28 | The finding names what it was checked with; versions are managed by MIACode |
| R-19: A claim holds for exact numbers and fails on a computer through rounding | High: FR-28 | The finding says so; the claims are also tried with ordinary numbers (OC-5 of NEWTON). A proof about rounding is a goal of its own |
| R-20: Assumptions nobody can meet make every claim provable | High: FR-28, NFR-3 | Checked by itself before any claim counts (OC-4 of NEWTON) |
| R-21: The official tool calls every requirement true, also a wrong one (seen 2026-12-24) | Medium: NFR-3 | Its answer about a requirement is never shown as a finding |
| OQ-20: What is the output called in the result, where `result` already has a meaning? | Low | RESOLVED 2026-12-24 by maldun: the author gives it a name. Open for Plan: how the author marks it, and the message when the name is taken |
| OQ-21: Where does the evidence lie, and how does it name its model? | Medium | Plan |
| R-22: Four forms that G-BEHAVIOR.EFFECT needs have not been tried with the reference tooling: a start value that a subclass may still redefine, a fixed choice with values, one step that calls another, and a step that changes a value of the state machine itself | High: OC-2 of EFFECT | A short prototype round (09) before Plan of EFFECT; a refusal comes back to maldun |
| OQ-22: Which kinds of data without a counterpart (a dictionary, a set, a tuple, a helper that calculates a value) does the overlay turn into which forms? | Medium: FR-2, FR-24 | Proposal of maldun: a helper is worked out and only its value reaches the plain model, guided by its type hints. Owner: G-OVERLAY; lists are G-BEHAVIOR.LIST |
| OQ-23: A step in a state machine may take the machine as `self` (maldun, 2026-12-28). Should guards and entry and exit actions get the same choice, which would make D-10 optional for them too? | Low | Open, not EFFECT |

### Prototype decisions
| Item | Decision | Report or reason |
|---|---|---|
| Syntax mapping (FR-1..FR-5) | accepted | `prototype/rounds/01/prototype-report.md` |
| Original example and expected SysML (FR-1..FR-5) | accepted | `prototype/rounds/02/prototype-report.md` |
| Risk spikes R-2, R-3 (FR-2, FR-10, NFR-5) | accepted | `prototype/rounds/03/prototype-report.md` |
| Demonstrators (FR-11, FR-12) | not needed | later goals, each decides its own prototype |
| Behaviour of the reference tooling for dependent files (R-14) | not needed | Answered by a throwaway spike 2026-12-21, `ideas/cross-file-imports-notes.md` (feasibility only) |
| Imports, hiding, folders (FR-14 to FR-19) | accepted | maldun 2026-12-21: one living prototype for G-IMPORT, built up round by round from the subgoals' examples (round per example, in the order of the table in section 2); every example tried and accepted becomes an accepted case. Report: `prototype/rounds/04/prototype-report.md` |
| Overlay (FR-24 to FR-27, NFR-13) | accepted | maldun 2026-12-22: prototype first, starting with G-OVERLAY.BUILD; each round needs its own authorized `run.md`. Report: `prototype/rounds/05/prototype-report.md` |
| Overlay, rules for running code (NFR-13) | accepted | maldun 2026-12-22: round 06 (G-OVERLAY.RULES), authorized in its `run.md`. Report: `prototype/rounds/06/prototype-report.md` |
| Claims with proofs (FR-28, NFR-14) | accepted | maldun 2026-12-24: round 08 (G-CHECK.NEWTON), authorized in its `run.md`; the report follows with the run |
| Start values, fixed choices with values, calls between steps (R-22, FR-2) | accepted | maldun 2026-12-28 (chat): round 09 (G-BEHAVIOR.EFFECT, EO-1), authorized in its `run.md`; the report follows with the run |

## 7. References
- Research notes: specs/snakeoil/research.md
- SysML context model: specs/snakeoil/architecture.sysml
- Prototype: specs/snakeoil/prototype/status.md
- Concept: input/Concept.md (old); `input/snake_oil.pyoil` (new, rough draft, discussion artifact)
- Imports: `specs/snakeoil/tls-addendum-model-imports.md` (source of FR-14 to FR-19, NFR-8 to NFR-11, STAB-1; section 7 there holds the notes for Plan), `specs/snakeoil/ideas/cross-file-imports-notes.md`

## 8. Changes in iteration <n> (only for feedback iterations)
None (first iteration).

### Change of 2026-12-22 (not a feedback iteration)
The items FR-14 to FR-20, NFR-8 to NFR-11 and STAB-1, their constraints, scenarios AC-3 to AC-5, risks R-14, R-15 and OQ-7 to OQ-11, the prototype decision for imports and the candidate goals G-IMPORT and G-CONCEPT were merged from `tls-addendum-model-imports.md`, which maldun approved on 2026-12-21. FR-20 is later and out of scope for now. The existing items are unchanged.

The items FR-21 and FR-22, the questions OQ-12 to OQ-15 and the candidate goals G-BEHAVIOR and G-IMPORT.PROMISE were merged from `tls-addendum-promises.md`, which maldun approved on 2026-12-22. The existing items are unchanged.

The item FR-23 and the questions OQ-16 and OQ-17 were merged from `tls-addendum-module-aliases.md` (Status Approved) on 2026-12-22 at maldun's request. The existing items are unchanged.

FR-15 has a new text, approved by maldun on 2026-12-22 (chat, walkthrough of prototype round 04): everything a module defines can be used unless it is private; before, only what was marked public. The agent brought its outcome, AC-3 and the G-IMPORT.HIDING row in line with it. Reasons and pilot results: `ideas/visibility-notes.md`.

The items FR-24 to FR-27 and NFR-13, the candidate goal G-OVERLAY, the risks R-16 and R-17, the questions OQ-18 and OQ-19 and the prototype decision for the overlay were merged from `tls-addendum-overlay.md`, which maldun approved on 2026-12-22. NFR-13 has the number 12 in the addendum, which was already planned for distribution (G-CONCEPT.DIST). FR-23 stays with G-IMPORT.PAIR until G-OVERLAY is agreed. The existing items are unchanged.

Section 4.3 (overall architecture) was merged from `tls-addendum-overall-architecture.md`, which maldun approved on 2026-12-22. Requirements and outcomes are unchanged.

NFR-2 and NFR-13 have new texts, adopted at maldun's request on 2026-12-22 (chat: "adopt the top-level-spec text"), from the validation of prototype round 06: time and chance are allowed, and refused on request. Rule 4 moved from NFR-13 to NFR-2. Reasons: `prototype/rounds/06/prototype-report.md`.

The item FR-28 was merged from `tls-addendum-proved-calculations.md`, which maldun approved on 2026-12-23; the candidate goal G-CHECK names it. FR-2 and FR-24 have new texts from `tls-addendum-models-run-as-python.md`, which maldun approved on 2026-12-22; they waited for the end of prototype round 06. The other items are unchanged.

The item NFR-14, the part Model checking in section 4.3, the scenario AC-6, the risks R-18 to R-21 and the questions OQ-20 and OQ-21 were merged from `tls-addendum-model-checking.md`, which maldun approved on 2026-12-24. The existing items are unchanged.

The goal table (row G-IMPORT) and the questions OQ-7, OQ-16 and OQ-17 were changed as in `tls-addendum-import-scope.md`, which maldun approved on 2026-12-27. The existing items are unchanged.

FR-2 has a new sentence and two more outcome sentences, and the rows R-22, OQ-22, OQ-23 and a prototype decision are new, merged from `tls-addendum-effect.md`, which maldun approved on 2026-12-28 (Explore of G-BEHAVIOR.EFFECT). The addendum's R-22 says "Three forms" but lists four; the agent wrote "Four" here. The other items are unchanged.
