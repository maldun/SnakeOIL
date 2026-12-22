# Top-Level Specification, addendum: overall architecture

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-22
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`: new section 4.3, overall architecture. On approval it moves into `top-level-spec.md` and `architecture.sysml`. Compared with the report of prototype round 05 on 2026-12-22 (section 7). Drafted by the agent at maldun's request of 2026-12-22.

Approved by: owner

Merged into `top-level-spec.md` (section 4.3) and `architecture.sysml` (package `SnakeOILOverall`) on 2026-12-22. This file stays as the record, for sections 3, 4, 6 and 7.

> **Note (maldun, 2026-12-22): in the long run an architecture written in `.pyoil` supersedes this one, as proof of concept.** Until then this text and `architecture.sysml` are the source. The way there is G-CONCEPT.TL, which first mirrors the architecture in `snake_oil_core.pyoil`. How it looks in the language of today: `ideas/overall_architecture.pyoil` (section 6).

Decided by maldun (2026-12-22, chat): both cuts of section 3 as recommended; G-CONCEPT.TL mirrors Vocabulary, Model finding, Core and Messages, not the overlay.

## 1. The parts
No technology here: the picture stays the same if everything is built differently.

| Part | Responsibility | Gets | Gives | State |
|---|---|---|---|---|
| Vocabulary | The words a model is written with | – | words | exists (`vocabulary.py`, `lib/`) |
| Model finding | Finds the files that belong to a model, puts them in order and knows what each one offers to others | model files, plain models | the set of files, problems | new (first form in prototype round 04, `model_set.py`) |
| Overlay | Turns a model that uses Python into a plain model; the only part that runs code of a model | words, set of files, data files, the Core's verdict on its draft | plain models, problems | new (first form in prototype round 05, `overlay/`) |
| Core | Turns plain models into the result; never runs anything and refuses what has no place in the result | words, set of plain models, drafts of the Overlay to check | result, problems | exists as `reader/` and `writer/`, becomes strict |
| Messages | Tells the author what is wrong and where | problems of the three parts above | messages | exists (`diagnostics.py`) |
| Reference check | Asks the official tool whether it accepts a result | result | verdict | exists (`refcheck/`), learns to check files together |

```text
author ── model ──> Model finding ── files ──> Overlay <── data files ── author
                      ^      |                    |
                      └──────┼── plain models ────┘
                             └── plain set ──> Core ── result ──> coding agent, Reference check
