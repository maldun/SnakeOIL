NESTED DEFINITIONS IN SNAKEOIL: EXAMPLES SIDE BY SIDE

The .pyoil forms are PROPOSALS; SnakeOIL (goal/connect) rejects them today.
The SysML of examples 1, 3 and 4 is taken from two test files, shortened here. The OMG
reference tool (2026-09.1) accepts both. @definition is an invented name.

======================================================================================================================
1. NESTING STAYS NESTING
My suggestion: every definition stays in the namespace of its skill.

SnakeOIL (proposed)                                       | SysML v2 (accepted)
----------------------------------------------------------+-----------------------------------------------------------
class QMSkill(Part):                                      | part def QMSkill {
                                                          |
    @definition                                           |     part def Limits {
    class Limits(Part):                                   |         attribute max_mccabe : Integer = 8;
        max_mccabe: attribute[int] = 8                    |     }
                                                          |     part def Branch {
    @definition                                           |         part limits : Limits;
    class Branch(Part):                                   |         attribute worst_mccabe : Integer;
        limits: Limits                                    |     }
        worst_mccabe: attribute[int]                      |
                                                          |     requirement def <'QUAL-CPLX-001'> FewPaths {
    @requirement(id="QUAL-CPLX-001")                      |         subject b : Branch;
    class FewPaths:                                       |         require constraint {
        subject = Branch                                  |             b.worst_mccabe <= b.limits.max_mccabe }
        constraint = lambda b: always(                    |     }
            b.worst_mccabe <= b.limits.max_mccabe)        | }

======================================================================================================================
2. HOW DOES THE COMPILER KNOW: TYPE OR PART?
Today a nested class(Part) is a part. A infers "type" from the use, B marks it. In A, deleting the line "limits:
Limits" would silently turn Limits back into a part.

A: inferred from the use                                  | B: marked (my preference)
----------------------------------------------------------+-----------------------------------------------------------
class QMSkill(Part):                                      | class QMSkill(Part):
                                                          |
    class Limits(Part):          # type: used below       |     @definition
        max_mccabe: attribute[int] = 8                    |     class Limits(Part):          # type: marked
                                                          |         max_mccabe: attribute[int] = 8
    class Branch(Part):          # type: used as subject  |
        limits: Limits                                    |     @definition
                                                          |     class Branch(Part):          # type: marked
    class Linter(Part):          # part: never a type     |         limits: Limits
        report: Verdict                                   |
                                                          |     class Linter(Part):          # part: no mark, as today
                                                          |         report: Verdict

======================================================================================================================
3. NESTED OR FLATTENED OUTPUT
Same model. Flattened, only the invented prefix shows where a rule belongs.

SysML v2, nested (accepted)                               | SysML v2, flattened (accepted)
----------------------------------------------------------+-----------------------------------------------------------
part def QMSkill {                                        | part def QMSkill;
                                                          |
    part def Limits {                                     | part def QMSkill_Limits {
        attribute max_mccabe : Integer = 8;               |     attribute max_mccabe : Integer = 8;
    }                                                     | }
    part def Branch {                                     | part def QMSkill_Branch {
        part limits : Limits;                             |     part limits : QMSkill_Limits;
        attribute worst_mccabe : Integer;                 |     attribute worst_mccabe : Integer;
    }                                                     | }
                                                          |
    requirement def <'QUAL-CPLX-001'> FewPaths {          | requirement def <'QUAL-CPLX-001'> QMSkill_FewPaths {
        subject b : Branch;                               |     subject b : QMSkill_Branch;
        require constraint {                              |     require constraint {
            b.worst_mccabe <= b.limits.max_mccabe }       |         b.worst_mccabe <= b.limits.max_mccabe }
    }                                                     | }
}                                                         |

======================================================================================================================
4. THE SAME NAME IN TWO SKILLS
Both skills have their own Limits. Nested, this just works. Flattened, the compiler must invent names.

SnakeOIL (proposed)                                       | SysML v2, nested (accepted)
----------------------------------------------------------+-----------------------------------------------------------
class QMSkill(Part):                                      | part def QMSkill {
    @definition                                           |     part def Limits {
    class Limits(Part):                                   |         attribute max_mccabe : Integer = 8;
        max_mccabe: attribute[int] = 8                    |     }
                                                          | }
                                                          |
