#!/usr/bin/env bash
# Highest used number of each ID family on all branches (see specs/snakeoil/id-registry.md).
# Run from any checkout: tools/id_scan.sh
set -euo pipefail
family='(A|T|HR|VAL|FB|KI|NFR|REQ-[A-Z]+|TC-[A-Z]+|TR-[A-Z]+)'
for ref in $(git for-each-ref --format='%(refname:short)' refs/heads refs/remotes | grep -v -e '^origin$' -e '/HEAD$'); do
  git grep -hoE "\\b${family}-[0-9]+\\b" "${ref}" -- specs tests src |
    awk -v ref="${ref}" -F- '{n=$NF; f=$0; sub(/-[0-9]+$/, "", f); print f, n, ref}'
done | sort -k1,1 -k2,2nr | awk '!seen[$1]++ {printf "%s-%d  next free %d  (%s)\n", $1, $2, $2 + 1, $3}'
