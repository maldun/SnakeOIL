#!/bin/bash
# Throwaway: run.sh QUERIES FILE.sysml...  Checks the files with the pinned pilot and evaluates the queries.
here="$(cd "$(dirname "$0")" && pwd)"
pilot="$(cd "$(git -C "$here" rev-parse --git-common-dir)/.." && pwd)/third_party/pilot/2026-09.1"
q="$1"; shift
work="$(mktemp -d -p "${TMPDIR:-/tmp}")"; trap 'rm -r "$work"' EXIT
cp "$here/Eval.java" "$q" "$@" "$work"
files=(); for f in "$@"; do files+=("/work/$(basename "$f")"); done
podman run --rm --network none --memory 4g -v "$pilot:/pilot:ro,z" -v "$work:/work:ro,z" localhost/snakeoil-dev \
  timeout 100 java -Xss64m -cp /pilot/sysml/jupyter-sysml-kernel-0.63.1-all.jar /work/Eval.java /pilot/sysml/sysml.library "${files[@]}" "/work/$(basename "$q")" 2>&1 | grep -v -E "^(Reading|log4j)"
