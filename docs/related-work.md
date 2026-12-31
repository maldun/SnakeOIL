# Related work: what exists and how SnakeOIL compares

Searched on 2026-12-31. The question: **is there already a project with the same approach as SnakeOIL?**

## Result

**No project was found that combines all of these:** a model written in ordinary Python syntax and read
without running it, with structure, requirements and behavior in one place, translated into standard
SysML v2, and meant as the input from which a coding agent builds the program in any language.

**The single ideas are not new.** Each one has predecessors, and some are ahead of SnakeOIL today:

| Idea | Who had it before |
|---|---|
| A specification language, instead of prose, as the input for coding agents | Allium, Quint, Kiro (with structured prose) |
| SysML v2 models as the source for coding agents | Proposed by Resing (December 2025) [1] and Rosenberg et al. (June 2026) [2] |
| Python syntax for a specification | FizzBee (Python-like), UFL and Devito (for equations) |
| Python code that produces SysML v2 | sysml2py, sysmlpy, sysml2kit |
| Contradictions between requirements found by a solver | Sysprose, OpenSysML, SysMD, Kiro |
| A co-simulation set up from a SysML v2 model | Zimmermann et al. (2024 and 2026) [28][29], Rosenlund et al. (October 2026) [30] |
| Requirements in a textual model checked by running a simulation | ArcLang, with OpenModelica |
| Another notation for an existing modelling standard, for people and agents | tok, for BPMN and DMN (November 2026) [3] |
| Weaker models gain most from a structured specification | Measured by Canedo (August 2026) [4] |

What SnakeOIL can claim is the **combination**, and the choice of ordinary Python as the notation for it.
The first commit of SnakeOIL is from 2026-11-16.

## Comparison

"Yes" means that the project's own documentation describes it. "Partly" is explained below the table. "–"
means that it was not found there, which does not prove that it is missing. For SnakeOIL only what
version 0.2.1 can do counts; plans are marked as planned.

| Project | Ordinary Python syntax, read without running it | Structure, requirements and behavior in one model | SysML v2 | Checks what the model says | Numerics | Input for coding agents |
|---|---|---|---|---|---|---|
| **SnakeOIL 0.2.1** | **yes** | **yes** | **writes it** | planned (experiments) | planned (experiments) | intended, not shown yet |
| *SysML v2 tools* | | | | | | |
| Sysprose [5] | – | yes | is its language | yes (z3, state machines) | – | partly |
| OpenSysML [6] | – | yes | is its language | yes (SMT solver) | – | partly |
| SysMD [7] | – | partly | is its language | yes (constraint solver) | – | – |
| SysMLv2Assure [8] | – | yes | is its language | yes (Isabelle) | – | – |
| INSPECTA / HAMR [9] | – | yes | reads it | yes (contracts, proofs of Rust code) | – | – |
| ArcLang [10] | – | yes | writes it | partly | requirements are checked by simulation (Modelica) | partly |
| sysml2py, sysmlpy, sysml2kit [11] | partly | yes | writes it | partly | – | – |
| *Specifications for agents* | | | | | | |
| Allium [12] | – | partly | – | partly | – | yes |
| Quint [13] | – | behavior only | – | yes (model checker) | – | yes |
| FizzBee [14] | partly | behavior only | – | yes (model checker) | – | partly |
| Kiro [15] | – | partly | – | yes (solver) | – | yes |
| CodeLogician, SpecLogician [16] | – | partly | partly | yes (ImandraX) | – | yes |
| Intent [17] | – | – | – | yes (contracts, z3) | – | partly |
| Pythoness [18] | partly | – | – | – | – | yes |
| *Numerics* | | | | | | |
| UFL, Devito [19] | partly | – | – | – | equations, code is generated | – |
| spec.md with a Judge Agent [20] | – | – | – | yes (well-posedness) | convergence and error, automatic | yes |
| Verified groundwater solvers [21] | – | – | – | – | order of convergence is tested | yes |
| FPTaylor [22], FloatLib [23] | – | – | – | – | bounds and proofs for rounding | – |

