# Goal G-REDEFINE – A member declared again replaces the inherited one

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: iteration
- Parent: –
- Statement: A subclass that declares a member of its general class again gets a result that says the new one replaces the old one, as Python does.
- Exit criterion: OC-1 to OC-4 hold.
- Supervision: supervised
- Accepted by: Mal'Dun Finsterschreck, 2026-12-29
- Line of work: goal/redefine
- Subgoals: –
- Status: Closed
- History: Agreed confirmed in Emacs on 2026-12-28; Closed at maldun's request on 2026-12-29 (chat; set by the agent)
- Source: `feedback/FB-04.md`
- Decided (maldun, 2026-12-27, chat; recorded by the agent): a plain value is always written as a default, also if no class in the file replaces it. A formula or a bound end stays binding (`=`).
- Decided (maldun, 2026-12-27, chat; recorded by the agent): a new member that does not fit the old one (another kind, or a type not derived from the old one) is an error; a name of two unrelated general classes, declared again, replaces both; a relation with the name of an inherited one stays a second relation, with a warning; FB-02 is a goal of its own.
- Decided (the agent's proposal, maldun did not object): declaring a member with a formula or bound end again is an error.
- Decided (maldun, 2026-12-28, chat; recorded by the agent): `redefines(Sport.engine)` is accepted if `Sport` inherits `engine` (finding F-3 of the Verify of G-IMPORT.PAIR). Drafted as A-94, not signed; task T-91.
- Before Implement: G-IMPORT.PAIR also concerns redefined members (REQ-IMP-018, 019); the two are not built at the same time.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a general part with an attribute, a part and a port, when a more special part declares each again, then the result says that each replaces the inherited one, and the reference tooling accepts it without an error or a warning | FR-2, FR-3 |
| OC-2 | Given a plain value in a general part, when the general part is translated alone, then the result says that this value holds unless a more special part states another, also one written later in another file | FR-2 |
| OC-3 | Given a value declared by a formula or as equal to another value, when the part is translated, then the result still says that the two are always equal | FR-2, FR-3 |
| OC-4 | Given a member that is declared again but cannot replace the inherited one, when translated, then the run stops, names the place and the reason, and writes nothing | FR-13 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Reference check of G-MVP | real |  |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| No signal: 3 top-level items in scope; FB-02 left as a goal of its own | keep together (proposed) | FB-02 changes no existing model | 2026-12-27 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Not touched by this goal; unchanged |
| FR-2 | in | A member declared again keeps the meaning it has in Python |
| FR-3 | in | Attributes, parts and ports of a general part |
| FR-4 | out | Not touched by this goal; unchanged |
| FR-5 | out | Not touched by this goal; unchanged |
| FR-6 | out | Not touched by this goal; unchanged |
| FR-7 | out | Not touched by this goal; unchanged |
| FR-8 | out | Not touched by this goal; unchanged |
| FR-9 | out | Not touched by this goal; unchanged |
| FR-10 | out | Not touched by this goal; unchanged |
| FR-11 | out | Not touched by this goal; unchanged |
| FR-12 | out | Not touched by this goal; unchanged |
| FR-13 | in | Members that cannot replace each other are reported |
| FR-14 | out | Not touched by this goal; unchanged |
| FR-15 | out | Not touched by this goal; unchanged |
| FR-16 | out | Not touched by this goal; unchanged |
| FR-17 | out | Not touched by this goal; unchanged |
| FR-18 | out | Not touched by this goal; unchanged |
| FR-19 | out | Not touched by this goal; unchanged |
| FR-21 | out | Not touched by this goal; unchanged |
| FR-22 | out | Not touched by this goal; unchanged |
| FR-23 | out | Not touched by this goal; unchanged |
| FR-24 | out | Not touched by this goal; unchanged |
| FR-25 | out | Not touched by this goal; unchanged |
| FR-26 | out | Not touched by this goal; unchanged |
| FR-27 | out | Not touched by this goal; unchanged |
| FR-28 | out | Not touched by this goal; unchanged |
| STAB-1 | out | Not touched by this goal; unchanged |
| FR-20 | out | Not touched by this goal; unchanged |
| NFR-1 | out | Not touched by this goal; unchanged |
| NFR-2 | out | Not touched by this goal; unchanged |
| NFR-3 | out | Not touched by this goal; unchanged |
| NFR-4 | out | Not touched by this goal; unchanged |
| NFR-5 | out | Not touched by this goal; unchanged |
| NFR-6 | out | Not touched by this goal; unchanged |
| NFR-7 | out | Not touched by this goal; unchanged |
| NFR-8 | out | Not touched by this goal; unchanged |
| NFR-9 | out | Not touched by this goal; unchanged |
| NFR-10 | out | Not touched by this goal; unchanged |
| NFR-11 | out | Not touched by this goal; unchanged |
| NFR-13 | out | Not touched by this goal; unchanged |
| NFR-14 | out | Not touched by this goal; unchanged |

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | done | `feedback/FB-04.md` with its trials; no prototype: the goal is small (proposed) |
| Plan | done | A-92 (signed by maldun 2026-12-27), A-94 and A-95 (signed 2026-12-28); goal agreed and items approved 2026-12-28 |
| Implement | done | T-88 to T-91 done, `implementation-log.md` |
| Verify | done | `verification-report-g-redefine.md`, six runs (F-1 to F-19); verdict "verified with accepted deviations", decided by maldun (`9e1d46f`); known issues KI-01 to KI-04 (`known-issues.md`) |
| Commit | done | `merge-request-g-redefine.md`, signed by maldun; history kept; merged into `main` as `e6663dd` (2026-12-29). Merge gate passed on `a44958f` (local runs, not CI; `--allow-local`; approval by maldun) |
| Deploy | done | `deployment/deployment-record-v0.2.1.md`: release `v0.2.1` (`23467d0`) on the development machine, 2026-12-29; smoke tests and rollback to `v0.2.0` passed; maldun's signature on the record is open |
| Validate | done | User tests suggested in `validation-tests.md`; closed at maldun's request (chat, 2026-12-29; recorded by the agent) without waiting for them. Not validated; no VAL criterion of this goal (maldun, 2026-12-29: no VAL-007) |
