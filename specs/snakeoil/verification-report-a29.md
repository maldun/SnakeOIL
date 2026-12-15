# Verification report: A-29 (members of a usage context) and the fix `144c9a3`

**Scope:** A-29 (`429726c` baseline, `651a3a7` implementation) and `144c9a3` against its parent. Not the whole goal. Not looked at: `tools/emacs/`, `tests/unit/test_source_order.py`.
**Branch:** `goal/mvp` @ `651a3a7`
**Date:** 2026-12-15   **Reviewer:** AI reviewer (Claude Sonnet 5.5; signs as the verifier), a session that wrote neither change. The commits name the same model as implementer: a fresh context, not a different model.

## Verdict (proposal)
| Change | Proposal |
|---|---|
| A-29 | **Not yet verified.** The new and changed requirements are met for the forms tried, but one high finding (H-1) changes the meaning of a model without any message, and the approval of the amendment is not recorded (G-1). |
| `144c9a3` | **Verified with findings** (low only). |

Proposed by: Claude Sonnet 5.5, 2026-12-15.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-15

## Findings

### Gate
| # | Finding | Destination |
|---|---|---|
| G-1 | **Blocker for the gate (record, not code).** "Amendment A-29" says `Approved by: –`, yet it is implemented and it changed a protected check (TC-SRD-111, warning to error) and `test-requirements.md`. The changed requirements, TR-A29-001 and TR-A29-002 are `Draft`; `review-log.md` has no entry. The correction `patch_a29_attribute_form.py`, also to a protected check, has no amendment number; the log says maldun ran it. | maldun |

### High
| # | Finding | Destination |
|---|---|---|
| H-1 | **A part member of a context can capture the path of `satisfy ... by`.** The reader resolves `by="holder.sub"` to the module-level usage `holder`. If the context also has a member named `holder` (a nested `class Holder(Part)`, or `holder: Lamp`), the text `satisfy requirement s : Stop by holder.sub;` stands inside the context and refers to the member. Exit 0, no message. Shown with the pilot: with the nested part it rejects the output (`Couldn't resolve reference to Feature 'sub'`), without it it accepts. With a one-step path (`by="lamp"` beside `lamp: Lamp`) the pilot **accepts**, so the requirement is silently satisfied by another element than the model names. New with A-29: before it, the member was not written. REQ-SRD-126 covers `ref` and `satisfy` names only, not the names a path starts with. | Phase 2 (decide: error, or qualified path), then Phase 3, test first |

### Medium
| # | Finding | Destination |
|---|---|---|
| M-1 | **Exit 0, output rejected by the pilot.** (a) A member named like a requirement definition hides it: `Stop: Lamp` or `Stop: attribute[int]` beside `satisfy(Stop, ...)` gives "A requirement must be typed by one requirement definition". New with A-29. (b) A member named like an action usage (`run: Lamp` beside `perform(run.Send, ...)` or `connect(..., perform=run.cmd_flow)`) gives "Couldn't resolve reference". The same happens in a part class (older than A-29). The name check looks only at a member named like its own type. | (a) Phase 3 with H-1; (b) backlog or with (a) |
| M-2 | **Checks that cannot fail** (mutants that survive `tests/unit`, `tests/acceptance` and `tests/integration`): no name check for a part member that follows a `ref` or `satisfy` of the same name (TC-SRD-133 has only the other order); `subsets`/`redefines` marks of a context not collected; marks resolved before the contexts are read; two performs deduplicated; no checks below the member names (nested collisions, type-named members); **no reserved-word warnings in a context** (named in REQ-SWR-064, no check at all); no port definitions written for a context; no collision check of those port definition names. The behaviour of the unchanged code is right in all of these (tried). | Phase 2 / 3: checks |

### Low
| # | Finding | Destination |
|---|---|---|
| L-1 | `specs/snakeoil/specification.sysml` is stale: `model_sync.py --check` gives 1 error (M2) at `429726c` and `651a3a7`, 0 at `d232742`. The difference seen is in the Groups rows of the test requirements, which the install script changed. | regenerate |
| L-2 | A derivation definition that could not be read, used as `link = Bad(a=1)` in a context, gives a second, misleading error `member 'link' has no type annotation`. | backlog |
| L-3 | (`144c9a3`) An output file that can be written but not read keeps a part of the **new** text after a failed write, and the message does not say so (tried with a file of mode 200 and a size limit). The docstring and the changelog say the old content is put back. | backlog, or say it in the message |
| L-4 | (`144c9a3`) `-o /dev/stdout` appending to a log (`>> log`) keeps what follows, but the earlier content of the log is lost (`BEFORE` gone). As before `b52a01d`; the new test expects the file to start with the SysML text. | maldun: accept or change |
| L-5 | (older than both) With a closed standard **error** (`2>&-`) warnings are printed into the SysML text on standard output; same on `d232742`. | backlog |
| L-6 | (`144c9a3`) Surviving mutants: unlink of the link instead of its target for a partly written new file; unreadable old content not tolerated; old content always written back. | backlog |