| *Co-simulation* | | | | | | |
| SysML v2 to FMI [28][29][30] | – | architecture | reads it | – | sets up and runs the co-simulation | – |
| mosaik [31] | partly | – | – | – | runs the co-simulation | – |
| Scenario verification [32] | – | – | – | yes (the algorithm that couples the simulators) | – | – |

### Notes on "partly"

- **Python syntax:** sysml2py, sysmlpy and sysml2kit, UFL, Devito, mosaik and Pythoness are libraries: a Python
  program has to *run* to give a model or code. FizzBee has a language of its own that looks like Python.
- **One model:** Allium describes entities, rules and contracts, but no architecture of parts and ports.
  Kiro keeps requirements and design in separate documents. SysMD's documentation names requirements,
  constraints and calculations. SpecLogician builds state machines from requirements.
- **SysML v2:** Imandra has a converter from SysML v2 into its own language [24].
- **Checks:** ArcLang checks structure, units and traces. Allium's tool checks the structure of rules
  and life cycles; finding contradictions is partly left to the language model. sysmlpy simulates state
  machines.
- **Input for agents:** Sysprose, OpenSysML and ArcLang let agents write, check or query *models*. Building
  a program from the model is not described as their purpose. FizzBee offers skills for agents and
  tests an implementation against the model. In Intent the agent writes the program itself.

## The closest projects

- **Sysprose** is the closest in content. It works on SysML v2 text, decides with z3 whether requirements
  contradict each other, walks through state machines, and even marks statements as guidance for an agent
  (`#prompt`). In checking models it is well ahead of SnakeOIL. The differences: people write SysML v2
  itself, not Python, and the goal is a modelling tool, not a language to replace prompts.
- **Allium** is the closest in intent: "the behavioural model is the primary artefact; the code that
  implements it is secondary". The differences: the language model writes the specification, and people
  review it; it has a syntax of its own, no compiler, no architecture and no link to SysML.
- **Quint and FizzBee** are the closest for behavior, with mature model checkers. They describe how a
  system behaves, not what it consists of.
- **ArcLang** is the closest for simulation. It is a textual language for the Arcadia method with a strict
  compiler. It writes SysML v2, Modelica and FMI interface descriptions, and a test case in the model can run
  a simulation whose verdict counts for the requirement. The differences: a syntax of its own instead of
  Python, a fixed method, and agents that edit the model instead of building a program from it.
- **sysml2py, sysmlpy and sysml2kit** are the closest in technology. They build SysML v2 with Python calls;
  the model is the result of a program, not the text that a person reads and reviews.

## Established formal methods

The table above holds the projects that aim at agents, SysML v2 or numerics. Behind them stand older and more
mature methods. Each is strong in one layer; none was found that joins the layers in one model for agents.

| Layer | Tools and methods |
|---|---|
| The model becomes the program | Event-B and the B method (code by proven refinement steps), SCADE (certified code from models), VDM with Overture [37] |
| Architecture and its argument | AADL with AGREE [38] (contracts between components) and Resolute [39] (assurance cases); assurance cases for scientific software [40] |
| Requirements | FRET of NASA [41]: structured requirements are turned into logic |
| State machines and protocols | TLA+, Quint, P [42], Alloy [43] |
| State machines with continuous behavior | KeYmaera X [44]: proofs for hybrid systems |
| Algorithms and code | Dafny [45], Lean, F*, Why3, Frama-C [46] |
| Rounding | Gappa [47], Daisy [48], FPTaylor [22] |
| Simulation in practice | the method of manufactured solutions, the observed order of convergence, and the standards ASME V&V 10, 20 and 40 and NASA-STD-7009 |

KeYmaera X deserves attention for simulation: it proves properties of a state machine *together with*
differential equations. SnakeOIL has no form for continuous behavior.

Processes and verified code with agents:

- **GitHub Spec Kit** [49] **and OpenSpec** [50] organise the work from a specification to the code. The
  specification is prose, without a formal or numerical layer.
- **SDAD** [51] describes a process: intent, a machine-readable specification, implementation and independent
  verification by agents, and the approval by a person. This is close to how SnakeOIL itself is developed, but it
  is a process, not a language.
