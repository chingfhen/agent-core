# Task: Establish Improve Skill for cumulative skill improvement

**File:** tasks/2027-01/skill-design/2027-01-03--improve-skill.md
**Created:** 2027-01-03
**Last Updated:** 2027-01-03

## Current

**Priority:** Now — first of the four post-Playground review workstreams.
**Status:** Active — human approved a dedicated Improve Skill direction; detailed design and implementation approval/adoption remain.

**Goal:** Improve the quality of successive agent/product iterations so real operational experience becomes reliable improvements rather than recurring human supervision. The founder wants to spend attention on product-market fit, not repeated reviews of avoidable contract, environment or delegation failures.

**Deliverables:** Design and, once authorized, implement a narrowly triggered personal `improve-skill` package, selective experience convention and directly affected design/catalogue/manifest integration. Establish how it diagnoses a real skill failure, decides the smallest effective intervention and verifies the revised behavior. Pilot it on Delivery Contract Create.

**Success Bar:** A fresh maintenance agent given an observed outcome and its owning skill can diagnose whether the issue is activation, instruction, missing knowledge, runtime, tool, permissions or implementation; select and make an evidence-backed change (or justify no change); prevent recurrence where practical through executable checks, and preserve the result at the actual point of use. Ordinary execution remains lean and does not trigger an improvement pass, load an incident history, or autonomously rewrite production skills. Demonstrate a relevant case and near miss, package/reference/manifest integrity, and a realistic fresh-use check when authorized; distinguish source delivery from adoption and measured effectiveness.

**Chosen Direction:** Human explicitly approved a separate `improve-skill` skill on January 3, as a distinct job from context Sync. The prior design review recommended an optional, curated `references/experience.md` per target skill if useful. Treat it as evidence and author-facing experience, not a second runtime instruction body; consolidate rather than append raw logs, promote actionable guidance into the owning skill or tests. Keep general operational lessons/context persistence in Sync, use Skill Design Guide for design conventions, and Workspace Infra for runtime/capability fixes. Confirm the exact interface, activation, ownership and maintainability in collaborative design before editing production skills.

**Current State:** January 2 Playground prototype session succeeded in creating, privately previewing and durably publishing a substantial prototype, but exposed preview-verifier interface mismatch, unavailable approved Python verifier runtime, and zero workers despite an explicit Ambitious Execution invocation. The human sees this as feedback for cumulative improvement, not a reason to redo Playground. Session export was reviewed in ChatGPT (OpenCode session `ses_d29de89faffe1YgAlIELyw5VAh`, 2027-01-02; export filename `Empty message.md`, optionally available in the human's Library). Essential evidence is preserved in the linked follow-up tasks; no live state or token savings independently measured. Existing Sync lessons and workspace-skill references already cover part of this problem; avoid duplication.

**Next Action:** Retrieve this task and the current Skill Design Guide and Sync references. Compare a dedicated narrow skill against extending existing Sync maintenance; respect the accepted separate job and extract/reuse compatible mechanisms. Develop its concise runtime/maintenance interface and evidence convention with the founder; confirm the scope of production implementation, then use the actual Delivery Contract case for evaluation. Do not implement the other three workstreams in this session.

**Blockers:** Detailed design, production edit scope and any actual selected-harness installation/behavior test authorization are not settled by this task creation. No external service/provisioning needed for design.

**Permission Boundary:** January 3 human explicitly approved the Improve Skill direction and requested creation/publication of these four continuation tasks and handoff prompts. The current save is task/index only. Canonical skill implementation, manifest/catalogue reconciliation and publication follow current Agent Core standing permissions once scope is approved; separate live installation, provider setup, paid probes, broader rewrites and unrelated task changes are not authorized by this record. No automatic improvement or self-modification during ordinary execution.

## Proposed design questions to settle

- Human-triggered, target-specific review/maintenance; can explicitly requested Sync route a skill-specific improvement here without recursively triggering Sync? Use existing Lessons, workspace-skill ownership and Skill Design Guide rather than duplicate them.
- Capture compact evidence: task/session/commit or tool result, observed failure or useful success; causal diagnosis, applicability, proposed or verified lesson and test/result. Avoid a mandatory file when a test, canonical instruction or existing evidence already suffices; no global experience registry.
- Improve all relevant owned components (root, conditional references, scripts, tests, model-profile recommendations) rather than add prose by default. Prefer prevention through code/configuration and real evidence when feasible.
- Clarify criteria for changing vs preserving guidance, tests of intended behavior and negative/near-miss interference, durable source/publish/adopt boundaries and human approval of consequential changes. Unknowns remain explicit.
- Move time-sensitive model research into deliberate maintenance (e.g. Ambitious Execution preferences) instead of repeated executor research. Operational model bindings remain the native configuration owner's responsibility.

## Resume Context

### Required before design/source work
- [Skill Design Guide](../../../docs/skill-design-guide.md) — runtime-first pattern, cumulative learning, single ownership, distribution and validation.
- [Agent Builder Sync](../../../skills/agent-builder-sync/SKILL.md), [Lessons](../../../skills/agent-builder-sync/references/lessons.md), [Workspace skills](../../../skills/agent-builder-sync/references/workspace-skills.md) — existing learning/maintenance behavior to reuse without overlap.
- [Delivery Contract reliability](2027-01-03--harden-delivery-contract-authoring.md) — concrete first experience case and evidence.
- [Agent Core steward contract](../../../AGENTS.md) and [standing permissions](../../../permissions.md) — production skill scope, distribution and publication boundaries.

### Conditional
- [Earlier Behaviors and Lessons task](../../2026-11/agent-builder/2026-11-25__behaviors-and-lessons.md) — history of consolidation, not reopened.
- [Python/uv and verifier runtime](../agent-builder/2027-01-03--separate-python-uv-and-provision-verifiers.md) and [Ambitious Execution redesign](../delegation/2027-01-03--refine-ambitious-execution-delegation.md) — independent applications of cumulative improvement.
- [Technical Design](../../../skills/technical-design/SKILL.md) — explore/develop consequential design when requested; use current references.
