# SnakeOIL: notes for the coding assistant

SnakeOIL (Snake Outcome and Intent Language) is a Python dialect (`.pyoil` files) that compiles into SysML v2 text. The workflow is the
seven-phase `dev-workflow` (plan first, test first, fresh-agent verification, the owner signs the
gates). Start with `specs/snakeoil/handover.md`. The owner is called "maldun" in documents.

## Code standard (A-54)
The code follows the established standard of its language, enforced by that ecosystem's tools. A
failed check is fixed in the code, never by loosening a configuration or suppressing a finding
without a reason that maldun has approved (a reason is written next to the `noqa` and logged).

| Language | Standard | Formatter | Checks | Configuration (protected) |
|---|---|---|---|---|
| Python 3.12 | PEP 8, PEP 257, PEP 484 | `ruff format` | `ruff check` (incl. `C901` limit 8 and the bandit rules `S`), `mypy --strict`, `pyright`, `ty`, `complexipy` limit 8 (src and tools), `constants_check.py` | `ruff.toml`, `pyrightconfig.json`, `pyproject.toml` (mypy) |
| Java (`tools/*.java`) | Google Java Style | none yet | the pilot's compiler | none |
| Shell | Google Shell Style Guide | none yet | `bash -n` | none |
| Emacs Lisp (`tools/emacs`) | the Emacs Lisp conventions | `emacs` indentation | byte-compile | none |

Python rules that the checks enforce:
- Constants live in constants modules (`constants.py`, `*_constants.py`) of `src/snakeoil/` and are
  `Final` and immutable; the modules of the reader and the writer are in `support/` (node borders).
- Functions stay at complexity 8 or less (`complexipy`, ruff `C901`).
- No `type: ignore`; a marker attribute is set with `_mark` in `vocabulary.py`.
- `assert` may narrow a type for mypy (`S101` is off); other bandit findings need a reason.

The checkers are pinned with hashes in `requirements-dev.lock`. The stages are in `stages.yaml`
(`format`, `lint`, `types`, `pyright`, `ty`, `constants`, `complexity`, `node-borders`, and the
test steps); run them with `python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml`.

## Protected material
`tests/acceptance`, `tests/helpers`, `tests/smoke`, `tests/integration`, `stages.yaml`,
`decomposition.yaml`, `plausibility.yaml`, `deferred.md`, `test-requirements.md` and `.claude/**` are
denied to agent edits. A change is staged in `specs/snakeoil/staging/<name>/` with an install script
that maldun runs from the repository root. Approved, Verified and Validated are set by people only.

## Working rules
- Models (maldun, 2026-12-22): **thinking on Opus, implementing on Sonnet**, and Opus sparingly.
  Opus: Explore (research, discussion, goals, top-level spec, overall architecture), the judgement in
  Verify, and Validate. Sonnet: all of Plan (high-level spec, low-level spec, detailed architecture,
  tests, task plan), all building of code, prototype runs included, Commit and Deploy. An agent started
  for a piece of work gets that model; the session's own model is switched by maldun with `/model`, so
  say so when a change of work needs it.
- Test first: a bug gets a failing regression test in `tests/unit/` before the fix.
- Commit phase of every goal: update `docs/roadmap.md` (the state of the step, its preview, the date
  at the top) and the table "Vision" in `README.md`, so that both match what is on `main`. Add new
  sources (tools, papers, standards) to `docs/bibliography.md`, and say whether they were used, tried or
  only read about.
- Commit by path, never `git commit -am`; commit messages end with the Co-Authored-By line.
- No `git stash` or `git checkout` in the working tree.
- Worktrees go under `.claude/worktrees/<name>` (ignored by git), never beside the project folder
  (maldun, 2026-12-22). Start the session inside the worktree: from the project root the deny rule for
  `.claude/**` also covers the files of a worktree.
- Use `.pyoil` for model files (not `.pyio`).
