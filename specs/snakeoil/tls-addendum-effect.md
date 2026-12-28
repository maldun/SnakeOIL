# Top-Level Specification, addendum: data types in the core, and what Explore of G-BEHAVIOR.EFFECT left open

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-28
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`. It records the principle that maldun stated on 2026-12-28 (chat, Explore of G-BEHAVIOR.EFFECT, topic 5) and the risks and questions that this Explore leaves for later. FR-2 gets one sentence and one outcome; no other FR or NFR changes. Drafted by the agent.

Approved by: Mal'Dun Finsterschreck, 2026-12-28

## Changes
| Place in `top-level-spec.md` | Today | New |
|---|---|---|
| Section 3.1, FR-2, text | "... with the same meaning. A rule takes the values it has at the moment its requirement is declared." | Add at the end: "A kind of data that has a counterpart in SysML v2 belongs to the language itself and is translated into that counterpart. Any other kind of data is first turned into such forms by the overlay (FR-24), by a transformation of its own." |
| Section 3.1, FR-2, outcome | (two sentences) | Add: "Given a model with a fixed choice of values, when it is translated, then the result holds a fixed choice with the same values. Given a model that uses a kind of data without a counterpart in SysML v2, when the language itself translates it, then the user is told, with file and line, that the overlay has to turn it into one first, and nothing is written." |
| Section 6, new row R-22 | – | R-22: Three forms that G-BEHAVIOR.EFFECT needs have not been tried with the reference tooling: a start value that a subclass may still redefine, a fixed choice with values, one step that calls another, and a step that changes a value of the state machine itself. Impact: High (OC-2 of EFFECT). Mitigation: a short prototype round (09) before Plan of EFFECT; a refusal comes back to maldun |
| Section 6, new row OQ-22 | – | OQ-22: Which kinds of data without a counterpart (a dictionary, a set, a tuple, a helper that calculates a value) does the overlay turn into which forms? Medium, FR-2, FR-24. Proposal of maldun: a helper is worked out and only its value reaches the plain model, guided by its type hints. Owner: G-OVERLAY; lists are G-BEHAVIOR.LIST |
| Section 6, new row OQ-23 | – | OQ-23: A step in a state machine may take the machine as `self` (maldun, 2026-12-28). Should guards and entry and exit actions get the same choice, which would make D-10 optional for them too? Low. Owner: open, not EFFECT |
| Section 6, Prototype decisions, new row | – | Start values, fixed choices with values, calls between steps (R-22, FR-2): proposed by the agent; maldun decides and authorizes round 09 in its `run.md` |
| Section 8, end | – | A note that names this addendum and its date |

## Why the principle is part of FR-2
FR-2 promises the same meaning in SysML v2. A kind of data with a counterpart (a whole number, a decimal, a text, yes or no, a fixed choice, a part that may be missing) can keep its meaning there. For any other kind the core would have to guess, and FR-2 and NFR-3 forbid silent guesses. The overlay already turns Python that the core cannot read into a plain model (FR-24 to FR-27). The principle only says where each kind belongs.

## After approval
The agent merges the rows into `top-level-spec.md` and leaves this file as the record.
