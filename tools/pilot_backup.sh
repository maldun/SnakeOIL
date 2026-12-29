#!/usr/bin/env bash
# SPDX-License-Identifier: MPL-2.0
# Back up the pinned OMG downloads (pilot kernel zip, release archive) as a container image,
# and restore them into third_party/ from that image.
#
# Usage:
#   tools/pilot_backup.sh build IMAGE            e.g. localhost/snakeoil-pilot
#   tools/pilot_backup.sh push OWNER             build if needed, push to ghcr.io/OWNER, pin
#   tools/pilot_backup.sh restore [IMAGE_REF] [ROOT]
#     IMAGE_REF is IMAGE:TAG or IMAGE@sha256:..., by default backup_image of tools/pins.toml;
#     ROOT defaults to the repository root.
#
# Both directions check the archives against the SHA-256 pins in tools/pins.toml.
# The release archive is pinned by the hash of its decompressed content.
# Restore leaves a folder that already exists untouched. Push records the pushed digest as
# backup_image in tools/pins.toml; commit that change. The package starts private on ghcr.io.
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
  rm -rf "${work}"
  work=""
  echo "built ${image}:${pilot_tag}"
}

# record REF: write REF as backup_image into tools/pins.toml.
record() {
  if grep -q '^backup_image = ' tools/pins.toml; then
    sed -i "s|^backup_image = .*|backup_image = \"$1\"|" tools/pins.toml
  else
    printf '%s\nbackup_image = "%s"\n' \
      "# Private backup of the two archives above (tools/pilot_backup.sh), pinned by digest." \
      "$1" >>tools/pins.toml
  fi
  echo "tools/pins.toml: backup_image = \"$1\""
}

push() {
  local owner="${1,,}" local_image="localhost/snakeoil-pilot" remote digest
  remote="ghcr.io/${owner}/snakeoil-pilot"
  if ! podman image exists "${local_image}:${pilot_tag}"; then
    build "${local_image}"
  fi
  if ! podman login --get-login ghcr.io >/dev/null 2>&1; then
    echo "log in with a token that has the write:packages scope"
    podman login ghcr.io -u "${owner}"
  fi
  podman tag "${local_image}:${pilot_tag}" "${remote}:${pilot_tag}"
  work="$(mktemp -d)"
  trap 'rm -rf "${work}"' EXIT
  podman push --digestfile "${work}/digest" "${remote}:${pilot_tag}"
  digest="$(cat "${work}/digest")"
  if [[ ! "${digest}" =~ ^sha256:[0-9a-f]{64}$ ]]; then
    echo "unexpected digest '${digest}'; tools/pins.toml unchanged" >&2
    exit 1
  fi
  record "${remote}@${digest}"
  echo "pushed; check that the package is private: https://github.com/${owner}?tab=packages"
}

restore() {
  local image="$1" root="${2:-.}" cid
  if [[ -z "${image}" ]]; then
    image="$(pin backup_image)"
  fi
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
  push) push "${2:?GitHub owner of the package}" ;;
  restore) restore "${2:-}" "${3:-}" ;;
  *) sed -n '3,16p' "${script}" >&2; exit 2 ;;
esac