Vocabulary ── words ──> Overlay, Core          Model finding, Overlay, Core ── problems ──> Messages ──> author
```

A model that is already plain goes from Model finding straight to the Core.

The Overlay writes no plain model that the Core would refuse: it shows the Core a draft first, and turns a refusal into a message about the author's own line.

**Untrusted input enters at** Overlay (runs the model's code, reads data files; held by the six rules, NFR-13), Model finding (opens the files a model names, NFR-9), and Core (takes in the text of plain models, runs nothing).

**Later parts,** drawn when their goal starts: Model checking (FR-6, FR-7, FR-22) and Way back (FR-8, SysML to a plain model). The library of modules (FR-20) and the sketching application (FR-11) are products of their own.

## 2. Which part answers for what
| Part | Requirements |
|---|---|
| Vocabulary | FR-1, FR-3, FR-4, FR-5 (what can be written) |
| Model finding | FR-14, FR-15, FR-16, FR-17, FR-19, NFR-8, NFR-9 |
| Overlay | FR-23, FR-24, FR-25, FR-26, NFR-13 |
| Core | FR-2, FR-18, FR-21, FR-27, NFR-2, NFR-5 |
| Messages | FR-13 |
| Reference check | FR-10 |
| The whole system | FR-9, FR-11, FR-12, NFR-1, NFR-3, NFR-4, NFR-6, NFR-7, NFR-10, NFR-11, STAB-1 |

Where two parts work on one item, the one named here answers for it. FR-24: the Overlay writes the plain model, the Core translates it. FR-26: the Overlay finds a missing promise, the Core keeps the promise in the result.

## 3. Alternatives
| Cut | Easy | Hard | Decision |
|---|---|---|---|
| **Reading and writing together in one Core** | Core and overlay are the first thing one sees, as maldun described the language; the limit of 7 parts leaves room | The nodes N-2 and N-3 move one level down in Plan | **chosen** (maldun, 2026-12-22) |
| Reading and writing as two parts beside the overlay (the present nodes) | Nothing moves | With the two new parts and the development environment the tree has 8 nodes at the first level, one over the limit; the rule "never runs anything" has no single owner | not chosen |
| **Model finding as a part of its own** | One answer to "which file is meant", for overlay and core alike; one place for the safety rule on paths | One more border | **chosen** (maldun, 2026-12-22) |
| Model finding inside the Core, used by the overlay | One part less | The overlay depends on the inside of the Core | not chosen |

## 4. Open questions
| Question | Impact | Default until decided |
|---|---|---|
| Who notices that a plain model is outdated (rule 5 of the overlay)? | Low | Model finding, because it chooses the file |
| Who shows the problems of the Overlay? They look like Python's own (traceback), as maldun asked for in round 05, and the prototype prints them itself | Low | Messages shows them all; the Overlay hands over the course of calls with the problem. The debugger (`--pdb`) stays with the Overlay |

Left to the high-level spec, because it depends on technology: how running code is separated from the rest (R-17), whether the parts are one program or several, and the development environment (node N-6), which is a tool of the project and not a part of the product.

## 5. Model
Accepted by the reference tooling on 2026-12-22 as a file of its own. On approval its parts go into `architecture.sysml`.

```sysml
package SnakeOILOverall {
    item def Model { doc /* what the author writes; may use Python */ }
    item def DataFile { doc /* data of the project a model is built from */ }
    item def PlainModel { doc /* a model with nothing left to run */ }
    item def ModelSet { doc /* the files of a model that belong together, in order, and what each offers */ }
    item def Words { doc /* the names a model is written with */ }
    item def Result { doc /* the SysML model */ }
    item def Problem { doc /* place in the model and what is wrong */ }
    item def Verdict { doc /* accepted or not, and why */ }

    part def Vocabulary { out item words : Words; }
    part def Overlay {
        in item words : Words;
        in item sources : ModelSet;
        in item data : DataFile;
        in item refused : Problem;
        out item draft : PlainModel;
        out item plain : PlainModel;
        out item problems : Problem;
    }
    part def ModelFinding {
        in item files : Model;
        in item plainFiles : PlainModel;
        out item sources : ModelSet;
        out item plainSet : ModelSet;
        out item problems : Problem;
    }
    part def Core {
        in item words : Words;
        in item models : ModelSet;
        in item draft : PlainModel;
        out item result : Result;
        out item problems : Problem;
    }
    part def Messages {
        in item fromOverlay : Problem;
        in item fromFinding : Problem;
        in item fromCore : Problem;
        out item shown : Problem;
    }
    part def ReferenceCheck {
        in item result : Result;
        out item verdict : Verdict;
    }

    part def SnakeOIL {
        part vocabulary : Vocabulary;
        part overlay : Overlay;
        part finding : ModelFinding;
        part core : Core;
        part messages : Messages;
        part referenceCheck : ReferenceCheck;

        flow of Words from vocabulary.words to overlay.words;
        flow of Words from vocabulary.words to core.words;
        flow of ModelSet from finding.sources to overlay.sources;
        flow of PlainModel from overlay.draft to core.draft;
        flow of Problem from core.problems to overlay.refused;
        flow of PlainModel from overlay.plain to finding.plainFiles;
        flow of ModelSet from finding.plainSet to core.models;
        flow of Result from core.result to referenceCheck.result;
        flow of Problem from overlay.problems to messages.fromOverlay;
        flow of Problem from finding.problems to messages.fromFinding;
        flow of Problem from core.problems to messages.fromCore;
    }

    part def Author { out item model : Model; out item data : DataFile; in item problems : Problem; }
    part def CodingAgent { in item result : Result; }
    part context {
        part author : Author;
        part system : SnakeOIL;
        part codingAgent : CodingAgent;
        flow of Model from author.model to system.finding.files;
        flow of DataFile from author.data to system.overlay.data;
        flow of Problem from system.messages.shown to author.problems;
        flow of Result from system.core.result to codingAgent.result;
    }
}
```

## 6. The same in `.pyoil`
`ideas/overall_architecture.pyoil` says the same in the language of today: 193 lines, translated without an error, accepted by the reference tooling, clean under ruff and mypy (2026-12-22). What the language cannot say yet, and what stands there instead:

| Missing | Seen as | Written instead |
|---|---|---|
| A part that is connected and also answers for a requirement: `connect` reaches only parts written as classes inside the system, `satisfy` only parts passed in a call (`SnakeOIL(core=Core())`) | `'Core' of the path 'system.Core' is no nested part usage` | "Answers for: FR-…" in the text of each part, which nothing checks |
| Passing a port of the system on to a part inside it (the model the author sends reaches Model finding) | `an end of connect must be Part.port` | Both ports exist, the line between them is missing (4 of them: model, data, result, messages) |
| A number on a requirement without a formula, such as `FR-24`, that can be satisfied | `'…' is no requirement definition` | Numbers in the text |
| A flow between parts that names only the information | `flow` exists only between steps of an action | A port definition for each item, 8 in all |

The first three go into G-CONCEPT.JOIN (maldun, 2026-12-22). The first two are needed before a `.pyoil` file can supersede this architecture; the first weighs most, because the assignment of requirements to parts is half of it.

## 7. Compared with prototype round 05
Read on 2026-12-22: the signed report and the code on `prototype/overlay`.

| Seen | Effect here |
|---|---|
| The Overlay lets the Core check the plain model before it is written (`overlay/build.py`) | New arrow in both directions, added above |
| The choice between `engine.pyoil` and `engine.pure.pyoil` is made where files are found (`model_set.py`) | Confirms Model finding as a part of its own |
| Names of a part exist at run time (`vocabulary.py`), otherwise accepted models could not be run | No change of a border: Vocabulary also serves models that run |
| The Overlay prints its problems itself (`overlay/problems.py`) | Open question in section 4 |
| The Overlay uses file reading and writing of the translate command, and the writer of the Core | For Plan: both should go over the border, not into the inside of the Core |
