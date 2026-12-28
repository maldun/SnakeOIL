// SPDX-License-Identifier: MPL-2.0
// Lay out a graph with ELK: the graph in ELK's JSON form on standard input, the same graph with
// positions on standard output. Used by tools/snakeoil_diagram.py (REQ-EMC-019).
"use strict";

const path = require("path");
const ELK = require(path.join(__dirname, "elk", "elk.bundled.js"));

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  input += chunk;
});
process.stdin.on("end", () => {
  new ELK()
    .layout(JSON.parse(input))
    .then((graph) => process.stdout.write(JSON.stringify(graph)))
    .catch((error) => {
      process.stderr.write(`ELK: ${error}\n`);
      process.exit(1);
    });
});
