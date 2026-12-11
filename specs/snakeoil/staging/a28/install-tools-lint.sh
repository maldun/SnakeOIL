#!/usr/bin/env bash
# F-A6 (4) of verification-report-a26.md: `tools/` joins the steps format, lint and types.
# Run by maldun from the repository root; a second run changes nothing.
set -euo pipefail
sed -i \
  -e 's#"\.venv/bin/ruff format --check src tests"#".venv/bin/ruff format --check src tools tests"#' \
  -e 's#"\.venv/bin/ruff check src tests"#".venv/bin/ruff check src tools tests"#' \
  -e 's#"\.venv/bin/mypy src"#".venv/bin/mypy src tools"#' \
  stages.yaml
grep -nE "id: (format|lint|types)," stages.yaml
