---
title: Git Workflow — Stewardship and Delivery Framework
description: Cross-harness routine Git stewardship, human-controlled delivery, mobile-friendly observability, and executable proof.
updated: 2027-01-02
---

# Git Workflow — Stewardship and Delivery Framework

The [Git Workflow skill](../skills/git-workflow/SKILL.md) is the canonical
behavior source. The former two-entry-point design is preserved at
[Agent Core b682f3a](https://github.com/chingfhen/agent-core/blob/b682f3a2b85d6e0ca38bcc5e23deec9eef48187d/docs/git-workflow-framework.md);
[Git Stewardship](../archive/skills/2027-01-02--git-stewardship/SKILL.md)
is historical. The human approved consolidation and runtime-first selective
loading on January 2. Stewardship is the agent's responsibility, not a separate
activation. This document grants no standing permission.

## Ownership and activation

| Owner | Contract |
| --- | --- |
| Git Workflow | Routine freshness, reconciliation, branch decisions, authorized commit/push, review/integration and verified code delivery. |
| Agent Builder Retrieve | Resolve missing project/task and applicable context; no mutation authority. |
| Agent Builder Sync | Context selection, canonical destination, scoped personal context publication authority and its independent executable proof. |
| Workspace Infra | Provisioning, deterministic repository readiness/inventory and workspace access; cannot confer authority. |
| Delivery Contract | Design or use reusable proof mechanisms; no separate runtime loading when a workflow owns the call. |

The human may invoke Git Workflow early solely to refresh a checkout, later to
establish the coding route, during recovery, or to finish authorized delivery.
The root adapts without a formal mode or mandatory menu; explicit pull/status/
local-only scope prevails. It exposes actual repo, branch, freshness and
meaningful route succinctly. No blanket commit, push, merge, deployment or
new worktree from invocation. Routine safe refresh and Git operations within
authority are agent-owned.

## Route, authority and continuity

For substantial code work settle delivery before edits risk being stranded.
Recommend the simplest allowed option: direct, feature branch only, branch and
PR/MR, existing approved route, or explicit local-only. Show exact proposal and
effects in native selectable options (plain-text fallback); branch creation and
adoption always need explicit approval. Already agreed terms get cheap
observability rather than reconfirmation. Merge and branch retirement need
explicit authorization; stricter project policy prevails.

For an existing associated task, include the narrowly scoped route record in
the delivery proposal/approval by default, then use Sync for that checkpoint
only. Persist repo/ref, destination, permitted effects, approval evidence and
stopping point; update only if changed. No task purely for Git, no autonomous
capture or closure, no new schema. A task records authority provenance rather
than conferring authority itself. Keep the context repo separate; Sync owns its
direct-to-canonical-main publication semantics and verifier. Existing one-time
authority and project write gates remain intact.

**Worktrees are deferred:** no new worktrees through Git or harness mechanisms,
no automatic retirement of existing ones. Inspect relevant existing state and
preserve unique work; if safe checkout/writer conditions are missing, surface
the blocker instead of inventing isolation or cleanup.

## Runtime-first execution

Routine state/freshness, decision handling, scoped commit/push and contract
invocation remain in the root. Read only references whose action applies:

- [Branch lifecycle](../skills/git-workflow/references/branch-lifecycle.md) —
  create/adopt/switch/retire branches or resolve detached/unborn starting point.
- [Reconcile and recover](../skills/git-workflow/references/reconcile-and-recover.md) —
  dirty overlap, divergence, failed/uncertain action or unexpected state.
- [Review and integration](../skills/git-workflow/references/review-and-integration.md) —
  manage PR/MR, review/readiness/merge and concise review evidence. It routes
  to the individual provider references for actual host operations.

## Delivery contract

[verify-git-delivery.py](../skills/git-workflow/scripts/verify-git-delivery.py)
travels with the selected skill. The caller anchors the approved URL/ref and
reviewed SHA before publication, then the executable performs read-only final
verification and emits its compact receipt. The default checks selected checkout
HEAD, tracked/nonignored local residue, effective push URL and exact live remote
ref. Explicit bounded path scope is permitted for known protected unrelated
work, not to omit inconvenient changes. Optional authorized GitHub CLI queries
verify actual PR head/source/target/state and, for a merged PR, its integration
revision at target. A moved tip requires reconciliation/reverification; stale
tracking refs or agent-written receipts cannot pass.

One run at an agreed delivery boundary replaces manual final readback. No
per-commit or status verification ritual; Sync consumes its own verifier, not
both. Native Git branch proof needs no host CLI. Remote-only and unsupported
provider routes use actual supported readbacks and disclose missing executable
proof/local visibility. No new adapters, credentials, background hooks or
mandatory task ledger. The receipt proves declared Git delivery, not general
test/quality, deployment, human acceptance or other checkouts.

## Verification and rollout

[Acceptance scenarios](../tests/git-workflow-scenarios.md) are specifications;
the [Git delivery fixtures](../tests/test_verify_git_delivery.py) exercise real
isolated local Git and mocked GitHub evidence. Canonical source, distribution
readiness, installed adoption and fresh-session behavior remain distinct.
Retire unchanged fingerprint-owned predecessor copies through the normal
selected-harness sync; no arbitrary cleanup or forced installation. Preserve
the existing [project-specific authority](../permissions.md) and legacy
consumer gates. Validate a real code delivery and an independent fresh-agent
handoff without repeating the Playground acceptance exercise.
