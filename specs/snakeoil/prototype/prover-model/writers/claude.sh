#!/bin/bash
# A writer of proofs: task on stdin, answer on stdout. `claude.sh sonnet|haiku SEED`
# No tools, no settings, no memory, an empty folder: it knows nothing but the task.
d=$(mktemp -d) && trap 'rmdir "$d"' EXIT && cd "$d" || exit 1
claude -p --model "$1" --safe-mode --tools "" --strict-mcp-config --no-session-persistence --output-format json |
  python3 -c 'import json,sys; a=json.load(sys.stdin); print(a["result"]); u=a["usage"]; print(u["output_tokens"], "tokens,", list(a.get("modelUsage",{})), file=sys.stderr); sys.exit(a["is_error"])'
