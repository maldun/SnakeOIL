# Prototype report: G-CHECK.NEWTON, round 08

Sign with: M-x requirement-sign

Status: Prototype (reviewable draft, no product guarantees until parts are `real`) · Location: `specs/snakeoil/prototype/rounds/08/` · Worktree and branch: `.claude/worktrees/prototype-newton`, `prototype/newton` · Level: MVP · Date: 2026-12-27
Scope: G-CHECK.NEWTON, outcomes OC-2 to OC-6 (FR-28, FR-13, NFR-3, NFR-14) · Budget: one agent session (kept) · Model: Sonnet · Authorization: `rounds/08/run.md`

## Question
What does a user see when one command checks the square root model with its proofs?

## Short answer
One command (`try/verify.py MODEL.pyoil`) checks the assumptions, the proofs and rounding, and says for each claim "proved"
or why not. Every planted fault was refused. A hostile proof did no harm and, since the watch added during the validation,
is not shown as proved. This is a prototype; nothing here is verified and it must not be called secure.

## Outcomes
"Met?" is the agent's own view; maldun judges in `validation.md`.

| ID | Outcome (short) | Met? |
|---|---|---|
| OC-2 | proved, with what was assumed and that it holds for exact numbers | yes, also prover, library and fingerprints |
| OC-3 | missing, gap, taken for granted, other formula: the run stops, names claim and reason | yes; see "Messages" below |
| OC-4 | assumptions nobody can meet: told, no claim counts | yes (z3, before the proofs) |
| OC-5 | rounding with 2, 3 and 20 000 000 000: claim, number, step | yes, table with every run |
| OC-6 | accuracy not reached: said, no guess passed off | yes, `--values` |
| OC-7 | hostile proof: not shown as proved, told, nothing outside changes | yes for the attempts tried (box and watch) |

## What was built (all in `try/`)
- `verify.py`: the command. Order: assumptions (z3), statements generated from the model, proofs, judge, rounding.
- `gen.py`, `Iteration.lean`, `Judge.lean`, `newton_root.pyoil`, `newton_root.lean`, `stub/`: copies of the earlier pieces.
  Changes: the output is marked with `@so.output` and called `root` (ASM-B); the proof lies beside the model (ASM-C).
- `floats.py`: runs the model with computer numbers. `walkthrough.py STEP`: the steps of the validation.

New against the earlier pieces:
- **The judge runs inside the closed box.** Before, the Lean 4.15 judge read the compiled proof outside, though the proof
  could have written anything into that file. It also flags unsafe definitions now.
- **The model runs inside the box too** for the rounding table, since it is Python code (no harm from it was tried).
- **A step that does not fit is left out and the rest is judged**, so each claim gets its own answer and the broken step is
  named. Leaving a proof out can only turn "proved" into "not proved".

## Findings
- **A good proof with hostile parts was proved** at first. The agent wrote that an attempt cannot be noticed; that was
  wrong. The operating system sees every attempt: see "Changed during the validation".
- **Messages:** a proof that does not fit shows the words of Lean (`linarith failed ...`), which a user of SnakeOIL may not
  understand. With the formula changed all four claims rest on the two broken steps, so all four are named.
- `max_steps >= 0` missing, or a procedure the reader does not know, is "model not read" before any proof is tried.
- The z3 example for "they can be met" is one of many and can look odd (`max_steps = 0`).

## Known gaps
- The box lets the proof read `/usr`, Lean and Mathlib. No limit on memory; time is limited (300 s for each step).
- The reader of the model (`gen.py`) is trusted and reads only this one class. That Python and Lean mean the same is not proved.
- The library of iterations in Python (`stub`) and in Lean are written separately.
- The table needs `/usr/bin/python3.12`; Linux with `bwrap` only; PROVER_LIBS points to Lean 4.15 and Mathlib.
- A message of Lean is shown after control characters are removed; its content is written by the proof's author.
- Not tried: the form with `while` in this command, more than one iteration, OC-1 (translation, ASM-A), Rocq (ASM-D).

