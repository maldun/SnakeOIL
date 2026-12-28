#!/usr/bin/env bash
# SPDX-License-Identifier: MPL-2.0
# Back up the pinned OMG downloads (pilot kernel zip, release archive) as a container image,
# and restore them into third_party/ from that image.
#
# Usage:
#   tools/pilot_backup.sh build IMAGE            e.g. ghcr.io/OWNER/snakeoil-pilot
#   tools/pilot_backup.sh restore IMAGE_REF [ROOT]
#     IMAGE_REF is IMAGE:TAG or IMAGE@sha256:...; ROOT defaults to the repository root.
#
# Both directions check the archives against the SHA-256 pins in tools/pins.toml.
# The release archive is pinned by the hash of its decompressed content.
# Restore leaves a folder that already exists untouched.
set -euo pipefail
script="$(realpath "${BASH_SOURCE[0]}")"
readonly script
cd "$(git rev-parse --show-toplevel)"

readonly kernel_url="https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/releases/download"
readonly release_url="https://github.com/Systems-Modeling/SysML-v2-Release/archive/refs/tags"

pin() {
  local value
  value="$(sed -n "s/^$1 = \"\(.*\)\"\$/\1/p" tools/pins.toml)"
  [[ -n "${value}" ]] || { echo "no $1 in tools/pins.toml" >&2; exit 1; }
  echo "${value}"
}

# Assigned before readonly, so that a missing pin stops the script.
pilot_tag="$(pin pilot_tag)"
examples_tag="$(pin examples_tag)"
kernel_zip="$(pin kernel_zip)"
kernel_sha256="$(pin kernel_sha256)"
examples_sha256="$(pin examples_sha256)"
readonly pilot_tag examples_tag kernel_zip kernel_sha256 examples_sha256
readonly release_tar="SysML-v2-Release-${examples_tag}.tar.gz"

# The scratch folder of build or restore; global, because the EXIT trap reads it.
work=""

# check FOLDER: both archives in FOLDER have their pinned hashes.
check() {
  local kernel release
  kernel="$(sha256sum "$1/${kernel_zip}" | cut -d' ' -f1)"
  release="$(gzip -dc "$1/${release_tar}" | sha256sum | cut -d' ' -f1)"
  if [[ "${kernel}" != "${kernel_sha256}" ]]; then
    echo "${kernel_zip} has SHA-256 ${kernel}, the pin is ${kernel_sha256}" >&2
    exit 1
  fi
  if [[ "${release}" != "${examples_sha256}" ]]; then
    echo "${release_tar} (decompressed) has SHA-256 ${release}, the pin is ${examples_sha256}" >&2
    exit 1
  fi
  echo "both archives match tools/pins.toml"
}

build() {
  local image="$1"
  work="$(mktemp -d)"
  trap 'rm -rf "${work}"' EXIT
  mkdir "${work}/archives"
  curl -fsSL --retry 3 -o "${work}/archives/${kernel_zip}" \
    "${kernel_url}/${pilot_tag}/${kernel_zip}"
  curl -fsSL --retry 3 -o "${work}/archives/${release_tar}" \
    "${release_url}/${examples_tag}.tar.gz"
  check "${work}/archives"
  podman build -f containers/Containerfile.pilot-backup \
    --label "snakeoil.pilot_tag=${pilot_tag}" \
    --label "snakeoil.examples_tag=${examples_tag}" \
    -t "${image}:${pilot_tag}" "${work}"
  echo "built ${image}:${pilot_tag}"
}

restore() {
  local image="$1" root="${2:-.}" cid
  work="$(mktemp -d)"
  trap 'rm -rf "${work}"' EXIT
  cid="$(podman create "${image}" /none)"
  podman cp "${cid}:/archives/." "${work}/"
  podman rm "${cid}" >/dev/null
  check "${work}"

  local pilot="${root}/third_party/pilot/${pilot_tag}"
  if [[ -d "${pilot}/sysml" ]]; then
    echo "${pilot} exists, left as it is"
  else
    mkdir -p "${pilot}"
    unzip -q "${work}/${kernel_zip}" -d "${pilot}"
    echo "restored ${pilot}"
  fi

  local examples="${root}/third_party/omg-examples/${examples_tag}"
  if [[ -d "${examples}" ]]; then
    echo "${examples} exists, left as it is"
  else
    mkdir -p "${examples}"
    tar -xzf "${work}/${release_tar}" --strip-components=1 -C "${examples}"
    echo "restored ${examples}"
  fi
}

case "${1:-}" in
  build) build "${2:?image name, e.g. ghcr.io/OWNER/snakeoil-pilot}" ;;
  restore) restore "${2:?image reference}" "${3:-}" ;;
  *) sed -n '3,13p' "${script}" >&2; exit 2 ;;
esac
