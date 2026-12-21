# Amendment A-48 (proposed 2026-12-20): compare translations and OMG originals as graphs

Draft for maldun. Nothing else is changed by this file: no requirement, test or tool exists
yet. After your decision I stage the tests and the install script (as for A-31), then write
the tool test first.

## Why
maldun, during the review of the Flashlight for B-2 (2026-12-20): the translated model has
extra boxes; the comment box does not matter, but a better automatic check would turn the
SysML models into graphs and see whether they have the same structure.

What exists already (REQ-REF-011 to 013, A-31, A-35, A-36): the pinned pilot resolves both
files, `tools/model_compare.py` compares the resolved elements as a multiset, each with its
owner path. For the OMG ports (TC-REF-014) the original is first edited by the text rewrites
of `tests/helpers/omg_rewrites.toml`, one per deviation, and the edited original must equal
the translation. That check passes for all nine ports (checked 2026-12-20: 9 passed, none skipped, 53 s).

What it does not give you:
1. **The rewrites edit the original to look like the translation.** `action illuminateRegion {`
   becomes `action illuminateRegion : IlluminateRegion; action def IlluminateRegion {`: the
   rewrite already contains the form the translator writes. A wrong form that the rewrite
   shares with the translator passes. A person reviewing for B-2 has to read the rewrites and
   the two files to see what differs.
2. **Names count.** An element without a name, or one the dialect has to name (D-11, the
   redefinitions named `cyl`), needs a rewrite or a name rule.
3. **No picture.** The result is a list of lines.

## Proposal
1. **A graph of a resolved model.** From the pilot's dump (`Dump.java`, as now) build a labelled
   directed graph: a node for each element, labelled by its kind and its attributes without
   the name (direction, composite, position of an end, value of a multiplicity); an edge for
   ownership (the membership wrappers are folded into the edge label) and one for each
   reference (typing, redefinition, subsetting, chaining, connection ends, `satisfy`). A
   reference to an element of the file itself is an edge; a reference to a library element is
   an edge to a leaf named by its library path.
2. **Comparison without names.** Each subtree gets a hash of its kind, attributes, owned
   subtrees and references. Two models are the same when the multisets of subtree hashes are
   equal. Where they are not, the deepest subtrees without a partner are the differences; each
   is reported with its kind, its path and its owner, from either side.
3. **Accepted deviations as patterns, not as text edits.** A deviation of
   `docs/deviations.md` is written as an allowed difference of the graph: which kind of
   subtree may be left over on which side, under which owner (for example D-15: one
   `Documentation` without a name on the translated side; D-7: an `ActionDefinition` with
   the typing of the action usage that uses it; D-16: a `NamespaceImport` of `ScalarValues`).
   Each pattern names its D-number. The check fails for a difference that no pattern covers
   and for a pattern that matched nothing (a stale deviation).
4. **A picture for the review.** For each port, a DOT file of both graphs: the differences in
   red, their owners in orange, the rest grey. The review aid shows only the differing
   subtrees with their neighbours, so a person looks at five boxes and not at the 125 of the
   Flashlight.
5. **Exact confirmation.** Equal hash multisets can in principle hide models that are not
   isomorphic. After the hashes agree, the tool tries to match the nodes pair by pair, in
   the order of the hashes; if the match is not unique (symmetric parts), it says "not
   decided" and the check fails, instead of reporting "same". I expect none of the ten ports
   to be symmetric.

The existing check TC-REF-014 stays; the graph comparison is a second, independent step. If
both agree, a mistake would have to be in the dump itself (`Dump.java`) or in the pilot.

## Proposed requirements
- **REQ-REF-015**: Where a port and its OMG original are present, the SnakeOILSystem shall
  find that the graph of the translation of the port and the graph of the original differ in
  exactly the subtrees that the patterns of the listed deviations allow, and shall report any
  other subtree and any pattern that matched nothing.
- **REQ-REF-016**: When the graph comparison is given two models that differ in an element
  kind, an attribute, an ownership, a reference target, an end position or an element count,
  it shall report the difference; when they differ only in names, or the same set of members
  in another order, it shall report none.

