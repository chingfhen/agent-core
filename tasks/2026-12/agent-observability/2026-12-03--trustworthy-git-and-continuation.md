# Task: Trustworthy Git and continuation workflows

**File:** tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md
**Created:** 2026-12-03
**Last Updated:** 2026-12-03
**Priority:** Later
**Status:** On Hold

**Goal:** A fresh agent resolves the correct task, repository, checkout, branch, PR and next permitted action from a natural request without requiring the human to remember Git identifiers.

**Current State:** Deferred pending workspace readiness. No Git workflow redesign or implementation approved. This independently continuable scope was retained from the closed [observability rollout task](2026-12-01--trusted-agent-workflows-and-observability.md); the observability design is settled separately.

**Success Bar (provisional):** Agent discovers relevant pending work including authorized remote branches/PRs, reconciles task and actual host/checkout state, identifies material ambiguity, and communicates verified state and next safe action. Preserve dirty/diverged/feature branches, concurrent writers, local/unpublished work, and explicit approval gates for publication, integration and destructive operations. Distinguish published and merged state. Human need not supply discoverable identifiers or become a Git operator.

**Next Action:** When workspace readiness is established and the human asks to resume, review current Agent Builder, Git workflow, infrastructure and actual behavior, investigate gaps and compare proportionate approaches before proposing changes. Consider read-only status/fetch reporting, conservative explicitly requested fast-forward updates and concise verified context receipts; no blind pull/switch/reset/stash or competing helpers. No implementation, worker launch or harness change authorized.

## Context
- Main-only fetch caused an agent to miss a remote feature branch and ask the human to fetch; reconcile actual infrastructure progress rather than assuming the cause is still present.
- The human objected to being told to resume using an unmerged PR identifier they may not know. Discover pending work and preserve useful audit locators without burdening the human.
- [Original Sprite/Agent Builder initiative](../../2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md).
- [Infrastructure readiness handoff PR #4](https://github.com/chingfhen/agent-workspace-infra/pull/4) (historically unmerged; verify actual state).
- [Deferred infrastructure Git workflows](https://github.com/chingfhen/agent-workspace-infra/blob/20261129-workspace-checkpoint/tasks/2026-12/terra/2026-12-01--trusted-git-workflows.md) (historical locator; discover canonical copy if branch changed).
- [Agent Builder](../../../skills/agent-builder/SKILL.md), [Tasks reference](../../../skills/agent-builder/references/tasks.md), [Git workflow](../../../skills/git-branch-to-review/SKILL.md).
