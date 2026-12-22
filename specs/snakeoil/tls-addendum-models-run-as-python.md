# Top-Level Specification, addendum: models run as Python, and when a rule takes its values

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-22
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`: new texts of FR-2 and FR-24. Both proposals come from the report of prototype round 05; maldun agreed to them in chat on 2026-12-22, the exact wording below is the agent's. It is merged after prototype round 06 has ended, because that round is authorized for the present text. Merged on 2026-12-23.

Approved by: owner

## 1. New texts
The present text stays; the words in bold are added.

- FR-2: The system shall translate a model written in the language into SysML v2 textual notation with the same meaning. **A rule takes the values it has at the moment its requirement is declared.**
  - Outcome, added: **Given a limit of 80 that a rule uses, and a later line of the model that changes the limit to 90, when the model is processed, then the rule in the result says 80.**
- FR-24: The system shall turn a model that uses Python features into a plain model that people can read, and shall translate exactly that plain model. **Every plain model can also be run as ordinary Python without an error.**
  - Outcome, added: **Given any plain model the system accepts, written by hand or by the overlay, when it is run with Python, then it ends without an error.**

## 2. Reasons
| Item | Reason |
|---|---|
| FR-2 | Python looks a value up when the rule is called, so the same model could mean two things. Decided by maldun in round 05 |
| FR-24 | Four of the example models could not be run as Python; nobody had noticed, because nothing ran them. What one would write in actual Python should work (maldun, on the form of G-CONCEPT.JOIN) |

## 3. What it touches
| Item | Effect |
|---|---|
| FR-27 (the core runs nothing) | Unchanged: a plain model *can* be run, translating it does not run it |
| `vocabulary.py` | Members that are only annotated must exist at run time; prototype round 05 has a first form |
| G-CONCEPT.JOIN | Its form (`so_model = SnakeOIL.model`) needs this |
| Checks | Running every example model as Python becomes a check; for Plan |