## Proposed test requirements and checks
- **TC-REF-023** (large, stage 3): the nine ports and their fetched originals, the deviation
  patterns; no difference outside the patterns and no unused pattern (skipped with a message
  if the originals are not fetched). Verifies REQ-REF-015.
- **TC-REF-024** (large, stage 3): a model and eight copies, each with one change (a kind, an
  attribute, an owner, a typing target, the position of an end, a removed member, an added
  member, a swapped pair of ends); a difference for each. Verifies REQ-REF-016.
- **TC-REF-025** (large, stage 3): a model and copies with every element renamed, with the
  members reordered, and with an anonymous element named; no difference. Verifies REQ-REF-016.
- **TR-A48-001**: the expected differences of each port are written out in the check from
  `docs/deviations.md`, not taken from the output of the tool; the planted changes are the
  same kind of known answer as in TC-REF-012; the check shows that a pattern that is removed
  makes the check fail.

## Decisions for you
1. **Scope.** (a) a review aid only: the script and the pictures, no requirement, no protected
   file, nothing in the stages; (b) the check above as a second step beside TC-REF-014
   (recommended); (c) the check above instead of the text rewrites, which are then removed
   (smaller, but the first step of A-31 is lost).
2. **Who writes the patterns.** The deviation list is yours and exists. If the patterns are
   written by the agent that also writes the tool, the independence of the second step is
   weaker (the lesson of A-31). Options: you read each pattern against its D-number; or a
   fresh agent writes them from `docs/deviations.md` alone.
3. **Where.** `tools/model_graph.py` (next to `model_compare.py`), patterns in
   `tests/helpers/omg_patterns.toml` (protected), the checks in
   `tests/acceptance/reference/`. The stage `accept-pilot` runs them; `stages.yaml` stays.
4. **Place of the graph code** for the later uses above: `tools/` now, moved to a node of the
   product when a second use appears (recommended), or a module of the reference-check node
   from the start (more work now, no move later).
5. **Dependency.** No new package: the hashing is a few lines of standard library; the pictures
   need `dot` (Graphviz), which is on this machine and only used for the review aid. Say if
   you want `dot` out of the tool and the pictures made from the DOT files by hand.

## Later uses (maldun, 2026-12-20: could the graph be useful for the future, to integrate subsystems more easily?)
Possibly, and this is why the graph is worth building as a part of its own and not as a
side effect of the comparison. These are directions, not part of this amendment, and none is
promised:
- **Integration of nodes.** The decomposition already has one model per node and an interface
  requirement per port. A graph of each node's model would let a check ask whether a parent's
  connection and a child's port have the same shape, before the real children are run
  (the model side of the contract suites of `decomposition`).
- **Composition of models.** Two translated models that share a library or a port definition
  could be joined at their common nodes; the same hashes that tell two subtrees apart tell
  where they are the same.
- **Reverse translation (G-REVERSE) and formal checks (G-CHECK).** A reverse translator is
  tested by comparing the original with the round trip; the graph comparison is that test
  without caring about names or layout. A formal check needs a graph to work on in any case.
- **Changes between versions.** The same comparison between two versions of a model tells which
  subtree changed, and so which requirement's check to re-run.
Because of this, decision 4 below asks where the code lives. A tool in `tools/` is
enough for this amendment; a module in the product (`src/snakeoil/`) belongs to a node and
needs an interface, so I would do that only when a second use exists.

## What I tried (spike, 2026-12-20, not committed)
On the nine dump pairs of the review folder: Flashlight 125 against 130 nodes, differing in 1
original and 5 translated subtrees (the definition `IlluminateRegion`, the typing of the
usage, the import of `ScalarValues` with its library leaf, the documentation); the package name
`Flashlight Example` against `Flashlight` (D-4) is no difference. Examples 2 and 5 are equal;
3, 6, 7 and 9 differ in one or two subtrees; 4 shows the missing name of the documentation
(D-15) and the import; 8 shows the two anonymous redefinitions (D-11) and the import. This
agrees with the table of `manual-tests.md`. The spike has no patterns yet and no exact
confirmation.

