# Amendment A-55 (proposed 2026-12-21): the translation keeps what a reverse translation needs (FR-8)

Sign with: M-x requirement-sign

Status: Draft

Updated 2026-12-21 after A-57 and A-58 (installed, commit `55ef4d7`): the snake-to-camel conversion and the
derived usage names are gone, so one of the two real losses and the derived-name rows of this draft no
longer exist (see "After A-57 and A-58"). The proposal below is otherwise unchanged.

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a55/`: the requirements, their test cases, the protected checks) and a dry run, as for
A-52. No reverse translator is built by this amendment; G-REVERSE stays "later".

## Why
FR-8 (translate SysML back into the language) is "later per owner" and listed under "Won't (this
time)" in `requirements.md`. The core language may still change before then. What can be fixed
now is the property that makes a reverse direction possible at all, so that the forward direction
does not lose information by accident.

Two properties are easy to confuse:
- **Reproducible** (NFR-2, REQ-REP-001, REQ-STR-042): the same model gives the same SysML text,
  byte for byte. The writer already satisfies this.
- **Recoverable** (new): different models give different SysML text, except for spellings that
  the language names as equal. A writer can be reproducible and still lossy, for example when
  two spellings of one construct both turn into the same text and nothing says which one is the
  canonical form.

A reverse translator needs the second property. Without it, round trip equality
(`pyoil -> sysml -> pyoil -> sysml`) cannot be a test.

## What I measured
Step 1 (2026-12-21), read-only; details and the probe scripts in
`staging/a55/step1-result.md`. 100 pairs of spellings and a mutation sweep of the 14 examples
(848 one-step changes of the meaning):
- **Real losses: two.** (1) Python names that meet in SysML: `max_safe` and `maxSafe` both give
  `maxSafe` (also `a__b` / `aB`); the writer already rejects both in one scope, so only the
  Python spelling is lost. **Removed by A-57** (names are written as they are). (2) `*/` inside a
  comment or docstring is written as `* /`. **Still open.**
- **29 pairs of spellings with the same text** (candidates for the table): number forms, quote
  styles, `Many[C, Literal[4]]` against `[4, 4]`, `@public`/`@abstract` order, docstring layout,
  `pass` against `...`, imports (the reader needs none of them), `@staticmethod` on state
  actions, order inside a requirement, `lambda` against `def`, redundant parentheses, chained
  comparisons.
- **The sweep found no further loss:** no change of a constant, comparison, operator, direction,
  keyword or call argument went unseen (57 of 848 mutants gave the same text, all imports,
  `@staticmethod` or order inside a requirement or state).
- Not covered: packages with aliases, derivations, actions and states in depth; hiding and
  captured names; a rename sweep over all names.

## After A-57 and A-58
- **Gone:** the conversion of underscores (`max_safe` / `maxSafe`, `a__b` / `aB`, the digit exception of
  A-22), the first-letter rule for derived usage names (`Lamp` / `lamp`, `SnakeGame` / `snakeGame`) and the
  camel-cased package name. Names in the SysML text are the names of the model. The rows of this draft
  that listed them as losses or as spellings of the table are void; the re-run of the probe will show the
  rest.
- **What is generated now, and how a reverse translation recognises it (by structure, not by decoding):**
  1. a port definition `<Owner>_<port>_Port` (A-57): a port definition with one directed feature, used by
     exactly one port usage of that owner;
  2. the subject reference `ref _<Class> : <Class>;` of a state machine (A-58): a leading `_` and the name
     of its type;
  3. the subject parameter `<Class>_unconstrained` of a requirement without constraint (A-58, REQ-RQR-020).
  These are one-to-one: the writer reports a definition that would have the same name as another one
  (REQ-SWR-015), so a user class `Heater_power_on_Port` cannot meet a generated port definition silently.
- **The one error that remains by design (A-57, decision 2):** SysML keeps elements of different kinds apart
  that have the same name (a state machine `Lamp` and a part `Lamp`); a Python scope cannot. A reverse
  translation of such a model reports an error that it cannot be turned into SnakeOIL (a requirement of
  G-REVERSE, not of this amendment).
- **The comparison with the originals** (`tools/model_names.py`, REQ-CHK-017) goes in one direction only
  (names of a translation into the style of the originals). It is not a reverse translation and the
  reverse translator must not use it.

## Proposal
1. **Measure (done, see above; no change to the product).** A throwaway probe in `staging/a55/probe/`: for each
   construct of the reader, write spelling variants (order of keyword arguments, `[1]` against
   `[1..1]`, an alias import, optional decorators with defaults, and so on), translate both, and
   list the pairs with identical SysML text. Result: a table of lossy spots for you to read.
2. **Two requirements** (Draft, parent FR-8, group 8 "Reproducibility and environment"):
   - **REQ-REP-007** (draft text): *The SnakeOILSystem shall write SysML text from which the
     model is determined up to the spellings of the spelling table: two model files that give the
     same SysML text differ only in such spellings.*
   - **REQ-REP-008** (draft text): *The SnakeOILSystem shall list, in the language reference,
     every pair of spellings that give the same SysML text, with the canonical spelling of each
     pair.*
3. **Test cases and checks** (names proposed, numbers when staged): a check that translates a
   corpus of spelling variants and compares their SysML text (variants of one pair: equal;
   models that differ in a meaning: different), and a check that every pair found by the probe
   is in the table. Both are protected checks and are staged for you; none changes a check that
   exists.
4. **Where the table lives:** `docs/` (the language reference), generated or checked against the
   probe so it cannot drift.

## Decisions (my recommendation first; if you sign without a remark, the recommendations are taken)
1. **Parent.** FR-8, as you asked (recommended). Consequence: `requirements.md` lists FR-8 under
   "Won't (this time)", so the two requirements sit under a requirement that is not in this
   iteration. The "Won't" line is changed to say that FR-8 is prepared, not built (the text of
   the requirement does not change).
2. **IDs.** REQ-REP-007 and REQ-REP-008 in group 8 (recommended), or a new group
   "Reversibility" with REQ-REV-001 and 002 (clearer to find, one more group in the table).
3. **What is a loss.** A (recommended): only differences in the meaning of a model count; a
   difference in the layout of the `.pyoil` file or in a `#` comment is not a loss (the comment
   does not reach the SysML text, a consequence of DR-2). B: comments also count; the writer
   would have to carry `#` comments into SysML comments, which changes the output of every
   example.
4. **Canonical spelling.** The language picks one spelling per pair (recommended), or the
   table only lists the pairs and the reverse translator picks later. The first keeps the
   decision with you now.
5. **Lossy spots that the probe finds.** Each one gets your decision: remove the second
   spelling from the language, make the writer write a difference, or accept it and list it in
   the table. I do not change the writer without it. After A-57 and A-58 one real loss is left, `*/` in
   a comment or docstring (`* /`); the spellings of the table are as measured (29 pairs).

## What this does not settle
- Whether G-REVERSE reads only SysML that SnakeOIL wrote, or any SysML. This amendment is
  needed in both cases and decides neither.
- The parser of the reverse direction (own, or the pilot's resolved model, as `tools/Dump.java`
  has it).
- The order of work against the open list of the handover (REQ-CHK-013, the M-findings, CI,
  the merge). This amendment waits for them unless you say otherwise. A-57 and A-58 (the hardening
  that it depended on) are done; steps 2 to 4 may follow when you say.

## Cost (estimates)
Step 1: a script of about 100 lines and a table; about a session. Steps 2 to 4: two requirement
items, two test cases, one install script as for A-52 (smaller: no code in `src`), unless the
probe finds a lossy spot that you want fixed in the writer.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21
