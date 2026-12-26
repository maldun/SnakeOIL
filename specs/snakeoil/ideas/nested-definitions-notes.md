# Notes: nested definitions (namespaces)

Status: wanted by maldun (2026-12-26), **not planned yet**: no goal, no requirement, no amendment.

## What maldun wants
"Namespaces are one honking great idea -- let's do more of those!" Requirements and helper types stay inside the part they belong to. Found in `concept/development_workflow.pyoil` of the repository SnakeOILSalesmanSkill, where 41 requirement classes and types such as `Branch` and `Entry` are nested in the skills they belong to.

**Decided by maldun (2026-12-26):**
1. A class nested in a part class and derived from `Part` is **always a definition**. That alone does not put a part into the outer one.
2. **Strict:** a part exists only if the model says so, never because of a `connect`, a `bind` or a requirement.
3. **`@usage`** on the nested class says so: the class is not only defined but also used.
4. Later the overlay may allow the convenient version (a `connect` or `bind` to an unmarked class also creates the part), **with a warning**.

## The form
```python
class PrototypeSkill(Part):
    gate_status: Conjugate[GateClosed]

    @usage
    class Prototype(Part):          # defined and used: the skill contains one
        verified: attribute[bool]
        gate_closed: attribute[bool]
        gate_status: Conjugate[GateClosed]

    bind(gate_status, Prototype.gate_status)

    @requirement(id="RQ-PRT-001")
    class Verified:
        subject = Prototype
        constraint = lambda p: always(implies(p.gate_closed, p.verified))


class QMSkill(Part):
    class Branch(Part):             # only defined: the skill contains no Branch
        worst_mccabe: attribute[int]
```

SysML v2 meant by it (the pilot 2026-09.1 accepts this shape):
```
part def PrototypeSkill {
    port gate_status : ~GateClosed;
    part def Prototype {
        attribute verified : Boolean;
        attribute gate_closed : Boolean;
        port gate_status : ~GateClosed;
    }
    part prototype : Prototype;
    bind gate_status = prototype.gate_status;
    requirement def <'RQ-PRT-001'> Verified {
        subject p : Prototype;
        require constraint { not p.gate_closed or p.verified }
    }
}
part def QMSkill {
    part def Branch { attribute worst_mccabe : Integer; }
}
```

An ordinary member (`left: Wheel`, `right: Wheel`) also says that a part exists. It is needed for several parts of one class, for a name of its own, and for a class defined elsewhere, such as the reusable `VerificationSkill` of `subsystem-boundary-notes.md`. `@usage` is the short form for exactly one part.

| Nested class | Is always | Part of the outer one? |
|---|---|---|
| `Part` | a definition | only with `@usage` or a member |
| Requirement | a definition | no, it is a rule |
| `State` in a `StateMachine` | a state of this machine | yes, as today, no mark |
| `Action` in an `Action` | a step of the outer action | yes, as today, no mark (same reasoning, not tried) |

States would work with a definition and a usage too (the pilot accepts it), but a nested state has only one meaning, so a mark would say nothing new. Exception for later: one kind of state used twice.

## Why not infer it from the use
If a nested class became a definition because a requirement or an annotation names it, adding a requirement would change the architecture. Tried with `Prototype` as a part and then also as a subject:

| SysML v2 | Pilot 2026-09.1 |
|---|---|
| `part Prototype {...}` and `bind gate_status = Prototype.gate_status` | accepted |
| The same as `part def Prototype`, plus the requirement | rejected: "Couldn't resolve reference to Feature 'Prototype'" |
| The same without the `bind` | accepted, but the skill silently contains no prototype any more |
| `part Prototype {...}` kept as a usage and used as the subject | rejected: "A usage must be typed by definitions" |

A mark `@definition` for the other case was considered and dropped: a definition is the normal case for a class.

## Keep the nesting in the output, do not flatten
The first idea was that the compiler flattens nested classes. SysML v2 has namespaces of its own, and the pilot accepts `part def` and `requirement def` inside a `part def`, also with the same name (`Limits`) in two parts and a path from outside (`QMSkill::Branch`). Flattening would need invented names (`QMSkill_Limits`) and lose where a rule belongs. It stays an option for a target without namespaces.

## Today (tried 2026-12-26 with the source of `goal/connect`, `e6cba4b`)
| Tried | Result |
|---|---|
| Requirement class nested in a part | "requirement class 'FewPaths' must be at the top level of the file" |
| Nested class as a type (`limits: Limits`) | "undefined type 'Limits'" |
| `@usage` on a nested class | "the decorator '@usage' is not defined for 'Inner'" |
| Nested part class without a mark | translates as a part usage, `part Limits {...}` |

## What it changes
- REQ-SYN-015 and REQ-STR-014 say that a nested part class is a part usage. That is the opposite of decision 1, so existing models and corpus examples need `@usage` on their nested parts, or a transition period.
- `development_workflow.pyoil` needs `@usage` on 28 classes (the 23 skills and other connected blocks, `Prototype`, `VerificationTools`, `TheoremProver`, `Solvers`, `GraphTools`). No line is needed for the helper types.
- `connect` and `bind` keep naming the class (`PlanSkill.out_code`), as today.

## Open questions (from the agent, not decided)
1. **Name of the part.** `part def Prototype` and `part Prototype : Prototype` in one part: the pilot accepts it, but warns "Duplicate of other owned member name". Proposal: write the part with a small first letter or in snake case (`prototype`, `plan_skill`), and report a clash with another member.
2. **Two meanings of `@usage`.** At the top level it is a part usage *without* a type (REQ-LIB-034, `part context {...}`). Nested it would be a definition *and* a usage. Alternative: write `part prototype {...}` without a definition as long as nothing uses the class as a type. This matches the OMG examples, but the output then depends on the use again (only the form, not whether the part exists).
3. **`@usage` and a member of the same class together:** two parts, or an error? Proposal: an error, because `Prototype.gate_status` would no longer be clear.
4. **Warning for a class that is only defined.** Proposal: "'GraphTools' is defined but never used" if nothing names it, so that a forgotten `@usage` is noticed. A `connect` to a class without `@usage` or member is an error that suggests `@usage`.
5. **Looking up names.** Proposal: from the inside out, `Branch` anywhere inside `QMSkill`, `QMSkill.Branch` from outside. The reader can do this, but in Python a method or lambda does not see the names of the class around it, and neither does a class nested in it. Type checkers and the overlay need an answer.
6. **Other nested definitions:** port and attribute definitions and state machines inside a part?

## Related
- `attribute-inheritance-notes.md`: the 13 other structural errors of the same file (`SnakeOILCode(Code)`).
- `subsystem-boundary-notes.md`: reusable subsystems stay at the top level and are used through a member; nesting is for what belongs to one part only.
