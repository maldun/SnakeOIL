# Proposal: IF-002 v5 (structure forms of slice 7)

For maldun: apply to the protected `contracts/IF-002-structure-model.md` (title `v5`) when the acceptance tests of slice 7 are installed. Written 2026-11-29. All additions have defaults, so v4 tests keep passing (stage rule of REQ-RDR-014).

Rows to change or add in the table:

| Type | Fields |
|---|---|
| PartDef | add: abstract: bool (default False, v5); general_types: list[str] (default empty, v5; part class names in source order) |
| PartUsage | add: reference: bool (default False, v5); lower: int and upper: int or None (v5; the multiplicity, default 1 and 1 meaning none written; `Many[P]` is 0 and None, written `[*]`); subsets: str or None (v5; the member name as written in the source); redefines: str or None (v5; the member name as written in the source) |
| AttributeType | add: members: list[AttributeDef] (default empty, v5; the attribute usages of the attribute definition; a `default` is kept as in a part) |
| NestedPart | unchanged (a nested class has no bases, no multiplicity) |

Rules added: a general type names a part class of the model; `subsets` names a part member of the same class, `redefines` a part member of a general type (the reader checks both, REQ-SRD-068, REQ-SRD-070); `lower <= upper`; the type of an AttributeDef may be an attribute definition of the model (REQ-SRD-060). Writer: names are camel-cased by the writer, as for all other names.

Note on the existing error (REQ-SRD-063, REQ-SRD-064): the reader message `unsupported: 'X' derives from the part 'Y'` (`reader/structure.py`, `classify`) disappears. No protected test asserts it; the free unit test `tests/unit/test_verification_findings_slice2.py::test_f4_classes_the_reader_cannot_use_are_reported` (cases "subclass of a part" and "several bases") must be changed in task T-36.