class RequirementCheckSkill(Part):                        | part def RequirementCheckSkill {
    @definition                                           |     part def Limits {
    class Limits(Part):                                   |         attribute max_words : Integer = 35;
        max_words: attribute[int] = 35                    |     }
                                                          | }

======================================================================================================================
5. USING A NESTED TYPE FROM OUTSIDE
Inside the skill the short name is enough; outside, the path. Python: dot, SysML: double colon.

SnakeOIL (proposed)                                       | SysML v2 (accepted)
----------------------------------------------------------+-----------------------------------------------------------
class Report(Part):                                       | part def Report {
    checked: QMSkill.Branch                               |     part checked : QMSkill::Branch;
                                                          | }


======================================================================================================================
6. FINDING: A NESTED CLASS IS ALWAYS A DEFINITION, A MEMBER IS A PART
Replaces A and B of example 2; no @definition is needed. "part X {...}" means the same as "part def X {...}" plus
"part x : X;", so nothing is lost. The real question is not "type or part?" but "does the skill also contain one?"

SnakeOIL (proposed)                                       | SysML v2 (this shape is accepted)
----------------------------------------------------------+-----------------------------------------------------------
class PrototypeSkill(Part):                               | part def PrototypeSkill {
    gate_status: Conjugate[GateClosed]                    |     port gate_status : ~GateClosed;
                                                          |
    class Prototype(Part):       # definition, always     |     part def Prototype {
        verified: attribute[bool]                         |         attribute verified : Boolean;
        gate_closed: attribute[bool]                      |         attribute gate_closed : Boolean;
        gate_status: Conjugate[GateClosed]                |         port gate_status : ~GateClosed;
                                                          |     }
    prototype: Prototype         # the skill contains one |     part prototype : Prototype;
    bind(gate_status, Prototype.gate_status)              |     bind gate_status = prototype.gate_status;
                                                          |
    @requirement(id="RQ-PRT-001")                         |     requirement def <'RQ-PRT-001'> Verified {
    class Verified:              # definition, always     |         subject prt : Prototype;
        subject = Prototype                               |         require constraint {
        constraint = lambda p: always(                    |             not prt.gate_closed or prt.verified }
            implies(p.gate_closed, p.verified))           |     }
                                                          | }
                                                          |
class QMSkill(Part):                                      | part def QMSkill {
    class Branch(Part):          # only a definition:     |     part def Branch {
        worst_mccabe: attribute[int]   # no member        |         attribute worst_mccabe : Integer; }
                                                          | }

======================================================================================================================
7. WHY NOT INFER IT (OPTION A)? ADDING A REQUIREMENT BREAKS THE MODEL
Only the requirement is new, the bind is untouched. Without the bind there is no error at all: the prototype
silently disappears from the architecture.

Before: SysML v2 (accepted)                               | After adding the requirement (REJECTED)
----------------------------------------------------------+-----------------------------------------------------------
part def PrototypeSkill {                                 | part def PrototypeSkill {
    port gate_status : ~GateClosed;                       |     port gate_status : ~GateClosed;
    part Prototype {                                      |     part def Prototype {
        ...                                               |         ...
    }                                                     |     }
    bind gate_status = Prototype.gate_status;             |     bind gate_status = Prototype.gate_status;
}                                                         |     // Couldn't resolve reference to Feature 'Prototype'
                                                          |     requirement def Verified {
                                                          |         subject prt : Prototype; ... }
                                                          | }

======================================================================================================================
8. OPEN DECISION: WHAT CREATES A PART?
Both: warn "GraphTools is defined but never used". Lines to add in development_workflow.pyoil: strict 28, convenient
4 (VerificationTools, TheoremProver, Solvers, GraphTools).

Strict: only a member (my preference)                     | Convenient: connect or bind also creates it
----------------------------------------------------------+-----------------------------------------------------------
class SkillArchitecture(Part):                            | class SkillArchitecture(Part):
    class PlanSkill(Part): ...                            |     class PlanSkill(Part): ...
    class ExploreSkill(Part): ...                         |     class ExploreSkill(Part): ...
                                                          |
    plan: PlanSkill                                       |     goto_plan = connect(ExploreSkill.final_code_out,
    explore: ExploreSkill                                 |                         PlanSkill.in_code)
                                                          |
    goto_plan = connect(ExploreSkill.final_code_out,      | # deleting goto_plan: the parts can disappear
                        PlanSkill.in_code)                |
                                                          |
