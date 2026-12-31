# Design executable delivery contracts

**Priority:** Now
**Status:** Closed — Completed
**Created:** 2026-12-31
**Closed:** 2026-12-31
**Permission:** Human explicitly requested this audit task, skill design, implementation and canonical Agent Core delivery. No live harness changes, actual Sync/Git contract implementation, or unrelated worktree policy changes.

## Goal

Let the human approve reusable, cheap and inspectable outcome contracts whose mechanical proof is executable, instead of repeatedly refining agent instructions or trusting a model's completion claim. Preserve the human's control over when a workflow starts.

## Accepted direction

- Every executable contract has one recognizable entry point: `verify-<outcome>.<extension>`. Other implementation files are fine. The human recognizes the prefix; agents choose an appropriate runtime, including Windows-compatible choices where relevant.
- Select the smallest reliable mechanism for each outcome: schema/linter for structure, independent verifier for observable state, executable workflow for authorized deterministic operations plus evidence. A model-written status or receipt is not independent proof.
- The executable entry point (or its helper) generates its compact receipt directly from observed execution and exposes its usage; the executing agent invokes and presents it without loading this design skill. No fabricated receipt on invocation failure.
- Prefer existing checks, owning repositories and code as memory. No universal framework, extra judging LLM, mandatory language, or new ceremony. Distinguish human/agent judgment from mechanical conditions.
- Design individual contracts with human approval of consequential conditions, proof and boundaries. Contract creation does not authorize triggering or executing the underlying workflow.

## Deliverables and acceptance

1. A focused Agent Core skill, following the current Skill Design Guide, that helps agents design, propose and implement approved contracts proportionately.
2. Living design rationale and selected manifest/catalogue integration; preserve existing verifiers and authority boundaries.
3. Verify changed source, references and distribution readiness; publish to Agent Core main and record the verified remote revision. Distinguish canonical source from installation/adoption and actual behavioral efficacy.

## Relevant context

- [Skill Design Guide](../../../docs/skill-design-guide.md) — existing executable verifier convention and maintainer requirements.
- [Technical Design](../../../skills/technical-design/SKILL.md) — Explore and Develop; avoid duplicating general design.
- [Prevent context loss and verify durable execution delivery](../agent-builder/2026-12-30--prevent-context-loss-and-verify-durable-delivery.md) — related reliability problem; actual Sync and Git/worktree contracts belong to separately authorized work.
- [Executable Agent Builder memory](../agent-builder/2026-12-30--executable-agent-builder-memory.md) — existing implementation investigation, not superseded.
- [Preview verifier example](https://github.com/chingfhen/agent-workspace-infra/blob/ddf47b555d2063c77879a3bf36f9077846e5c793/scripts/verify-preview.sh) — concrete code-as-memory mechanism with a bounded proof.

## Outcome and verification

Implemented [Delivery Contract Design](https://github.com/chingfhen/agent-core/blob/8fa2f2185791f1bed661ca722f24787c6a7f0a30/skills/delivery-contract-design/SKILL.md), with the [living design rationale](https://github.com/chingfhen/agent-core/blob/8fa2f2185791f1bed661ca722f24787c6a7f0a30/docs/delivery-contract-design.md). Selected the personal skill in the shared manifest, reconciled the catalogue, and linked the authoring skill from the existing verifier convention in the Skill Design Guide. No new central verifier service, runtime dependency, mandatory schema, or additional execution gate.

Canonical source [commit `8fa2f2185791`](https://github.com/chingfhen/agent-core/commit/8fa2f2185791f1bed661ca722f24787c6a7f0a30) was fast-forward published to Agent Core main, and all five changed files read back byte-for-byte at main. Pre-publication consistency checks established matching manifest/catalogue skill sets, unique IDs, skill name, and existence of affected Markdown targets. The existing [Agent Core checks run 52961055546](https://github.com/chingfhen/agent-core/actions/runs/52961055546) passed on **Linux and Windows** (`python -m unittest discover -s tests -v` on both). The full suite ran in CI, not on a local checkout; remote-only publication produced no local or unpublished scoped changes.

**Receipt refinement (2026-12-31):** Human explicitly approved making the executable responsible for receipt generation, not the executing agent. [Refined skill source](https://github.com/chingfhen/agent-core/blob/3edb7305683c273a05989c75cfca6ec8a9798302/skills/delivery-contract-design/SKILL.md) and [matching design rationale](https://github.com/chingfhen/agent-core/blob/3edb7305683c273a05989c75cfca6ec8a9798302/docs/delivery-contract-design.md) at commit `3edb7305683c` make this explicit, including executable usage independent of the authoring skill and reporting the actual invocation failure. Both changed source files and exact scoped diff checked at that revision; original CI evidence above covers the prior source, and the current refinement is a Markdown-only change covered by normal push CI. No new runtime dependency, receipt schema, separate delivery-time skill or contract implementation. This closes the approved authoring refinement.

The requested skill-source work is complete. No live harness was installed or changed; fresh-session activation and actual contract-authoring effectiveness are unvalidated. No individual Sync, Git delivery, PR, worktree or other workflow contract was implemented. Those remain with their existing owners/tasks, under separate authority. Normal adopted-harness use can supply representative evidence for future refinement.
