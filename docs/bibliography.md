# Bibliography

The work that SnakeOIL is built on or learned from. Collected on 2026-12-31 from the repository, its
branches and its history. Each section says how a source was used, because *used*, *tried* and *read
about* are not the same. The exact versions and licences of the software are in `sbom.cdx.json`.

## Inspiration

- CommitStrip, *A very comprehensive and precise spec*, comic, 25 August 2016.
  <https://www.commitstrip.com/en/2016/08/25/a-very-comprehensive-and-precise-spec/>

## The standard and its reference tools

SnakeOIL translates into this standard, and its results are checked with the pilot implementation.

- Object Management Group, *OMG System Modeling Language (SysML), Version 2.0*, September 2025.
  <https://www.omg.org/spec/SysML/2.0/>
- Object Management Group, *Kernel Modeling Language (KerML), Version 1.0*, September 2025.
  <https://www.omg.org/spec/KerML/1.0/>
- *SysML v2 Pilot Implementation*, release 2026-09.1.
  <https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation>
- *SysML v2 Release* (example models and libraries), release 2026-09.1.
  <https://github.com/Systems-Modeling/SysML-v2-Release>.
  Ten of its examples are ported in `omg-examples/`; `omg-examples/NOTICE.md` lists them with their
  copyright holders.

## Language and code standard

- Python Software Foundation, *Python 3.12*. <https://docs.python.org/3.12/>. The dialect uses its syntax,
  and the translator reads models with its `ast` module.
- *PEP 8 – Style Guide for Python Code*. <https://peps.python.org/pep-0008/>
- *PEP 257 – Docstring Conventions*. <https://peps.python.org/pep-0257/>
- *PEP 484 – Type Hints*. <https://peps.python.org/pep-0484/>
- *Google Java Style Guide*. <https://google.github.io/styleguide/javaguide.html>
- *Google Shell Style Guide*. <https://google.github.io/styleguide/shellguide.html>

## Method

- A. Mavin, P. Wilkinson, A. Harwood, M. Novak, "Easy Approach to Requirements Syntax (EARS)", *17th IEEE
  International Requirements Engineering Conference*, 2009, pp. 317–322.
  <https://doi.org/10.1109/RE.2009.9>. The requirements in `specs/` are written in this form.

## Software used in development

- Checks and tests: *mypy* <https://github.com/python/mypy>, *pyright*
  <https://github.com/microsoft/pyright>, *ty* <https://github.com/astral-sh/ty>, *Ruff*
  <https://github.com/astral-sh/ruff>, *complexipy* <https://github.com/rohaquinlop/complexipy>, *pytest*
  <https://github.com/pytest-dev/pytest>
- Environment: *Eclipse Temurin* (Java 21) <https://adoptium.net/>, *Podman* <https://podman.io/>,
  *bubblewrap* <https://github.com/containers/bubblewrap> (the box of the overlay prototype)
- Bill of materials: *CycloneDX* <https://cyclonedx.org/>
- Editor mode: *GNU Emacs* <https://www.gnu.org/software/emacs/>, *YASnippet*
  <https://github.com/joaotavora/yasnippet> and, on a development branch, *elkjs* (Eclipse Layout Kernel)
  <https://github.com/kieler/elkjs>
- AI assistance: *Claude Code* with Claude models, Anthropic. How it was used is described in
  [Use of AI](ai-use.md).

## Formal methods, tried in experiments

Not part of a release. The experiments are in `specs/snakeoil/prototype/` (`proof`, `newton`,
`theorem`, `iteration`, `prover-model`).

- L. de Moura, N. Bjørner, "Z3: An Efficient SMT Solver", *TACAS 2008*, LNCS, pp. 337–340.
  <https://doi.org/10.1007/978-3-540-78800-3_24>
- Y. Yu, P. Manolios, L. Lamport, "Model Checking TLA+ Specifications", *CHARME 1999*, LNCS, pp. 54–66.
  <https://doi.org/10.1007/3-540-48153-2_6>. Describes TLC, the model checker that was tried.
- L. de Moura, S. Ullrich, "The Lean 4 Theorem Prover and Programming Language", *CADE 28*, LNCS, 2021,
  pp. 625–635. <https://doi.org/10.1007/978-3-030-79876-5_37>
