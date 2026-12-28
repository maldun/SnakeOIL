# ELK for the drawing of the Emacs mode

`elk.bundled.js` is the file `lib/elk.bundled.js` of the npm package `elkjs` 0.12.2, unchanged:
the Eclipse Layout Kernel compiled to JavaScript (https://github.com/kieler/elkjs). Licence:
EPL-2.0 or GPL-3.0-or-later, see `LICENSE.md`. It is used only by `tools/snakeoil_diagram.py`,
run with Node, to place the boxes and route the lines of `snakeoil-draw` (REQ-EMC-019).

- Package: `npm pack elkjs@0.12.2`, integrity
  `sha512-YC42gyUwsOeKWB/EVTr1abEnNhDEoz+qeLshCBufNW0qrJPcxk+/s1lih4Sbke4BOgjficJGvJ2D9jL/QTC/ew==`,
  checked against the registry on 2026-12-28.
- File: SHA-256 `f17e0d78eb2b7262907c4503376399f75a4c6e78cfbc6ad677c94a3def5cd54c`, the value of
  `elkjs_sha256` in `tools/pins.toml`.

To update it: take the file from a newer package, check its integrity, change the version and both
hashes here and in `tools/pins.toml`, run `python3 tools/make_sbom.py`.
