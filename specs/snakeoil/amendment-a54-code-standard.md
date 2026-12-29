# Amendment A-54 (proposed 2026-12-21): the code follows the standard of the workflow (M-5)

Draft for maldun. This file changes nothing. After your decision I do the work in the steps
below, one commit per step, and each step ends with all fast checks, ruff, strict mypy and (for
steps 3 and 4) the pilot stages green. No step changes behaviour: it moves constants and splits
functions, and the 1209 fast checks and 51 + 13 + 18 + 6 pilot checks are the guard.

## Why
`verification-report-g-mvp-4.md`, M-5. The standard (`dev-workflow/references/language-standards.md`):
ruff, pyright, ty, complexipy, `constants_check.py`, configuration in protected files, a failed
check fixed in the code and not by loosening the configuration.

## Measured 2026-12-21 (`constants_check.py --src src`, run again)
| Check | Result |
|---|---|
| `constants_check` | 57 lines, 56 errors: 43 C1 (a module constant outside a constants module; 12 of them in the generated `writer/library_features.py`), 13 C4 (magic numbers; 7 in `support/rendering.py`) |
| `complexipy` (limit 12) | 15 functions above 12 (report 4); ruff C901 limit is 10, the workflow asks 8 |
| `pyright` | 2 errors (`reader/derivations.py:43`, `writer/derivations.py:95`) |
| `ty` | 3 diagnostics (marker attributes in `vocabulary.py:262, 274`) |
| Configuration | no `ruff.toml`, no `pyrightconfig.json`, no `CLAUDE.md` naming the standard |
pyright, ty and complexipy are not installed here; step 1 installs them outside the repository.

## Steps
1. **Types.** Fix the 2 pyright errors in the code. For the 3 ty diagnostics, make the marker
   attributes visible to the checkers (a `Protocol` or `setattr` helper) instead of `type: ignore`.
2. **Constants** (C1, C4). One constants module per package, next to its users, so node borders
   stay as they are: `snakeoil/constants.py` (diagnostics, translate), `support/constants.py`,
   `reader/constants.py`, `writer/constants.py`, `refcheck/constants.py`, `lib/constants.py`.
   Each constant is `Final`; lists, dicts and sets become `tuple`, `frozenset`, `MappingProxyType`
   (C2, C3). Magic numbers get names. `writer/library_features.py` is generated: the generator
   `tools/probe_library_features.py` writes the sets into `writer/library_constants.py` instead,
   and the check `test_library_features.py` follows. Tests that import a moved name
   (`RESERVED_NAMES`, `KINDS`, `USAGE`, `FAILED`, `PLACES`; seven files) are protected or unit
   tests: the protected ones need a staged patch from you.
3. **Complexity.** The 15 functions above 12 are split into helpers, worst first
   (`PackageReader.from_import` 20, `assignment` 16, `ActionReader.parameter` 15). Then the limit in
   ruff is lowered to 8 and what is still above is split too.
4. **Configuration and gates.** `ruff.toml` and `pyrightconfig.json` (protected), a `CLAUDE.md`
   naming the standard, and the steps `constants`, `complexity`, `pyright`, `ty` in `stages.yaml`
   (protected, staged for you). The pyproject ruff settings move into `ruff.toml`; the ruff `S`
   rules are enabled (the two bandit Medium findings are harmless and get a logged reason each).

## Decisions
1. Per-package constants modules as above (recommended), or one `snakeoil/constants.py` for all
   (simpler, but the writer would import from the reader's neighbours: a node border question).
2. Complexity limit 8 as the workflow asks (recommended), or 10 as now.
3. Order of work: 1, 2, 3, 4, each step its own commit; you sign this entry once, the protected
   patches of steps 2 and 4 are staged for you to run.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-28