- The mathlib Community, "The Lean Mathematical Library", *CPP 2020*, pp. 367–381.
  <https://doi.org/10.1145/3372885.3373824>
- *The Rocq Prover* (formerly Coq). <https://rocq-prover.org/>

Open models that were tried as writers of proofs:

- Y. Lin et al., *Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and
  Self-Correction*, 2025. <https://arxiv.org/abs/2508.03613>
- Z. Li et al., *Goedel-Code-Prover: Hierarchical Proof Search for Open State-of-the-Art Code
  Verification*, 2026. <https://arxiv.org/abs/2603.19329>
- H. Wang et al., *Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement
  Learning*, 2025. <https://arxiv.org/abs/2504.11354>. The distilled 8B model was tried.
- D. Ma et al., *OProver: A Unified Framework for Agentic Formal Theorem Proving*, 2026.
  <https://arxiv.org/abs/2605.17283>

## Consulted, not used

These were found while looking for related work or options. The recent preprints were **found by title
and summary, not read in full**; nothing in SnakeOIL depends on them.

Projects with similar aims, and the sources about them, are in [Related work](related-work.md).

Related projects:

- *sysml2kit*, Python tooling for SysML v2. <https://github.com/jman4162/sysml2kit>
- *Bend 2*. <https://github.com/bendlang/bend>

Rounding errors in proofs:

- S. Boldo, G. Melquiond, "Flocq: A Unified Library for Proving Floating-Point Algorithms in Coq", *20th
  IEEE Symposium on Computer Arithmetic*, 2011, pp. 243–252. <https://doi.org/10.1109/ARITH.2011.40>
- *FloatSpec*. <https://reservoir.lean-lang.org/@Beneficial-AI-Foundation/FloatSpec>
- S. Boldo et al., *Trusting Computations: a Mechanized Proof from Partial Differential Equations to
  Actual Program*, 2012. <https://arxiv.org/abs/1212.6641>

Evidence for scientific software:

- S. Smith, M. Sayari Nejad, A. Wassyng, *Building Confidence in Scientific Computing Software Via
  Assurance Cases*, 2019. <https://arxiv.org/abs/1912.13308>
- J. Wang et al., "Code Verification and Solution Verification framework in pin-resolved neutron transport
  code MPACT", *Annals of Nuclear Energy* 178, 109365, 2022.
  <https://doi.org/10.1016/j.anucene.2022.109365>
- J. D. Jakeman, L. A. Barba, J. R. R. A. Martins, T. O'Leary-Roseberry, *Verification and Validation for
  Trustworthy Scientific Machine Learning*, 2025. <https://arxiv.org/abs/2502.15496>
- C. Bhave et al., *Bridging the Gap on AI-Assisted Scientific Software Development Through Transparency
  and Traceability*, 2026. <https://arxiv.org/abs/2605.17675>

Agents, specifications and verified code:

- V. H. Nguyen, T. Nguyen, *SDAD: Spec-Driven Agentic Development for the AI-Native SDLC*, 2026.
  <https://arxiv.org/abs/2608.20341>
- R. Wei et al., *Formal-Method-Guided Vibe Coding: Closing the Verification Loop on AI-Generated
  Safety-Critical Software Through Model-Driven Engineering*, 2026. <https://arxiv.org/abs/2606.22413>
- Z. Ye et al., *VERINA: Benchmarking Verifiable Code Generation*, 2025.
  <https://arxiv.org/abs/2505.23135>
- M. Erfan et al., *From Natural Language to Verified Code: Toward AI Assisted Problem-to-Code Generation
  with Dafny-Based Formal Verification*, 2026. <https://arxiv.org/abs/2604.22601>
- Y. Du, C. Wang, H. Wang, *Position Paper: Programming Language Techniques for Bridging LLM Code
  Generation Semantic Gaps*, 2025. <https://arxiv.org/abs/2507.09135>
- A. Ryan et al., *Can Open-Weight LLMs Produce Kernel-Verified Coq Proofs? A Pilot Study*, 2026.
  <https://arxiv.org/abs/2608.05420>
