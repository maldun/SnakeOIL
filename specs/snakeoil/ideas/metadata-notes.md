# Notes: SysML metadata in SnakeOIL

2026-12-28, written by the agent on maldun's request. No requirements yet.

## Wish
SnakeOIL should support SysML v2 metadata: define it, attach it to elements, translate it.

## Why
The goal of the verification marks has decided to write `@unsafe` and `@verify` as metadata (`@Unsafe`, `@ProofRequired`,
OPEN-MARK-001 on `goal/verification-marks`, confirmed). That needs this support.

The records of the development workflow (project SnakeOILSalesmanSkill: open points, gaps, must-haves, evidence, the gate) are
no reason any more. They first were classes deriving from `Part`, so that an open question became a `part def`; since
2026-12-28 they are data in a file `meta.pyoil` beside the model, which names each element by its path or ID. The model holds
only the model. Should they one day be shown in SysML, they could be exported as `ModelingMetadata::Issue` and its kin, but
nothing waits for that.

## What is there already (checked 2026-12-28)
Nothing that supports metadata.

| Looked at | Found |
|---|---|
| `src/` of all local branches | `metadata` and `meta` only in the list of SysML reserved words (`support/constants.py`) |
| vocabulary of `snakeoil` | no class or decorator for metadata |
| translate `class Issue(Metadata)` | error: unsupported base class |
| translate a decorator of one's own on a part | error: the decorator is not defined |

On the SysML side: the standard library `ModelingMetadata` (in `third_party/omg-examples/.../Domain Libraries/Metadata/`) has
`StatusInfo`, `Rationale`, `Issue` and `Refinement`. Training lessons 39 to 41 show metadata, filtering and semantic metadata. That
the pilot accepts `@Unsafe` and `@ProofRequired` is noted at OPEN-MARK-001; not tried again for this note.

## Open
- The form in Python: a base class `Metadata`, and how it is attached to an element (a decorator reads well for classes and
  functions; for members and connections something else is needed).
