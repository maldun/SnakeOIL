# Top-Level Specification: SnakeOIL

**Status:** Approved (2026-11-16, Stefan Reiterer)
**Owner:** Stefan Reiterer   **Date:** 2026-11-16
**Project / deliverable:** SnakeOIL, an agent-friendly modeling language: a Python dialect that translates into SysML v2. Source of ideas: `input/Concept.md`.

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
| G-CHECK: formal checks | Contradicting requirements and unreachable or unsafe behavior are reported before coding | FR-6, FR-7 | Needs a stable core language; separate risk (formal methods) |
| G-SNAKE: agent-ready demo | The game is implemented by an agent from the model alone | FR-9, FR-11 (game), FR-12 | Proves the model is complete enough; first end-to-end check |
| G-SELF: the compiler as demo | The compiler's own model exists and the compiler is rebuilt from it | FR-11 (compiler) | Hardest completeness test, after the language is stable |
| G-SKETCH: graphical app | Models can be sketched graphically and saved as models | FR-11 (graphical app) | Independent product; different supervision and environment |
| G-REVERSE: reverse translation | SysML v2 text turns back into the language | FR-8 | Explicitly later per owner |
G-MVP is split by the owner into the two subgoals above (shared requirements FR-1, FR-2, FR-4 are frozen at G-MVP and agreed by both subgoals in Plan). Owner's decision 2026-11-16: the first prototype only needs to compile one OMG example; the full expression and function language follows in later goals.

## 3. Top-level requirements

### 3.1 Functional requirements
- FR-1: The system shall let people write models in a language that stays as close to Python as possible, so that standard Python editors and style checkers work on it.
  - Outcome: Given a model file, when a Python programmer opens it in an ordinary Python editor and runs the usual style check, then the file is highlighted and checked like Python code and any deviation from Python is limited to documented exceptions.
- FR-2: The system shall translate a model written in the language into SysML v2 textual notation with the same meaning.
  - Outcome: Given a valid model, when it is translated, then the result is accepted by the official SysML v2 reference tooling and a SysML-literate reviewer confirms it expresses the same structure, requirements and behavior.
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

### 3.2 Non-functional requirements
- NFR-1 (Usability): A programmer who knows Python and has never written SysML can write a small model.
  - Outcome: A Python programmer from the project group, using only the documentation and examples, writes the model of a small system and gets valid SysML without asking anyone.
- NFR-2 (Reproducibility): Translating the same model twice gives identical results.
  - Outcome: Given one model, when translated twice, on two machines, then the SysML outputs are identical.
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

### 3.3 Given constraints
| Constraint | Source | Why it cannot be changed |
|---|---|---|
| The language is a dialect of Python | Project owner, `input/Concept.md:5-7` | It is the product's purpose |
| Output is SysML v2 textual notation | Project owner, `input/Concept.md:5`, OMG SysML v2 standard | Standard format of the target |
| The product is licensed LGPL-3.0-or-later | Project owner (changed from GPL v3 in Explore), `COPYING.LESSER` plus `COPYING` (GPL v3 text) | License of the repository |
| Demonstrators are implemented in Python, C and Rust | Project owner, `input/Concept.md:32-35` | Proof that the method is language independent |
| Public OMG example models are the syntax test corpus | Project owner, `input/Concept.md:27` | Independent external reference |

### 3.4 Target environment and lifetime
Used by Python programmers and coding agents on developer machines (Linux in this project); no server. Maintained as an open source project. No running deployment of the current version exists (nothing built yet); a command-line install on the developer machine is cheap, so Plan sets it up as an early task. Validation runs on the owner's machine.

### 3.5 Quality, security and sharing (Explore decisions)
- Quality model: ISO/IEC 25010:2023; context of use and characteristics to be walked in `quality.md` (draft pending the gate).
- Security: untrusted material agents read: model files, OMG example files, web content (treated as data); no credentials, no external effects; approval by the owner.
- Sharing: public open source, LGPL-3.0-or-later (needs the GPL v3 text alongside); AI use is disclosed in the repository; license of the OMG example models must be checked before copying them in (OQ-1).
- Maintained or frozen: maintained (runbook later).
- Path to product: undecided; shortcuts register to be started in Plan.
- Scale and first split: decomposed (decomposition) once the high-level spec exists; first cuts suggested by the pipeline stages (read model, translate, check) and by the demonstrators.

## 4. Context view (technology independent)
### 4.1 Overview
The system takes a model from an author (programmer or agent), returns messages about problems, and delivers a SysML v2 model to a coding agent and to the official reference tooling, which answers with a check result.
### 4.2 SysML context model
See `architecture.sysml` (system as one part, author, coding agent, reference validator, flows, FR-1..FR-3 with `satisfy`; the rest follows in Plan).
### 4.3 Integration with the existing system
Greenfield. See `research.md`.

## 5. Acceptance scenarios (end to end)
- AC-1: A Python programmer writes the model of the snake game: board, snake, a key input, a requirement "the game ends on hitting a wall" with a formal condition and a prose hint, and three states (idle, running, over). They translate it; they get SysML v2 text with all of these, a warning that the prose hint is unverified, and the reference tooling accepts it.
- AC-2: The same model with the requirement's condition referring to an undefined part is translated; the programmer sees the line and the name of the undefined part and gets no SysML output.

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

### Prototype decisions
| Item | Decision | Report or reason |
|---|---|---|
| Syntax mapping (FR-1..FR-5) | accepted | `prototype/rounds/01/prototype-report.md` |
| Original example and expected SysML (FR-1..FR-5) | accepted | `prototype/rounds/02/prototype-report.md` |
| Risk spikes R-2, R-3 (FR-2, FR-10, NFR-5) | accepted | `prototype/rounds/03/prototype-report.md` |
| Demonstrators (FR-11, FR-12) | not needed | later goals, each decides its own prototype |

## 7. References
- Research notes: specs/snakeoil/research.md
- SysML context model: specs/snakeoil/architecture.sysml
- Prototype: specs/snakeoil/prototype/status.md
- Concept: input/Concept.md

## 8. Changes in iteration <n> (only for feedback iterations)
None (first iteration).
