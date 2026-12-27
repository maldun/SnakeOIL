#!/bin/bash
# check.sh: compiles the library and the four rounded claims with Lean 4.15 and its Mathlib, in a temporary folder
set -eu
H=$(cd "$(dirname "$0")" && pwd); L=${PROVER_LIBS:?folder with lean-4.15.0 and mathlib-4.15.0}; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cp "$H"/Rounding.lean "$H"/RoundedNewton.lean "$H"/../../prototype/prover-model/lean415/Iteration.lean "$T"
P=$(echo "$T" "$L"/mathlib-4.15.0/.lake/build/lib "$L"/mathlib-4.15.0/.lake/packages/*/.lake/build/lib | tr ' ' :)
cd "$T"
for m in Iteration Rounding RoundedNewton; do LEAN_PATH=$P "$L"/lean-4.15.0/bin/lean -o $m.olean $m.lean; done
