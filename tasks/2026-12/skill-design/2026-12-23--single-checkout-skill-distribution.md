# Task: Support one safe Agent Core checkout on the engineering workspace

**File:** tasks/2026-12/skill-design/2026-12-23--single-checkout-skill-distribution.md
**Created:** 2026-12-23
**Last Updated:** 2026-12-25

## Current

**Priority:** Next
**Status:** Closed — Cancelled (design superseded; not implemented)

**Goal:** The rebuilt Sprite/OpenCode workspace should have one durable Agent Core Git checkout that can serve as the human's development checkout and trusted skill-distribution source without compromising reliably published canonical skills or losing local development work.

**Deliverables:** Evidence-led design of the smallest compatible source/distribution contract; after separate design/implementation approval, implement and test required Agent Core changes (or demonstrate no change is needed), reconcile canonical guidance and existing sync/manifest/installation contracts, then hand the verified setup contract to Infra. Runtime adoption belongs to the new workspace rebuild.

**Success Bar:** On the agreed topology, one persistent Agent Core clone suffices. The selected harness receives the intended approved committed canonical skill payload; dirty/uncommitted, unpublished or unapproved feature-branch work never silently becomes global behavior. Development can continue without losing changes or disrupting other agents; status and freshness are observable, failures preserve last-good install and recovery is straightforward. Existing one-target-only multi-harness sync, explicit selection, ownership/fingerprint safety, retirement, transaction/recovery, canonical publication and support for existing Windows/Linux and Pi/Devin/Codex/Claude/OpenCode consumers are preserved or changed only with explicitly accepted compatibility decisions. No second independently maintained clone, hand-maintained installed copies, or hidden parallel source of authority.

**Chosen Direction:** On December 25 the human finalized the existing cross-machine installation contract: retain `~/.agent-core/` as the dedicated canonical clean-main distribution/CLI checkout on every consumer machine; keep `~/workspace/agent-core/` as the ordinary, independent development checkout on Sprite. Only development machines need the second clone. The December 23 one-clone direction is superseded. A temporary committed worktree could isolate publication from dirty development files, but would introduce trusted-launcher/source-path, transaction, recovery and cross-harness compatibility changes without meaningful operational benefit. No custom checkout path, symlink or staging distributor is needed.

**Current State:** The December 25 final rebuild review inspected the current bootstrap, sync engine and Infra wrapper/catalog integration: the canonical path is fixed; Infra validates origin/main, branch, worktree safety and freshness before invoking publication; the development checkout is independently enrolled. The human clarified the fixed path is a deliberate portable installation convention. Existing implementation remains unchanged, and there is no prerequisite Agent Core redesign for Sprites 2. This task was cancelled, not delivered or runtime-tested.

**Next Action:** None for this task. Proceed with [Sprites 2 rebuild](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--sprites-2-workspace-rebuild.md) using the unchanged [Agent Core distribution contract](../../../docs/consumer-repo-enrollment.md). Any future distribution redesign requires an actual evidenced problem and new approval.

**Blockers:** None for the cancelled task. Ordinary canonical publication and fresh Sprite adoption remain subject to existing integration and acceptance gates in their owning tasks.

**Permission Boundary:** December 25 documentation-only cancellation and index reconciliation authorized; do not edit production skills/source/manifests, change installed state, relocate either clone, publish implementation or provision live resources. Prior design questions below are historical, non-actionable.

## Historical design and acceptance questions (superseded; do not execute)

- What exactly does the current installer and sync command trust (origin, canonical revision, local branch/cleanliness, selected manifest, checkout path)? What happens during development on feature branch, dirty main, unpublished commits, interrupted Git operations, concurrent installs or an unavailable remote? Distinguish actual code behavior from intended contracts.
- How do we prove which committed revision and selected payload is installed, preserve one-target-only reconciliation, safe retirement and recovery, and avoid stale or unapproved skill behavior? A new checkout arrangement alone is not evidence of safe sync. Consider offline/failure semantics without weakening existing protections.
- Can existing mechanisms satisfy the human's one-clone requirement? What data or staging is necessarily derived, what is unnecessary duplication, and how would the new layout support developing Agent Core while maintaining the trusted installed skills? Compare alternatives with security, routine operational friction, maintenance and compatibility.
- Form a bounded regression matrix: approved committed main sync, modified/dirty workspace, unpublished/feature-branch source, concurrent/interrupted sync, exact harness selection, existing install/retirement, failure preserving last-good copies, expected source freshness/receipts, clean rebuild bootstrap, and preservation of independent data. Reuse existing tests and representative validation; no generalized distributor rewrite. Clearly distinguish tests in source CI from actual new Sprite and fresh-session evidence.
- Inspect both legacy checkouts only if specifically authorized during migration; identify unique commits/untracked/ignored data and recovery before any eventual retirement. No destructive cleanup as part of this design task.

## Historical review references (not a resume assignment)

### Required before design
- [Agent Core AGENTS.md](../../../AGENTS.md), [permissions](../../../permissions.md), [operating manual](../../../docs/agent-core-operating-manual.md), [README](../../../README.md) — current canonical/source/sync contract and gates. Inspect actual implementation, manifest and tests linked there.
- [Existing multi-harness distribution task](2026-12-10--retire-unused-skills.md) — retain delivered behavior and outstanding runtime acceptance, do not duplicate the general sync revamp.
- [Workspace context architecture](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md) and [Infra desired inventory](https://github.com/chingfhen/agent-workspace-infra/blob/main/workspaces/repositories.json) — approved or unresolved new layout and real provisioning assumptions.
- [Technical Design](../../../skills/technical-design/SKILL.md) — consequential choice exploration and proposal.

### Conditional
- [Sprites 2 rebuild](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--sprites-2-workspace-rebuild.md) — integration and runtime acceptance once design is approved; coordinate implementation sequencing.
- [Workspace configuration](../../../docs/workspace-configuration.md) — context and native loading boundaries if affected. Do not redesign unrelated Agent Builder behavior.
