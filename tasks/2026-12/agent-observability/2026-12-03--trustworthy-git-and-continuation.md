# Task: Trustworthy Git and continuation workflows

**File:** tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md
**Created:** 2026-12-03
**Last Updated:** 2026-12-06
**Priority:** Next
**Status:** On Hold

**Goal:** Make Git handling trustworthy and practical for personal agents operating in OpenCode Mobile on the persistent Sprite workspace: the human can focus on work and review rather than manually manage checkouts, branches, publication or continuity. A fresh agent should resolve the correct task, repository, checkout, branch, PR and next permitted action from a natural request.

**Current State:** Workspace Infra source implementation merged on 2026-12-06 ([PR #5](https://github.com/chingfhen/agent-workspace-infra/pull/5), regression CI passed); existing mobile reconnection human-confirmed, new rollout/acceptance still pending. Human explicitly requests this Agent Core problem be captured for later discussion. No Git workflow redesign, specific new skill or implementation approved. This independently continuable scope was retained from the closed [observability rollout task](2026-12-01--trusted-agent-workflows-and-observability.md); the observability design is settled separately.

**Success Bar (provisional):** Agent discovers relevant pending work including authorized remote branches/PRs, reconciles task and actual host/checkout state, identifies material ambiguity, and communicates verified state and next safe action. Preserve dirty/diverged/feature branches, concurrent writers, local/unpublished work, and explicit approval gates for publication, integration and destructive operations. Distinguish published and merged state. Human need not supply discoverable identifiers or become a Git operator.

**Next Action:** On human request, revisit the problem statement below and evaluate current Agent Builder/Git skills, actual Mobile Git and session behavior, and Workspace Infra controls. Define success and compare whether to refine general skills, add one or more OpenCode-specific skills, or use a combination. No particular solution, production skill edit, worker launch or harness change authorized.

## Context
- Main-only fetch caused an agent to miss a remote feature branch and ask the human to fetch; reconcile actual infrastructure progress rather than assuming the cause is still present.
- The human objected to being told to resume using an unmerged PR identifier they may not know. Discover pending work and preserve useful audit locators without burdening the human.
- [Original Sprite/Agent Builder initiative](../../2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md).
- [Infrastructure readiness handoff PR #4](https://github.com/chingfhen/agent-workspace-infra/pull/4) merged; [implementation PR #5](https://github.com/chingfhen/agent-workspace-infra/pull/5) merged.
- [Infrastructure Git workflow handoff](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-01--trusted-git-workflows.md) and [current workspace commands](https://github.com/chingfhen/agent-workspace-infra/blob/main/README.md#phone-workflows).
- [Agent Builder](../../../skills/agent-builder/SKILL.md), [Tasks reference](../../../skills/agent-builder/references/tasks.md), [Git workflow](../../../skills/git-branch-to-review/SKILL.md).

## Problem statement — December 6

The human uses OpenCode Mobile as a primary agent interface. Its Git controls feel limited; asking the human to type terminal commands, remember branches or locate PRs defeats the purpose of an autonomous development workspace. They want confidence that the agent knows where it is working, preserves local/unpublished work, discovers remote branches/PRs, and manages routine Git actions and conflict diagnosis with minimal supervision. The agent should make consequential publication, branch and review decisions within actual authorization rather than leaving the human to operate Git. One or more Mobile-specialized skills are a candidate, not a decided solution.

A concrete continuity failure occurred in this project: a documentation-only checkpoint PR #4 held the workspace readiness task and its planning updates off main. The human expected ordinary Agent Builder task maintenance on main, did not realize the context was on another branch, and could not readily discover it. Later authorized merge restored canonical visibility. The user also discovered three previously integrated leftover feature branches and had not known what branches existed. The problem is not merely branch creation: it includes discoverability, destination expectations, unmerged context versus canonical state, stale branch visibility, and appropriately communicating material Git decisions. Investigate how task/docs/KB maintenance should relate to software implementation branches; direct-to-main authorized maintenance is a candidate preference, not a globally approved change that overrides repository policies or explicit human Git gates. Do not create a standing new rule or edit skills from this capture.

Workspace Infra now provides deterministic inventory-driven status/fetch/safe pull/eligible existing-commit push, Start/Stop and Sync Skills via phone workflows and shared local scripts. Startup only mutates clean eligible main checkouts when idle-session probe succeeds; uncertain activity means fetch only. Stop never automatically commits/pushes. Those helpers intentionally do not decide what to commit or publish, create/switch branches, resolve conflicts or merge PRs. Agent Core owns those judgments. Avoid duplicate infrastructure. Validate actual installed capabilities, multi-session/shared-checkout risks, recovery and user visibility before selecting a skill design. Preserve explicit approval boundaries and avoid unnecessary ceremony. Human asked for problem capture only, not implementation.