- **Forge** [52] checks the *code*: an AI writes Java from a prompt, formal models are extracted from it and
  verified, and each failure goes back to the AI. SnakeOIL starts at the other end, with the model.
- **Verified code generation** (VERINA and others, see the [bibliography](bibliography.md)): language models
  write code together with its specification and proof, tied to one proof language such as Lean or Dafny.

## Numerics

Most SysML v2 tools and specification languages for agents say little about numbers: whether a method
converges, how fast, and what rounding does to the result. ArcLang comes closest, by checking requirements
with a simulation. Specialised work exists, and part of it is close to what SnakeOIL plans:

- **Convergence as an automatic check for agents exists.** Yang [20] describes a structured, solver
  independent specification (`spec.md`), and an agent that checks well-posedness, convergence and error. Guo
  et al. [21] run each generated solver on two grids and test the order of convergence.
- **Proofs about rounding exist** as libraries and tools: FPTaylor [22], FloatLib [23], and Flocq (see the
  [bibliography](bibliography.md)).
- **Proofs of whole methods are rare.** Boldo et al. proved one solver for the wave equation from the
  equation to the program (see the bibliography).
- **Passing accuracy tests is not enough.** Fountoulakis et al. [25] audited five AI-written QR kernels that
  had passed a competition's accuracy tests. Each failed at least once on new inputs.

A link from a requirement to the *result of a simulation* exists in ArcLang. What was not found is the same
for the *method behind the result*: a claim such as "this method converges with order 2" that stands in the
model next to the architecture and the requirements, traced to the requirement it serves, with a proof or a
test as its evidence. This is what [G-CHECK.NEWTON](../specs/snakeoil/goals/G-CHECK.NEWTON/goal.md) tries on
the square root by Newton's method. It is an experiment, not a feature: its claims were proved for exact
numbers, and rounding is only tried out.

## Co-simulation

In a co-simulation several simulators, each with its own model and method, run together and exchange values
at fixed or changing times. The common standard for the parts is FMI [33]. Simulations and co-simulations are a main
driver of SnakeOIL's design, so this field matters most for the comparison. It is well covered:

- **From SysML v2 to a co-simulation:** Zimmermann et al. generate the network of simulators from a SysML v2
  architecture (2024) [28], and connect models with a knowledge graph (2026) [29]. Rosenlund et al. use SysML v2
  as the driver, with open standards (2026) [30].
- **Scenarios in Python:** mosaik [31] connects simulators in Python and runs them.
- **The coupling itself can be proved:** Hansen et al. [32] verify the algorithms that decide in which order
  the simulators step and exchange values, also with algebraic loops and changing step sizes. Gomes et al. [34]
  give an overview of the field and name stability and accuracy as open research needs.
- **Agents and simulation models:** Wang [35] finds that a Modelica model may compile and run and still violate its
  physics or its requirements. Frochte et al. [36] show that a description and data often leave several models
  possible. Both are arguments for a precise model as the input.

**Where SnakeOIL stands:** it has nothing for co-simulation yet, neither in version 0.2.1 nor as a goal. Its parts,
ports and connections can describe which simulators there are and how they are connected; step sizes, the
order of the exchange and errors of the coupling have no form in the language.

**What was not found:** a readable model that states the simulators, the requirements *and* what the coupling must
guarantee (order of the exchange, step size, error), as the input from which an agent builds the co-simulation
and against which the result is checked. The parts exist separately in the work above. This is a possible place
for SnakeOIL, not an achievement of it.

## How the search was done

- About thirty web searches: Python and SysML v2, other notations for SysML v2, specifications for agents,
  spec-driven development, model-driven engineering with language models, formal checks of SysML v2,
  numerics and co-simulation. In addition nine searches on GitHub, and two lists: *awesome-sysml* [26], and *agentlanguages.dev*
  [27] with 85 languages, of which only the first part was read.
- The entries rest on the projects' own documentation, on abstracts, and for the papers on SysML v2 and
  co-simulation, the verification of scenarios, SysMLv2Assure, INSPECTA,
  SpecLogician and UFL partly on search summaries. **No project was installed or tried, and the papers were
  not read in full.**