## The questions of the brief
| Question | Answer |
|---|---|
| Requirements met, also for other member forms? | Yes for the forms tried, apart from H-1 and M-1: `@port` methods and `Port[..]` (also nested), `subsets` (good and bad), `redefines` (error, a context has no general type), `Ref`, `Many` with bounds, `Conjugate`, `attribute` with defaults, unit types, `isq.TorqueValue` both import forms, docstrings, late strings, three levels of nesting with `connect`, performs, collisions with nested parts and derivation forms and generated port definitions, reserved names (also nested), package definitions of the same names |
| Does the pilot accept the output? | Yes, except the cases of H-1 and M-1. One run of the nested example printed no verdict; the second run accepted it |
| Derivation contexts or part classes broken? | No difference found: 13 examples and the OMG ports against `d232742`. Only `flashlight` and `flashlight_structure` differ (members now written, four "ignored" warnings each gone); `thermostat` differs only in the file path of my run |
| Anything still dropped with exit 0? | None found. `x = 3`, `if`, method, bare call, `x = Lamp()`, f-string, nested `@usage`, `Requirement` or `@abstract` classes are errors. A late string is a warning (REQ-SRD-089) |
| Protected checks changed after the baseline? | Only `test_write_structure_a29.py`, and it equals the baseline file plus `patch_a29_attribute_form.py`. `test_source_order.py` is new (not in scope) |
| Can each new check fail? | The 8 new checks and TC-SRD-111 fail at `429726c` (9 failed, 676 passed). Parts of the behaviour are unchecked (M-2) |

## `144c9a3`
W-1 (closed standard output), W-2 (written into, not replaced), W-3 (what follows is kept), W-4 (link loop: message, exit 2) and W-9 (named pipe) behave as claimed. A failed write restored the old content; where it could not be put back the message said so; a partly written new file was removed; `/dev/full`, a full standard output and a directory as output end with 2 and a message. The new test file on the parent gives 6 failed, 15 passed, as the log says. W-6 and W-7 are open, as the log says. A killed process, or an interrupt, can leave a part of the text (documented for a killed process).

## Checks run (clone of `651a3a7`, repository `.venv`, copy of `third_party/`, imports from the clone)
| Check | Result |
|---|---|
| Stage ladder (`run_stages.py`) | 10 of 10 pass. The tree counted as dirty (the `.venv` link); not a CI run: no evidence for the merge gate |
| Mutants of A-29 | 15: 7 killed, 8 survive (M-2). The A-29 checks alone miss the change of the unannotated-member error to a warning; older checks catch it |
| Mutants of `144c9a3` | 8 meaningful: 5 killed, 3 survive (L-6) |
| `trace_check` | 0 errors, 32 warnings |
| `sysml_check` (pilot parser) | 0 errors, 0 warnings |
| `model_sync --check` | 1 error (L-1) |
| `refactor_check`, `goal_check`, `decomp_check` | no errors in the output seen; `goal_check` and `decomp_check` warnings are about scope size and node borders |
| `req_lint` (three changed requirement files) | 0 errors, 28 warnings |
| `test_doc_check` | 12 errors, 10 on `d232742`; the 2 new ones are in `test_source_order.py` |

## What I could not check
- CI (there is none). `gitleaks`, `bandit`, `vulture`, `semgrep` are not installed on the path; `pip-audit`, `pyright`, `ty`, duplication not run. No dependency or lock file change in A-29.
- The verification matrix for the whole goal, quality evidence, human review of the amendment: not repeated.
- The M-A check program and diagrams in `third_party/manual-tests/` were not run; the Flashlight translation was checked through the stage ladder.
- Running the corrected writer check against the baseline code: the permission check blocked copying the file into my scratch worktree (it matched a `tests/acceptance` rule), and I left it out.
- Windows, macOS, network file systems, a really full disk, power loss.

## Notes for Phase 7
Do users give members of a context the names of module-level usages, as the OMG examples with `ref :>>` suggest (H-1)?

Probes and mutants: `/tmp/claude-1000/s/138105119158/scratchpad/v29/` (not durable).
