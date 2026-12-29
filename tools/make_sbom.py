# SPDX-License-Identifier: MPL-2.0
"""Write the bill of materials `sbom.cdx.json` (CycloneDX 1.5) from the lock file and the pins.

Run from the repository root: `python3 tools/make_sbom.py` (add `--check` to compare only).
The licences of the development tools were read from their package metadata on 2026-12-21;
the image is OpenJDK (Eclipse Temurin) on Ubuntu, the licence given is that of the JDK.
"""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LICENCES = {
    "ast-serialize": "MIT",
    "complexipy": "MIT",
    "iniconfig": "MIT",
    "librt": "MIT",
    "mypy": "MIT",
    "mypy-extensions": "MIT",
    "nodeenv": "BSD-3-Clause",
    "packaging": "Apache-2.0 OR BSD-2-Clause",
    "pathspec": "MPL-2.0",
    "pluggy": "MIT",
    "pygments": "BSD-2-Clause",
    "pyright": "MIT",
    "pytest": "MIT",
    "ruff": "MIT",
    "ty": "MIT",
    "typing-extensions": "PSF-2.0",
}
PILOT = "https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation"
RELEASE = "https://github.com/Systems-Modeling/SysML-v2-Release"


def _licence(expression: str) -> list[dict[str, object]]:
    return [{"expression": expression}]


def lock_components(text: str) -> list[dict[str, object]]:
    """The packages of the lock file, with the hashes of their files."""
    found = []
    for name, version, rest in re.findall(
        r"^([A-Za-z0-9_.-]+)==(\S+) \\\n((?:    --hash=\S+(?: \\)?\n?)+)",
        text,
        re.MULTILINE,
    ):
        key = name.lower().replace("_", "-")
        found.append(
            {
                "type": "library",
                "name": key,
                "version": version,
                "scope": "optional",
                "purl": f"pkg:pypi/{key}@{version}",
                "licenses": _licence(LICENCES[key]),
                "properties": [{"name": "snakeoil:use", "value": "development"}],
                "hashes": [
                    {"alg": "SHA-256", "content": h}
                    for h in re.findall(r"sha256:([0-9a-f]{64})", rest)
                ],
            }
        )
    return found


def pinned_components(
    pins: dict[str, str], image: tuple[str, str]
) -> list[dict[str, object]]:
    """The downloaded OMG files and the base image, as pinned."""
    tag = pins["pilot_tag"]
    parts = [
        (
            "SysML-v2-Pilot-Implementation (kernel)",
            tag,
            PILOT,
            "EPL-2.0",
            "kernel_sha256",
        ),
        (
            "SysML-v2-Release (examples)",
            pins["examples_tag"],
            RELEASE,
            "EPL-2.0",
            "examples_sha256",
        ),
    ]
    found: list[dict[str, object]] = []
    for name, version, url, licence, key in parts:
        item: dict[str, object] = {
            "type": "application" if "Pilot" in name else "data",
            "name": name,
            "version": version,
            "scope": "optional",
            "licenses": [{"license": {"id": licence}}],
            "externalReferences": [{"type": "website", "url": url}],
            "properties": [
                {"name": "snakeoil:use", "value": "downloaded, never committed"}
            ],
        }
        if pins.get(key):
            item["hashes"] = [{"alg": "SHA-256", "content": pins[key]}]
        found.append(item)
    base: dict[str, object] = {
        "type": "container",
        "name": "eclipse-temurin",
        "version": image[0],
        "scope": "optional",
        "licenses": _licence("GPL-2.0-only WITH Classpath-exception-2.0"),
        "properties": [{"name": "snakeoil:use", "value": "development image"}],
    }
    if image[1]:
        base["hashes"] = [{"alg": "SHA-256", "content": image[1]}]
    found.append(base)
    return found


def ported_component(examples_tag: str) -> dict[str, object]:
    """The ports of the OMG examples, committed in omg-examples under their own licence."""
    return {
        "type": "data",
        "name": "SnakeOIL ports of the OMG SysML v2 examples",
        "version": examples_tag,
        "scope": "optional",
        "licenses": [{"license": {"id": "EPL-2.0"}}],
        "externalReferences": [{"type": "website", "url": RELEASE}],
        "properties": [
            {
                "name": "snakeoil:use",
                "value": "committed in omg-examples; read by the checks",
            }
        ],
        "pedigree": {
            "ancestors": [
                {
                    "type": "data",
                    "name": "SysML-v2-Release (examples)",
                    "version": examples_tag,
                }
            ],
            "notes": "rewritten into the SnakeOIL dialect; see omg-examples/NOTICE.md",
        },
    }


def build(root: Path = ROOT) -> dict[str, object]:
    """The bill of materials as a CycloneDX document."""
    pins = tomllib.loads((root / "tools/pins.toml").read_text("utf-8"))
    containerfile = (root / "containers/Containerfile").read_text("utf-8")
    image = re.search(
        r"^FROM \S+?:([^@\s]+)(?:@sha256:([0-9a-f]{64}))?", containerfile, re.MULTILINE
    )
    components = lock_components((root / "requirements-dev.lock").read_text("utf-8"))
    components += pinned_components(
        pins, (image.group(1), image.group(2) or "") if image else ("unknown", "")
    )
    components.append(ported_component(pins["examples_tag"]))
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "name": "snakeoil",
                "version": "0.2.0",
                "licenses": [{"license": {"id": "MPL-2.0"}}],
            },
            "properties": [
                {
                    "name": "snakeoil:note",
                    "value": "no runtime dependencies; every component below is for development or checks",
                }
            ],
        },
        "components": components,
    }


def main(arguments: list[str]) -> int:
    """Write the file, or with `--check` report whether it is up to date."""
    target = ROOT / "sbom.cdx.json"
    text = json.dumps(build(), indent=2) + "\n"
    if "--check" in arguments:
        current = target.read_text("utf-8") if target.exists() else ""
        print("up to date" if current == text else "sbom.cdx.json is out of date")
        return 0 if current == text else 1
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target.name}: {len(json.loads(text)['components'])} components")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