- The section on established formal methods was taken over from an earlier note of 2026-12-29 and rests
  partly on general knowledge. The entries with a source number were looked up again; Event-B, SCADE, TLA+, F*,
  Why3 and the standards were not.
- Not covered: closed commercial tools in depth, patents, and work that is not in English.
- The field moves fast; OpenSysML, for example, was published on GitHub in August 2026. The table is a
  snapshot, and a missing project is a reason to correct it.

The search was done with an AI assistant (Claude). It is evidence of a careful look, not proof that nothing
comparable exists.

## Sources

1. G. Resing, *Unlocking the V-Model: A Blueprint for Agentic Automotive Development*, 8 December 2025.
   <https://www.code-to-road.eu/blog/agentic-automotive-dev>
2. D. Rosenberg, B. Moberley, R. Hefner, *Extending AI-Assisted MBSE for Agentic Software Synthesis*, 10 June
   2026. <https://www.parallelagile.com/papers/ai-assisted-mbse-agentic-software-synthesis.html>
3. M. Deja, *tok: a textual concrete syntax of BPMN and DMN for humans and AI agents*, 2026.
   <https://arxiv.org/abs/2611.07945>
4. A. Canedo, *Architecture as Capability Equalizer for Coding Agents*, 2026.
   <https://arxiv.org/abs/2608.21747>
5. *Sysprose*. <https://github.com/cosmindxu/sysprose>
6. *OpenSysML*. <https://github.com/Open-MBEE/OpenSysML>
7. *SysMD Notebook*. <https://github.com/tukcps/SysMD>
8. *SysMLv2Assure* (MontiCore, RWTH Aachen). <https://monticore.github.io/sysmlv2/>
9. *Model-based Development for seL4 Microkit/Rust with Integrated Formal Methods using HAMR*.
   <https://sos-vo.org/node/109659>
10. *ArcLang*. <https://github.com/Mbaroudi/arclang>
11. *sysml2py* <https://github.com/Westfall-io/sysml2py>, *sysmlpy* <https://github.com/mycr0ft/sysmlpy>,
    *sysml2kit* <https://github.com/jman4162/sysml2kit>
12. *Allium*, JUXT. <https://github.com/juxt/allium>
13. *Quint*. <https://github.com/quint-co/quint>; G. Moreira, *Reliable Software in the LLM Era*, 2025.
    <https://quint.sh/posts/llm_era>
14. *FizzBee*. <https://github.com/fizzbee-io/fizzbee>
15. *Requirements analysis: catching requirement bugs before they become code*, Kiro.
    <https://kiro.dev/blog/deep-spec-analysis/>
16. H. Lin et al., *Imandra CodeLogician: Neuro-Symbolic Reasoning for Precise Analysis of Software Logic*,
    2026. <https://arxiv.org/abs/2601.11840>; *SpecLogician*.
    <https://docs.imandra.ai/universe/spec_logician/introduction/>
17. *Intent*. <https://github.com/lhaig/intent>
18. K. H. Levin et al., *Effective LLM-Driven Code Generation with Pythoness*, 2025.
    <https://arxiv.org/abs/2501.02138>
19. M. S. Alnæs et al., "Unified Form Language", *ACM Transactions on Mathematical Software*, 2014.
    <https://doi.org/10.1145/2566630>; M. Lange et al., *Devito: Towards a generic Finite Difference DSL using
    Symbolic Python*, 2016. <https://arxiv.org/abs/1609.03361>
20. C. Yang, *A Judge Agent Closes the Reliability Gap in AI-Generated Scientific Simulation*, 2026.
    <https://arxiv.org/abs/2603.25780>
21. B. Guo et al., *Verified Numerics from Natural Language: Teaching a Small Language Model to Write
    Groundwater-Flow Solvers*, 2026. <https://arxiv.org/abs/2612.01303>
22. A. Solovyev et al., "Rigorous Estimation of Floating-Point Round-Off Errors with Symbolic Taylor
    Expansions", *ACM Transactions on Programming Languages and Systems*, 2018.
    <https://doi.org/10.1145/3230733>