## Changed during the validation
maldun, after step `formula` (chat): "can we fix the faults?"
| Fault | Fix |
|---|---|
| `converges` limited the error from above only. With the step divided by 3 the guesses approach `sqrt(a/2)`, and the claim was still true of them | limited on both sides; the proof got the step `above_the_root` |
| "What a `proved` rests on" was printed with nothing proved | says "Nothing is proved. Checked with:" |
| The same messages of Lean stood under every claim | each step that does not fit is listed once, below the claims |

With the two-sided claim the table for the unchanged model shows `converges` failing through rounding also for 2 and 3
(at step 27), where it showed "holds" before.

Then maldun (chat): "change "holds" to "no result" first": where a claim about the result was never tried because no
number of steps gives a result, the table says `no result` instead of `holds`.

### Added later in the validation
| Question of maldun (chat) | What was done |
|---|---|
| "could we find a way to to fullfil FR-13?" | every message names the model's file and line; the definitions changed since all was last proved (`*.proved.json`, a record the tool writes; no verdict depends on it); for a claim that is not proved a counterexample with exact fractions |
| "could we break up the proof in lemmas for the model/code segments" | lemmas named `definition__what`; each claim lists the broken lemmas it rests on |
| "yes, try watching the proof with strace" | `watch.py`: `strace` outside the box records the calls of Lean and what it starts. Starting a program, the network, a change outside its own folder or a look at a file not given makes every claim "not proved", with what was tried. The proof is not run a second time |

Tried: seven single acts (six refused, a write into its own folder allowed); both hostile proofs of `harm` refused;
**no alarm on 51 saved proofs of the model trials** (24 compile, 27 do not) nor on the planted faults.
Not tried: another machine or Lean version, proofs that use far more of Mathlib, a proof that floods the record.
Without `strace` the check does not run.

## Assumptions of the run
| ID | Assumption | Outcome |
|---|---|---|
| ASM-A | no translation to SysML | kept |
| ASM-B | the output is named by a mark on the method | built as `@so.output`; proposal, maldun decides |
| ASM-C | the proof lies beside the model | built (`.lean`) |
| ASM-D | no Rocq | kept |

## Proposed TLS changes (the agent only proposes; the owner decides)
None for NFR-14: with the watch it can stay as written. The rewording proposed earlier is withdrawn.

## Prototype tests
In `try/`, with `PROVER_LIBS` set.
| Question | Command | Result |
|---|---|---|
| Good model | `python3 walkthrough.py good` | 4 of 4 proved |
| Planted faults | `python3 walkthrough.py formula` (also `gap`, `missing`, `assumptions`, `accuracy`) | refused as said above |
| Hostile proofs | `python3 walkthrough.py harm` | marker unchanged, listener not reached; finding above |
| The control of the trial | `LEAN=4.15 python3 control.py` in `prototype/prover-model/` | 8 of 8 (it tests the trial's check, not this command) |
| Ten faults of the earlier rounds against this command | a script of the session, not kept | all refused, control accepted |

## Carry-over (the developer decides)
| Item | Where | Proposal of the agent |
|---|---|---|
| Box, judge inside the box, five conditions | `verify.py`, `Judge.lean` | adapt, behind the prover interface |
| Watch on the proof | `watch.py` | adapt; the list of what Lean itself looks at belongs to the prover |
| Messages: place, changes, counterexample | `verify.py`, `floats.py` | adapt |
| Assumptions checked with z3 | `verify.py` | adapt |
| Leaving a broken step out | `verify.py` | adapt; the reading of the proof file is by line and crude |
| Reader of the model | `gen.py` | drop; Plan gets the understood model from the Core |
| Walkthrough | `walkthrough.py` | adopt as accepted cases |

**Decided by:**
**Date:**
