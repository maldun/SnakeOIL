# Where SnakeOIL stands among related work

A note for a later Explore, written on 2026-12-29 from a web search and general knowledge. The
recent preprints were found by their titles and summaries, not read in full. Check them before you
quote them.

## The question

Is there a language that does all three of these things?

1. It describes a program through its model, not directly through its code.
2. It adds layers of evidence that the model is right: for the system, the requirements, the state
   machines and the algorithms, including numerical evidence such as convergence.
3. It supports agent-guided development, independent of the language the program is written in.

## Short answer

No single language or tool does all three. Each point is covered well by its own family of tools,
but nothing joins them into one model with traceable layers that an agent builds against. The parts
exist and are mature. What is missing is the integration.

## What exists, by point

### 1. Model as the program

- **Event-B and the B method** (Rodin, Atelier B): code comes from the model through proven
  refinement steps. This is the strongest form of "model as the program".
- **SCADE / Lustre** and **VDM** (Overture): models from which certified or prototype code is
  generated.
- **AADL**: an architecture model with code generation for embedded systems.
- **SysML v2 libraries in Python** (sysml2kit, sysml2py, sysmlpy): a program builds or reads a
  model at run time. The Python is not the model itself. The comparison with sysml2kit is in the
  README.

### 2. Layers of evidence

| Layer | Tools and methods |
|---|---|
| System and its argument | AADL with AGREE (compositional contracts) and Resolute (assurance cases); GSN assurance cases, for example with AdvoCATE; assurance cases for scientific software [1] |
| Requirements | NASA FRET (requirements into temporal logic), checked with Kind 2 |
| State machines and protocols | TLA+ and Quint, P (Microsoft), Alloy, model checkers |
| Algorithms and code | Dafny, Lean, F*, Why3, Frama-C; Bend 2 pairs definitions with machine-checked laws and is aimed at code written by AI [2] |
| Hybrid systems | KeYmaera X (differential dynamic logic): a state machine with continuous dynamics |
| Numerics, formal | Bounds on rounding errors (Gappa, FPTaylor, Daisy, Frama-C with Why3); a full machine-checked chain from a PDE to its program exists for single cases [3] |
| Numerics, empirical | Code verification with the method of manufactured solutions (MMS) and the observed order of convergence; solution verification of the discretisation error; the ASME V&V 10/20 and V&V 40 standards and NASA-STD-7009 [4][5] |

For numerics, the literature describes the steps: a manufactured solution, the observed order, an
assertion against the expected order within a tolerance, and a link to the functional requirement.
No named framework was found that joins them. Each project does it by hand [5][6].

### 3. Agent-guided development

- **Workflow tools** (GitHub Spec Kit, OpenSpec, Kiro): spec, then plan, then code written by an
  agent. They have no formal or numerical layer.
- **SDAD, Spec-Driven Agentic Development** [7]: intent, then a machine-readable spec, a fidelity
  gate, implementation by agents, independent verification by agents, and the merge left to a
  person. This is close to the dev-workflow of this project, but it is a process on paper, not a
  language.
- **Formal-method-guided "vibe coding"** [8]: model-driven engineering with formal methods for
  safety-critical code written by AI. Not read yet. By its title it is the closest match.
- **Verifiable code generation** [9][10][11]: LLMs write Dafny or Lean together with the proofs.
  Each pipeline is tied to one proof language, and most cover single stages only.

## Overview

| | 1 Model as the program | 2 Layers of evidence | 3 Agents, any language |
|---|---|---|---|
| Event-B, SCADE | yes | proofs, no numerics | no |
| AADL with AGREE and Resolute | partly | system and argument | no |
| KeYmaera X | model only | hybrid proofs | no |
| Dafny, Lean, Bend 2 | no, the code is the model | proofs of code | tied to one language |
| MMS and V&V practice | no | numerical evidence | no |
| Spec Kit, SDAD | no | tests and reviews | yes |
| SnakeOIL today | yes, a Python dialect read without executing it | requirements as typed constraints, state machines; checks traced to requirements by the dev-workflow | yes, through the model and the dev-workflow |

## What this means for SnakeOIL

SnakeOIL is not alone on any single point. Its claim is the combination:

- one model that ordinary tools check (`mypy`, `pyright`, `ty`, `ruff`), translated to the SysML v2
  standard;
- requirements, state machines and formulas in that same model;
- evidence layers traced to the requirements;
- an agent that builds an implementation in any language against the model.

Candidates for layers of the language, rather than competitors:

- **Assurance cases** (GSN, Resolute): a form in which the evidence of a requirement argues its
  claim.
- **MMS convergence checks**: a kind of check with an expected order and a tolerance, traced to a
  numerical requirement. The dev-workflow already has the pieces as prototype tests, statistical
  checks and test requirements, but they are not part of the language.
- **Refinement in the style of Event-B**: a model that is refined towards code with a proof
  obligation per step.
- **Bounds on rounding errors** for formulas in a model (Daisy, FPTaylor): an analysis of
  `Expression` and constraint bodies.

Not settled: whether "independent of the language" should mean that SnakeOIL generates
implementations, or only that the agents use it as their spec. This is a question for Explore.

## Sources

1. Building Confidence in Scientific Computing Software Via Assurance Cases,
   <https://arxiv.org/pdf/1912.13308>
2. Bend 2: <https://github.com/bendlang/bend>,
   <https://byteiota.com/bend-2-force-ai-to-prove-your-code-is-correct/>
3. Boldo et al., Trusting Computations: a Mechanized Proof from Partial Differential Equations to
   Actual Program, <https://arxiv.org/pdf/1212.6641>
4. Verification and Validation for Trustworthy Scientific Machine Learning,
   <https://arxiv.org/html/2502.15496v2>
5. A building-block framework for code and solution verification (Annals of Nuclear Energy),
   <https://www.osti.gov/pages/servlets/purl/1885381>
6. Bridging the Gap on AI-Assisted Scientific Software Development Through Transparency and
   Traceability, <https://arxiv.org/pdf/2605.17675>
7. SDAD: Spec-Driven Agentic Development for the AI-Native SDLC, <https://arxiv.org/abs/2608.20341>
8. Formal-Method-Guided Vibe Coding: Closing the Verification Loop on AI-Generated Safety-Critical
   Software Through Model-Driven Engineering, <https://arxiv.org/html/2606.22413v2>
9. VERINA: Benchmarking Verifiable Code Generation, <https://arxiv.org/pdf/2505.23135>
10. From Natural Language to Verified Code: Dafny-Based Formal Verification,
    <https://arxiv.org/html/2604.22601v1>
11. Programming Language Techniques for Bridging LLM Code Generation Semantic Gaps,
    <https://arxiv.org/pdf/2507.09135>
