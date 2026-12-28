#!/usr/bin/env bash
# SPDX-License-Identifier: MPL-2.0
# Link third_party/omg-ports to the committed ports in omg-examples, where the tests read them.
# Usage: tools/link_examples.sh
# A folder that is already there is replaced only if its .pyoil files match the committed ones.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

readonly link="third_party/omg-ports"
readonly target="../omg-examples"
# Where the ports were before 2026-12-28; a link to it is replaced.
readonly old_target="../examples/omg"

mkdir -p third_party
if [[ -L "${link}" ]]; then
  if [[ "$(readlink "${link}")" == "${target}" ]]; then
    echo "${link} already links to ${target}"
    exit 0
  fi
  if [[ "$(readlink "${link}")" != "${old_target}" ]]; then
    echo "${link} links elsewhere ($(readlink "${link}")); remove it by hand" >&2
    exit 1
  fi
  rm "${link}"
fi
if [[ -e "${link}" ]]; then
  if ! diff -r -x LICENSE -x NOTICE.md "${link}" omg-examples >/dev/null; then
    echo "${link} differs from omg-examples; nothing changed:" >&2
    diff -r -q -x LICENSE -x NOTICE.md "${link}" omg-examples >&2 || true
    exit 1
  fi
  rm -r "${link}"
fi
ln -s "${target}" "${link}"
echo "${link} -> ${target}"