# deleting goto_plan: both parts stay                     |

LIMITS
- Only for Part and requirements. A State in a StateMachine and nested actions stay as they are.
- SnakeOIL writes a nested part class as a part usage today, like the OMG examples. That requirement would
  change; the existing @usage mark could be extended to nested classes for those examples.


======================================================================================================================
DECISION ON 8 (2026-12-26): STRICT. Only a member creates a part.
The convenient version (connect or bind also creates it) may come later, in the overlay.

======================================================================================================================
9. WHY "ONLY FOR PARTS AND REQUIREMENTS"? STATES WOULD WORK, BUT DO NOT NEED IT
A nested part class can mean two things: a type (Branch) or something the skill contains (Prototype). A State in a
StateMachine means only one: this machine has this state. There is nothing to tell apart, so the member lines would
only repeat the class names.

SnakeOIL today (translates)                               | Strict rule for states too (not needed)
----------------------------------------------------------+-----------------------------------------------------------
class LampStates(StateMachine):                           | class LampStates(StateMachine):
    subject = Lamp                                        |     subject = Lamp
                                                          |
    class Off(State):                                     |     class Off(State):
        initial = True                                    |         initial = True
                                                          |
    class On(State): ...                                  |     class On(State): ...
                                                          |
    @transition(Off, On)                                  |     off: Off            # says nothing new
    @staticmethod                                         |     on: On              # says nothing new
    def switch_on(lamp: Lamp) -> bool:                    |
        return lamp.pressed                               |     @transition(Off, On)
                                                          |     @staticmethod
                                                          |     def switch_on(lamp: Lamp) -> bool:
                                                          |         return lamp.pressed

