#!/usr/bin/env bash
# Runs the seven outcomes of round 07 and says what to look at. It gives no verdicts.
# Usage: check.sh [1-7 ...]   (no argument: all seven)
# VENV names another virtual environment.

set -uo pipefail

TRY_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(git -C "${TRY_DIR}" rev-parse --show-toplevel)"
VENV="${VENV:-${ROOT}/../../../.venv}"
BASE_COMMIT="75d1076" # the translator before this run
WORK="$(mktemp -d)"
readonly TRY_DIR ROOT VENV BASE_COMMIT WORK
trap 'rm -rf "${WORK}"' EXIT
cd "${ROOT}" || exit 2
[[ -x "${VENV}/bin/python" ]] || { echo "no Python in ${VENV}; set VENV" >&2; exit 2; }

# translate <source tree> <model> <output>: prints the messages, returns the exit code.
translate() {
  PYTHONPATH="$1/src" "${VENV}/bin/python" -m snakeoil translate "$2" -o "$3" 2>&1
}

# through_overlay <source tree> <model> <folder>: the intended route of an overlay model.
# The overlay runs on a copy of the model's folder, then the plain model is translated.
through_overlay() {
  local copy="$3/model" name
  name="$(basename "$2" .pyoil)"
  cp -r "$(dirname "$2")" "${copy}"
  rm -f "${copy}"/*.pure.pyoil
  PYTHONPATH="$1/src" "${VENV}/bin/python" -P -m snakeoil.overlay "${copy}/${name}.pyoil" </dev/null 2>&1 ||
    return
  translate "$1" "${copy}/${name}.pure.pyoil" "$3/out.sysml"
}

pilot() {
  PYTHONPATH="${ROOT}/src" "${VENV}/bin/python" -m snakeoil.refcheck check "$1" 2>&1
}

# block <file> <id>: the requirement definition with that id.
block() {
  sed -n "/requirement def <'$2'>/,/^    }/p" "$1"
}

title() {
  printf '\n=== %s\nLook for: %s\n\n' "$1" "$2"
}

oc1() {
  title "OC-1 short and long form" "the two differ only in id and name"
  translate "${ROOT}" "${TRY_DIR}/forms.pyoil" "${WORK}/forms.sysml" >/dev/null
  block "${WORK}/forms.sysml" R1
  block "${WORK}/forms.sysml" R2
}

oc2() {
  title "OC-2 several conditions" "one 'require constraint' each, the case before 'implies'"
  translate "${ROOT}" "${TRY_DIR}/clock.pyoil" "${WORK}/clock.sysml" >/dev/null
  block "${WORK}/clock.sysml" R2
}

oc3() {
  title "OC-3 stricter versions" "':>' and the new limit; the pilot says ACCEPTED"
  translate "${ROOT}" "${TRY_DIR}/clock.pyoil" "${WORK}/clock.sysml" >/dev/null
  block "${WORK}/clock.sysml" R3
  block "${WORK}/clock.sysml" R4
  pilot "${WORK}/clock.sysml"
}

oc4() {
  title "OC-4 typical mistakes" "a place and a reason per mistake; nothing written"
  translate "${ROOT}" "${TRY_DIR}/mistakes.pyoil" "${WORK}/mistakes.sysml"
  echo "exit code: $?"
  if [[ -e "${WORK}/mistakes.sysml" ]]; then
    echo "a result file WAS written"
  else
    echo "no result file was written"
  fi
}

oc5() {
  title "OC-5 misspelt part name, without the translator" "mypy names 'limt' and its line"
  cp "${TRY_DIR}/typo.pyoil" "${WORK}/typo_model.py"
  MYPYPATH="${ROOT}/src" "${VENV}/bin/mypy" --strict --cache-dir "${WORK}/mypy" \
    "${WORK}/typo_model.py"
  echo "ruff (a style check, it does not know the members of a part):"
  "${VENV}/bin/ruff" check --config "${ROOT}/ruff.toml" "${WORK}/typo_model.py"
}

oc6() {
  title "OC-6 the examples give the same results" "'same' everywhere; differences are printed"
  local model old new route total=0 differing=0
  mkdir "${WORK}/base"
  git archive "${BASE_COMMIT}" src | tar -x -C "${WORK}/base" || return
  while IFS= read -r model; do
    total=$((total + 1))
    rm -rf "${WORK}/old" "${WORK}/new"
    mkdir "${WORK}/old" "${WORK}/new"
    route=translate
    if [[ "${model}" == examples/overlay_* ]]; then
      route=through_overlay
    fi
    if [[ "${route}" == translate ]]; then
      translate "${WORK}/base" "${model}" "${WORK}/old/out.sysml" >"${WORK}/old.txt"
      old=$?
      translate "${ROOT}" "${model}" "${WORK}/new/out.sysml" >"${WORK}/new.txt"
      new=$?
    else
      through_overlay "${WORK}/base" "${model}" "${WORK}/old" >"${WORK}/old.txt"
      old=$?
      through_overlay "${ROOT}" "${model}" "${WORK}/new" >"${WORK}/new.txt"
      new=$?
    fi
    sed -i "s|${WORK}/old/|OUT/|g" "${WORK}/old.txt"
    sed -i "s|${WORK}/new/|OUT/|g" "${WORK}/new.txt"
    if [[ "${old}" == "${new}" ]] &&
      cmp -s "${WORK}/old.txt" "${WORK}/new.txt" &&
      diff -rq "${WORK}/old" "${WORK}/new" >/dev/null; then
      if [[ "${route}" == translate ]]; then
        echo "same       ${model}"
      else
        echo "same       ${model} (through the overlay)"
      fi
    else
      differing=$((differing + 1))
      echo "DIFFERENT  ${model} (exit code ${old} before, ${new} now)"
      diff "${WORK}/old.txt" "${WORK}/new.txt"
      diff -r "${WORK}/old" "${WORK}/new"
    fi
  done < <(find examples -name '*.pyoil' | sort)
  echo "${differing} of ${total} examples differ"
}

oc7() {
  title "OC-7 helper functions" "'third' is unsafe code that remains, 'half' is left out"
  translate "${ROOT}" "${TRY_DIR}/clock.pyoil" "${WORK}/clock.sysml" |
    grep -E "'(third|half)'"
}

if (($# == 0)); then
  set -- 1 2 3 4 5 6 7
fi
for number in "$@"; do
  if [[ "${number}" =~ ^[1-7]$ ]]; then
    "oc${number}"
  else
    echo "no outcome ${number}: give 1 to 7" >&2
    exit 2
  fi
done