## Limits
Equal graphs show that two models have the same structure, not that a deviation is
acceptable: B-2 stays a person's review. The pilot's own resolution is trusted, as before.
The check does not execute behaviour. Only the nine ports with an original, and the reference
files, are covered.

## Cost
My estimate, not measured: a tool of a few hundred lines (the spike has about 170) and its
unit tests (a known graph, a rename, an extra node, a swapped target); the patterns for D-4,
D-7, D-11, D-13, D-15, D-16 and the import of `ScalarValues`; three large checks that need
the pilot's dumps (measured: the 18 large cases take 176 s in a copy, 53 s of that for the existing port check alone). No change to the
translator.

## Decisions taken with the signature (2026-12-20)
maldun signed the entry in `implementation-log.md` without naming other options, so the
recommendations above hold. Any of them can be changed by telling me before the tests are
installed; after that it is an amendment.
1. Scope: (b), a second step beside TC-REF-014; the text rewrites stay.
2. Patterns: written by the agent, each read by maldun against its D-number before approval.
3. Where: `tools/model_graph.py`, `tests/helpers/omg_patterns.toml`, checks in `tests/acceptance/reference/`; `stages.yaml` unchanged.
4. Place of the graph code: `tools/` now, a node of the product when a second use appears.
5. Dependency: standard library; Graphviz `dot` only for the review pictures.

## Prepared (2026-12-20), added after the signature above
- Tool: `tools/model_graph.py` (about 300 lines; the spike had 170) with `tests/unit/test_model_graph.py` (9 fast checks); ruff, strict mypy clean. Graphs by colour refinement over ownership and reference edges, then an exact search for the match ("not decided" if the search is too long); the names of matched elements that differ are listed (`Result.renames`). A chain of features is compared by its parts. Edits `delete` and `inline`, each with a count.
- Staged in `staging/a48/`: `install-a48.sh`, `tests/acceptance/reference/test_model_graph_a48.py` (18 large cases: TC-REF-023 for the nine ports, the same with each edit left out, TC-REF-024 eight planted changes, TC-REF-025 renames and order), `tests/helpers/omg_patterns.toml` (D-16 import of `ScalarValues` in seven ports, the documentation of the Flashlight port (A-18), D-7 inline, D-11 typing; two ports need none), `test-requirements-a48.txt`.
- Dry run in a copy: the script runs twice, the second changes nothing; the 18 large cases pass; `format`, `lint`, `types`, `unit`, `accept`, `integrate`, `node-borders` pass; `trace_check` 0 errors, `model_sync` clean, `decomp_check` 0 errors, `goal_check` unchanged (GL1, GL10, GL11 ×4). The only names that differ between matching elements of the nine pairs are package names (D-4).
- What the large checks found while I built them (all fixed in the tool before this note): names leaked into the label of a reference to a chain of features (renamed copies were different); the original of the review dumps was the rewritten one, not the fetched one.
- Added to the script because the checks of the workflow asked for it: the two requirements are frozen like REQ-REF-011 to 014 (`Frozen: G-MVP`, rows in the Frozen table of `goals/G-MVP/goal.md`; GL5), they carry a `Whole-node` reason, and `decomposition.yaml` (protected) lets step 6 of N-0 decide them.
- Found on the way, outside A-48: `decomp_check` reported an error for REQ-REP-005 of A-45 (a whole-node requirement of N-0 that no step decides); I missed it in the A-45 dry run. The `Whole-node` line of REQ-REP-005 is added in `requirements.md` (commit with this note); the step that decides it (step 1 of N-0, environment) is in the same `decomposition.yaml` patch of `install-a48.sh`. Until it is installed, `decomp_check` shows that one error.
- Needs maldun: `bash specs/snakeoil/staging/a48/install-a48.sh`; then approve REQ-REF-015, REQ-REF-016 and read each edit of `tests/helpers/omg_patterns.toml` against its D-number (decision 2); then the heading patch.
