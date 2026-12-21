# Amendment A-31 (proposed 2026-12-15): check automatically that translations mean the same

Draft for maldun, to follow A-30. Nothing else is changed by this file.

## Why
maldun: when the translator evolves, we should be able to check automatically that the
approach still works, on the syntax tree and not by reading text.

Today the committed expected files (`tests/helpers/golden/`) are compared as text, and they
were made from the writer's own output: they show that the output did not change and that the
pilot accepts it, not that it means what was intended. The model comparison of M-A does that
job, but it is a local, unverified aid (`third_party/manual-tests/`).

## Proposal
1. **Comparison tool** (committed, `tools/`): the pinned pilot resolves two SysML files; their
   resolved models are compared. Layout does not count; order counts only for connection
   ends, flow ends and parameters. Result: equal, or the list of differing elements.
2. **Reference pairs** (committed): for each `examples/corpus_*.pyoil` and the Flashlight
   look-alike, a SysML file written by hand from the intended meaning. A large check requires
   the model of the translation to equal the model of the reference, with no list of
   exceptions.
3. **OMG comparison** (local): the fetched originals, each adjusted by an explicit, committed
   list of rewrites (one per deviation: names, capitals, a definition plus a usage), then
   compared in the same way. Skipped with a message if the originals are not fetched.

## Proposed requirements
- **REQ-REF-011**: For each reference pair, the resolved model of the translation shall equal
  the resolved model of the reference file.
- **REQ-REF-012**: When the comparison is given two models that differ in a name, a type, a
  multiplicity, a specialization, a direction, a connection end or a documentation text, it
  shall report the difference.

REQ-REF-012 is checked with one planted change of each kind. Without it, a comparison that
overlooks something would look like a passing translator.

## Rules that keep it honest
- A reference file is never copied or generated from the translator's output, and its author
  should not be whoever changes the writer. A difference is resolved by deciding which side is
  wrong, not by copying the output into the reference.
- A rewrite rule names its deviation in `docs/deviations.md`.
- Renamed or reworded OMG files are not committed as our own: they stay derived works under
  EPL-2.0. Committing adapted originals in their own EPL-2.0 folder is possible, but reverses
  the earlier "never committed" choice and is not part of this proposal.

## Limits
Equal models do not show that a deviation is acceptable (M-A stays), and behaviour is not
executed. Only forms that have a reference file are covered.

## Decided in chat (maldun, 2026-12-15)
1. A fresh agent writes the reference files. It is given the model files, the rules of the
   dialect (names, deviations) and the SysML standard, but neither the translator's source nor
   any SysML it wrote, and it works outside this repository. maldun reviews the files. It is an
   AI of the same model family, so a shared misreading is possible.
2. The comparison with the OMG originals is a project check; it is skipped with a message if
   they are not fetched.
3. The large check becomes a merge stage. maldun changes `stages.yaml`; the agent stages the
   step.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-15

## Prepared (2026-12-15), added after the signature above
- Requirements REQ-REF-011 to 013 (in `requirements.md`; this numbering replaces the one above),
  TC-REF-011 to 014, TR-A31-001 and 002. Staged: `staging/a31/install-a31.sh`; the tool as
  tried: `staging/a31/trial-tools/`.
- Reference files: the ten translations equal them; no file was adjusted on either side.
- OMG: all nine originals equal the ports after the rewrites in `omg_rewrites.toml`. The tenth
  port (`flashlight_structure`) has no original of its own and is not compared.
- The checks run in the existing stage `accept-pilot`; `stages.yaml` is not changed.

Limits found while preparing:
- The dialect guide given to the reference author (`rules.md`, written by the implementing
  session) names the SysML forms of the derivation part and of several others. There the
  reference confirms that the translator follows the guide, not that the guide is right.
- The rewrite file quotes short lines of the OMG examples (EPL-2.0) in the repository.
- The Flashlight port is compared without its header docstring, which is a note about
  deviations and has no counterpart in the original.
