#!/usr/bin/env bash
# Amendment A-63: the four pilot steps (unit-pilot, integrate-pilot, accept-pilot, smoke) become long runs (stage 4)
# with `paths`, so merge_gate.py reuses their pass from an earlier commit when the changes since touch none of
# the paths (src, tools, tests, examples, docs, containers, the lock file, pyproject.toml, ruff.toml,
# pyrightconfig.json). `required_for_merge` is [1, 3, 4]; budget for stage 4 is 1800 s.
#  1. stages.yaml (protected): replaced by staging/a63/stages.yaml (only if it is still the A-62 version).
#  2. implementation-log.md: the entry of A-63 (heading "proposed"; sign it, then set the heading).
# stages.yaml itself is not in `paths`: a later change of a command there needs a run by hand (stated in the entry).
# Run from the repository root:  bash specs/snakeoil/staging/a63/install-a63.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
SD=specs/snakeoil/staging/a63
[ -f stages.yaml ] && [ -f "$SD/stages.yaml" ] || { echo "run from the repository root" >&2; exit 2; }
if ! cmp -s stages.yaml "$SD/stages.yaml"; then
    grep -q "stage: 3, cmd" stages.yaml || { echo "stages.yaml is neither the A-62 nor the A-63 version; nothing changed" >&2; exit 2; }
    cp "$SD/stages.yaml" stages.yaml
fi
python3 - <<'PY'
p = "specs/snakeoil/implementation-log.md"
t = open(p, encoding="utf-8").read()
if "## Amendment A-63" not in t:
    t = t.rstrip("\n") + """

## Amendment A-63 (proposed 2026-12-21, drafted 2026-12-21): the pilot steps are long runs (stage 4) that the merge gate can reuse
- Source: the merge gate counts a step only on the exact commit, so every docs commit (A-62, the goal acceptances) meant a new 12 minute run of all 15 steps.
- Change in `stages.yaml`: `unit-pilot`, `integrate-pilot`, `accept-pilot` and `smoke` move from stage 3 to stage 4 and get `paths` (`src/*`, `tools/*`, `tests/*`, `examples/*`, `docs/*`, `containers/*`, `requirements-dev.lock`, `pyproject.toml`, `ruff.toml`, `pyrightconfig.json`); `required_for_merge` is `[1, 3, 4]` and stage 4 has a budget of 1800 s. The commands are unchanged. `merge_gate.py` reuses a pass of an earlier commit (not older than 7 days, clean tree, CI or `--allow-local`) if no file of `paths` changed since; else it blocks and says which file.
- Not in `paths`: `stages.yaml` and `specs/`. A change of a command in `stages.yaml` does not trigger the rerun by itself; run the stage by hand then. No large check reads `specs/`.
- Installed by `staging/a63/install-a63.sh`.
- Decided by:
- Date:
"""
    open(p, "w", encoding="utf-8").write(t)
PY
python3 "${SKILLS_DIR:-$HOME/.claude/skills}/dev-workflow/scripts/run_stages.py" --stages stages.yaml --dry-run | tail -20
