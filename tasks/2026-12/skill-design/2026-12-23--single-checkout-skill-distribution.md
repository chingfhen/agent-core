# Task: Support one safe Agent Core checkout on the engineering workspace

**File:** tasks/2026-12/skill-design/2026-12-23--single-checkout-skill-distribution.md
**Created:** 2026-12-23
**Last Updated:** 2026-12-23

## Current

**Priority:** Next
**Status:** Active

**Goal:** The rebuilt Sprite/OpenCode workspace should have one durable Agent Core Git checkout that can serve as the human's development checkout and trusted skill-distribution source without compromising reliably published canonical skills or losing local development work.

**Deliverables:** Evidence-led design of the smallest compatible source/distribution contract; after separate design/implementation approval, implement and test required Agent Core changes (or demonstrate no change is needed), reconcile canonical guidance and existing sync/manifest/installation contracts, then hand the verified setup contract to Infra. Runtime adoption belongs to the new workspace rebuild.

**Success Bar:** On the agreed topology, one persistent Agent Core clone suffices. The selected harness receives the intended approved committed canonical skill payload; dirty/uncommitted, unpublished or unapproved feature-branch work never silently becomes global behavior. Development can continue without losing changes or disrupting other agents; status and freshness are observable, failures preserve last-good install and recovery is straightforward. Existing one-target-only multi-harness sync, explicit selection, ownership/fingerprint safety, retirement, transaction/recovery, canonical publication and support for existing Windows/Linux and Pi/Devin/Codex/Claude/OpenCode consumers are preserved or changed only with explicitly accepted compatibility decisions. No second independently maintained clone, hand-maintained installed copies, or hidden parallel source of authority.

**Chosen Direction:** On December 23 the human explicitly changed the previous preference for separate trusted and development clones: one will do. A single durable checkout on Sprites 2 is the requirement, not a chosen technical implementation and not a request to remove either existing checkout today. Keep the current fixed ~/.agent-core and guarded clean-main contract operative until approved replacement. Distinguish a Git clone from necessary derived installed skill copies and temporary staging. Do not weaken provenance or approval to save a directory.

**Current State:** Infra currently maintains ~/.agent-core as trusted distribution checkout and ~/workspace/agent-core as development checkout. Agent Core docs and implementation deliberately constrain canonical sync to approved committed content and fixed source, with safeguards for dirty/non-main or unfinished states. The current five-harness distribution redesign is source-delivered; its existing task retains outstanding adoption/validation. A different filesystem arrangement has not yet been designed or tested.

**Next Action:** Once the architecture discussion establishes the intended workspace topology (or an earlier explicit request for read-only investigation), inspect the current Bootstrap/CLI/source-selection/distribution implementation, tests and contracts. Compare simple safe approaches (e.g. using one canonical checkout with guarded sync or consuming a verified committed revision without relying on dirty working files), and identify behavior differences, threat/failure cases and migration costs. Recommend the smallest sound option and obtain approval before edits. If source changes aren't needed, explain the evidence and issue the minimal Infra integration contract; don't create infrastructure merely to satisfy a task.

**Blockers:** Read-only investigation is possible; final design depends on the [workspace context architecture discussion](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md). No integration/replacement or live adoption until approved design, appropriate source delivery and separately authorized rebuild.

**Permission Boundary:** Only task and index creation/publication was approved here. Do not edit skills, source, manifests, docs, installed copies, permissions, repo configuration or live Sprite; do not remove/relocate either current clone, discard local files, create/switch branches or publish source without applicable authorization. Honor Agent Core's steward rules and explicit skill-edit gates; keep trusted source and distribution unchanged until approved cutover.

## Design and acceptance questions

- What exactly does the current installer and sync command trust (origin, canonical revision, local branch/cleanliness, selected manifest, checkout path)? What happens during development on feature branch, dirty main, unpublished commits, interrupted Git operations, concurrent installs or an unavailable remote? Distinguish actual code behavior from intended contracts.
- How do we prove which committed revision and selected payload is installed, preserve one-target-only reconciliation, safe retirement and recovery, and avoid stale or unapproved skill behavior? A new checkout arrangement alone is not evidence of safe sync. Consider offline/failure semantics without weakening existing protections.
- Can existing mechanisms satisfy the human's one-clone requirement? What data or staging is necessarily derived, what is unnecessary duplication, and how would the new layout support developing Agent Core while maintaining the trusted installed skills? Compare alternatives with security, routine operational friction, maintenance and compatibility.
- Form a bounded regression matrix: approved committed main sync, modified/dirty workspace, unpublished/feature-branch source, concurrent/interrupted sync, exact harness selection, existing install/retirement, failure preserving last-good copies, expected source freshness/receipts, clean rebuild bootstrap, and preservation of independent data. Reuse existing tests and representative validation; no generalized distributor rewrite. Clearly distinguish tests in source CI from actual new Sprite and fresh-session evidence.
- Inspect both legacy checkouts only if specifically authorized during migration; identify unique commits/untracked/ignored data and recovery before any eventual retirement. No destructive cleanup as part of this design task.

## Resume Context

### Required before design
- [Agent Core AGENTS.md](../../../AGENTS.md), [permissions](../../../permissions.md), [operating manual](../../../docs/agent-core-operating-manual.md), [README](../../../README.md) — current canonical/source/sync contract and gates. Inspect actual implementation, manifest and tests linked there.
- [Existing multi-harness distribution task](2026-12-10--retire-unused-skills.md) — retain delivered behavior and outstanding runtime acceptance, do not duplicate the general sync revamp.
- [Workspace context architecture](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md) and [Infra desired inventory](https://github.com/chingfhen/agent-workspace-infra/blob/main/workspaces/repositories.json) — approved or unresolved new layout and real provisioning assumptions.
- [Technical Design](../../../skills/technical-design/SKILL.md) — consequential choice exploration and proposal.

### Conditional
- [Sprites 2 rebuild](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--sprites-2-workspace-rebuild.md) — integration and runtime acceptance once design is approved; coordinate implementation sequencing.
- [Workspace configuration](../../../docs/workspace-configuration.md) — context and native loading boundaries if affected. Do not redesign unrelated Agent Builder behavior.
