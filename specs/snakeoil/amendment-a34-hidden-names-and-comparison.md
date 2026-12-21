# Amendment A-34 (proposed 2026-12-16): findings H-1 to H-3 of the verification of A-30 to A-32

Draft for maldun.

## Findings
- H-1: `lamp = satisfy(Stop, by="lamp")` is written without a message and satisfies by itself.
- H-2: more names hide without a message (`Real`, `ISQ`, inherited members, generated port
  definitions, and bodies the requirement did not name); the pilot rejects the output.
- H-3: the model comparison says `equal` for moved documentation and comments, exchanged ends of
  unnamed connections, reordered action parameters and changed spaces.

## Proposal
- Changed, all Draft: REQ-STR-043 (every body), REQ-SWR-066 (names as written, inherited,
  satisfy and derivation members, perform bindings; this also ends the false error L-2),
  REQ-REF-012 (place, parameter order, string value, paragraphs).
- New checks: TC-SWR-081 to 085, TC-REF-017, 018, with two guards the verifier asked for (an
  element more, one of two equal elements).
- The rule moves to its own module `writer/hiding.py`; `Dump.java` and `model_compare.py` compare
  the canonical trees, not only the set of lines.

## Behaviour that changes
- A model that was accepted and is now an error needs a member renamed. The 13 examples and 10
  OMG ports still translate.
- A documentation text whose paragraphs differ is now a difference; where a paragraph is wrapped
  still is not.

## Not covered
The other findings stay open: statements on one line (L-1), mutants that survive in A-30 and in
the check of member types (M-1), no reference for state machines and constraints (M-2), partial
independence of the references (M-3), the record gaps G-1 to G-4, L-3 to L-6.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