23. R. J. George et al., *FloatLib: Verified Floating-Point Arithmetic and Numerical Computation in Lean*,
    2026. <https://arxiv.org/abs/2609.19352>
24. V. Molnár et al., "Towards the Formal Verification of SysML v2 Models", *MODELS Companion*, 2024.
    <https://doi.org/10.1145/3652620.3687820>
25. K. Fountoulakis et al., *Trustworthy Numerical Software in the Age of AI: What Would Turing Do?*, 2026.
    <https://arxiv.org/abs/2611.21570>
26. *Awesome SysML v2*. <https://github.com/mycr0ft/awesome-sysml>
27. *agentlanguages.dev*. <https://agentlanguages.dev/>
28. T. Zimmermann, M. Manoury, K. Lindow, "SysML v2 for Automated Co-simulation from Systems Architecture
    Models", *Conference on Systems Engineering Research*, 2024.
    <https://doi.org/10.1007/978-3-031-62554-1_4>
29. T. Zimmermann, J. Cederbladh, E. Konietzko, P. Lünnemann, "Bridging conceptual models and numerical domains:
    a semantic integration approach for federated co-simulation in MBSE", *Software and Systems Modeling*, 2026.
    <https://doi.org/10.1007/s10270-026-01396-4>
30. E. Rosenlund, J. Cederbladh, J. Naeser, R. Hällqvist, "Exemplifying SysML V2 as a Driver for Co-Simulation
    Using Open Standards", *INCOSE EMEASEC 2026*. <https://doi.org/10.65351/emeasec26.015>
31. *mosaik*. <https://mosaik.readthedocs.io/en/latest/overview.html>
32. S. Hansen et al., "Verification and synthesis of co-simulation algorithms subject to algebraic loops and
    adaptive steps", *International Journal on Software Tools for Technology Transfer*, 2022.
    <https://doi.org/10.1007/s10009-022-00686-8>
33. *Functional Mock-up Interface (FMI)*. <https://fmi-standard.org/>
34. C. Gomes, C. Thule, D. Broman, P. G. Larsen, H. Vangheluwe, *Co-simulation: State of the art*, 2017.
    <https://arxiv.org/abs/1702.00686>
35. Z. Wang, *Beyond Executable Models: The Pufibara Agent Harness and the Modelica Agent Workflow Benchmark for
    Physical System Modeling*, 2026. <https://arxiv.org/abs/2608.23653>
36. J. Frochte et al., *LLM Agents as Suppliers of Physical System Models: Calibration and Acceptance in
    Modelica*, 2026. <https://arxiv.org/abs/2610.25019>
37. *Overture Tool* (VDM). <https://www.overturetool.org/>
38. *AGREE*, the Assume Guarantee Reasoning Environment. <https://loonwerks.com/tools/agree.html>
39. *Resolute*. <https://loonwerks.com/tools/resolute.html>
40. S. Smith, M. Sayari Nejad, A. Wassyng, *Building Confidence in Scientific Computing Software Via Assurance
    Cases*, 2019. <https://arxiv.org/abs/1912.13308>
41. *FRET*, NASA. <https://github.com/NASA-SW-VnV/fret>
42. *P*. <https://p-org.github.io/P/>
43. *Alloy*. <https://alloytools.org/>
44. *KeYmaera X*. <https://keymaerax.org/>
45. *Dafny*. <https://dafny.org/>
46. *Frama-C*. <https://frama-c.com/>
47. *Gappa*. <https://gappa.gitlabpages.inria.fr/>
48. *Daisy*. <https://github.com/malyzajko/daisy>
49. *Spec Kit*, GitHub. <https://github.com/github/spec-kit>
50. *OpenSpec*. <https://github.com/Fission-AI/OpenSpec>
51. V. H. Nguyen, T. Nguyen, *SDAD: Spec-Driven Agentic Development for the AI-Native SDLC*, 2026.
    <https://arxiv.org/abs/2608.20341>
52. R. Wei et al., *Formal-Method-Guided Vibe Coding: Closing the Verification Loop on AI-Generated Safety-Critical
    Software Through Model-Driven Engineering*, 2026. <https://arxiv.org/abs/2606.22413>