======================================================================================================================
10. THE SAME IN SYSML V2: BOTH ARE ACCEPTED
So it is not a limit of SysML. But a state that is only defined is useless: with "state def Off; state def On;" and
no usages, the tool rejects the transition (Couldn't resolve reference to Feature 'On').

As today: states are usages (accepted)                    | Definition plus usage (accepted, longer)
----------------------------------------------------------+-----------------------------------------------------------
state def LampStates {                                    | state def LampStates {
    in ref lamp : Lamp;                                   |     in ref lamp : Lamp;
                                                          |     state def Off;
    entry; then Off;                                      |     state def On;
    state Off;                                            |
    transition switch_on                                  |     entry; then off;
        first Off if lamp.pressed then On;                |     state off : Off;
    state On;                                             |     transition switch_on
}                                                         |         first off if lamp.pressed then on_;
                                                          |     state on_ : On;
                                                          | }

======================================================================================================================
11. THE EXCEPTION: ONE KIND OF STATE USED TWICE
Here a state is a type: red and green are both Lit. Only then would states need the rule. Today you write the two
states out. It can be added later without changing models that exist.

SnakeOIL (idea for later)                                 | SysML v2 (accepted)
----------------------------------------------------------+-----------------------------------------------------------
class Signal(StateMachine):                               | state def Signal {
    class Lit(State):        # the kind of state          |     state def Lit { state bright; state dim; }
        class Bright(State): ...                          |
        class Dim(State): ...                             |     entry; then red;
                                                          |     state red : Lit;
    red: Lit                 # two states of this kind    |     transition first red then green;
    green: Lit                                            |     state green : Lit;
                                                          | }

SUMMARY: WHAT DOES A NESTED CLASS MEAN?

nested class     | is always a             | member line needed?
-----------------+-------------------------+-------------------------------------------------
Part             | definition              | yes, if the outer part contains one (strict)
Requirement      | definition              | no, it is a rule and not contained
State            | state of the machine    | no, as today
Action in Action | step of the outer action| no, as today (same reasoning, not tested here)


======================================================================================================================
DECISION (2026-12-26): THE CORE MIRRORS SYSML, CONVENIENCE IS IN THE OVERLAY

form in a part class                    | SysML v2                                  | where
----------------------------------------+-------------------------------------------+--------
class Prototype(Part)                   | part def Prototype {...}                  | core
prototype: Prototype                    | part prototype : Prototype;               | core
@usage class Prototype(Part)            | part Prototype {...}   (no definition)    | core
@usage class, also a type or subject    | part def Prototype {...}                  | overlay
                                        |   and part prototype : Prototype;         |
connect or bind creates the part        | the same, with a warning                  | overlay, later

======================================================================================================================
12. CORE: EVERY FORM IS ONE SYSML ELEMENT
Prototype is the subject of a requirement, so it needs a definition, and a member for the part. Archive is only a
part, so @usage is enough. SnakeOIL rejects @usage on nested classes and nested requirements today.

SnakeOIL core (proposed)                                  | SysML v2 (accepted)
----------------------------------------------------------+-----------------------------------------------------------
class PrototypeSkill(Part):                               | part def PrototypeSkill {
    gate_status: Conjugate[GateClosed]                    |     port gate_status : ~GateClosed;
                                                          |
    class Prototype(Part):       # defined                |     part def Prototype {
        verified: attribute[bool]                         |         attribute verified : Boolean;
        gate_closed: attribute[bool]                      |         attribute gate_closed : Boolean;
        gate_status: Conjugate[GateClosed]                |         port gate_status : ~GateClosed;
                                                          |     }
    prototype: Prototype         # and used               |     part prototype : Prototype;
    bind(gate_status, prototype.gate_status)              |     bind gate_status = prototype.gate_status;
                                                          |
    @requirement(id="RQ-PRT-001")                         |     requirement def <'RQ-PRT-001'> Verified {
    class Verified:                                       |         subject p : Prototype;
        subject = Prototype                               |         require constraint {
        constraint = lambda p: always(                    |             not p.gate_closed or p.verified }
            implies(p.gate_closed, p.verified))           |     }
                                                          |
    @usage                                                |     part Archive {
    class Archive(Part):         # only used              |         attribute size : Integer; }
        size: attribute[int]                              | }
                                                          | part def QMSkill {
                                                          |     part def Branch {
class QMSkill(Part):                                      |         attribute worst_mccabe : Integer; }
    class Branch(Part):          # only defined           | }
        worst_mccabe: attribute[int]                      |

======================================================================================================================
13. OVERLAY: @usage MAY BE BOTH
The same Prototype with one mark instead of the member. The overlay writes definition and part, because the class is
also a subject. Both columns give the SysML of example 12.

Core                                                      | Overlay (proposed)
----------------------------------------------------------+-----------------------------------------------------------
class Prototype(Part): ...                                | @usage
prototype: Prototype                                      | class Prototype(Part): ...
bind(gate_status, prototype.gate_status)                  | bind(gate_status, Prototype.gate_status)
                                                          |
@requirement(id="RQ-PRT-001")                             | @requirement(id="RQ-PRT-001")
class Verified:                                           | class Verified:
    subject = Prototype                                   |     subject = Prototype

======================================================================================================================
14. THE LIMIT OF @usage IN THE CORE
A part without a definition cannot be a subject or a type. The reference tool rejects it; the core would report it
earlier and name the way out. The wording of the message is a proposal.

SnakeOIL core: an error                                   | SysML v2 it would give (REJECTED)
----------------------------------------------------------+-----------------------------------------------------------
@usage                                                    | part Prototype { ... }
class Prototype(Part): ...                                |
                                                          | requirement def <'RQ-PRT-001'> Verified {
@requirement(id="RQ-PRT-001")                             |     subject p : Prototype;
class Verified:                                           | }
    subject = Prototype                                   |
                                                          | // A usage must be typed by definitions
# 'Prototype' is only used, not defined: write the        |
# class without @usage and add 'prototype: Prototype'     |

======================================================================================================================
15. WHEN A MEMBER IS NEEDED IN ANY CASE
Several parts of one class, a name of its own, or a class that is defined elsewhere.

Several parts of one class                                | Defined elsewhere
----------------------------------------------------------+-----------------------------------------------------------
class Car(Part):                                          | class VerificationSkill(Part): ...   # reusable block
    class Wheel(Part): ...                                |
    left: Wheel                                           | class SkillArchitecture(Part):
    right: Wheel                                          |     verifier: VerificationSkill

development_workflow.pyoil: core 27 x @usage and one member (Prototype); overlay 28 x @usage.

OPEN: the name of the part in the overlay ("prototype"?), and how nested names are looked up.

Idea note: SnakeOIL, specs/snakeoil/ideas/nested-definitions-notes.md

