# Task: Design trustworthy Git delivery from OpenCode Mobile

**File:** tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md
**Created:** 2026-12-03
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** Make Git delivery predictable from OpenCode Mobile. The human can agree on a route, see what was delivered or left local, and review in GitHub Mobile without running Git commands or remembering branch names.

**Current State:** The human chose to agree on a delivery route per task. Viable routes include an explicitly approved direct update to `main`, a push to an agreed development branch without a PR, or a branch with a PR, including a draft. At an unfinished pause, publish a meaningful checkpoint when safe and within the approved route; otherwise report exactly what remains local and why. A checkpoint is an ordinary commit; a draft PR is an in-progress review surface. Worktree policy and subagent use are out of scope.

**Success Bar:** Before edits, the human knows the repository, starting and working branches, destination, and approved commit/push/PR steps. At meaningful checkpoints and handoff, the agent reports the verified branch, what is published (with a GitHub link when available), what remains local, and the next action. A fresh agent can recover the agreement and reconcile it against live Git state without asking for discoverable identifiers or repeating unchanged approvals.

**Chosen Direction:** On 2026-12-12 the human reaffirmed this initiative as second in the approved skill-improvement sequence, after safe skill retirement. Commit Changes is now archived; ordinary scoped commit responsibilities remain. Preserve the earlier per-task delivery agreement and review boundaries; no specific new Git skill design has been selected.

**Next Action:** Compare extending the existing Git skills with adding a thin workflow for clients with limited Git controls. Propose rules of thumb for choosing routes, what the initial agreement authorizes, and when to report (candidate points: before work, first meaningful publication, pause/blocker, and delivery). Walk through a small direct update, a development-branch push, and a multi-session draft PR. Keep target integration separate for PR work.

**Permission boundary:** Direct publication of this task record was approved once. The 2026-12-12 approval covers pursuing the redesign and this task sync, not a standing direct-push permission, production skill edits, installation or live trial. Preserve unrelated work and honor explicit publication and integration gates; an unfinished pause alone does not authorize pushing to a shared target.

**Related tracks:** [Agent Builder context across branches](../agent-builder/2026-12-09--discover-project-context-across-branches.md) owns where the delivery agreement and other project context can be found. [Workspace startup Git verification](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-09--verify-startup-repository-sync.md) owns the mechanical startup path and its visibility.

## Context
- Main-only fetch caused an agent to miss a remote feature branch and ask the human to fetch; reconcile actual infrastructure progress rather than assuming the cause is still present.
- The human objected to being told to resume using an unmerged PR identifier they may not know. Discover pending work and preserve useful audit locators without burdening the human.
- [Original Sprite/Agent Builder initiative](../../2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md).
- [Infrastructure readiness handoff PR #4](https://github.com/chingfhen/agent-workspace-infra/pull/4) merged; [implementation PR #5](https://github.com/chingfhen/agent-workspace-infra/pull/5) merged.
- [Infrastructure Git workflow handoff](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-01--trusted-git-workflows.md) and [current workspace commands](https://github.com/chingfhen/agent-workspace-infra/blob/main/README.md#phone-workflows).
- Read [git-branch-to-review](../../../skills/git-branch-to-review/SKILL.md). [Commit Changes](../../../archive/skills/2026-12-12__commit-changes-SKILL.md) was retired on 2026-12-12; consult only as historical evidence. The managed workflow already supports PR review and handoff, but explicitly does not start for ordinary engineering.

## Historical problem statement — December 6

The human uses OpenCode Mobile as a primary agent interface. Its Git controls feel limited; asking the human to type terminal commands, remember branches or locate PRs defeats the purpose of an autonomous development workspace. They want confidence that the agent knows where it is working, preserves local/unpublished work, discovers remote branches/PRs, and manages routine Git actions and conflict diagnosis with minimal supervision. The agent should make consequential publication, branch and review decisions within actual authorization rather than leaving the human to operate Git. One or more Mobile-specialized skills are a candidate, not a decided solution.

A concrete continuity failure occurred in this project: a documentation-only checkpoint PR #4 held the workspace readiness task and its planning updates off main. The human expected ordinary Agent Builder task maintenance on main, did not realize the context was on another branch, and could not readily discover it. Later authorized merge restored canonical visibility. The user also discovered three previously integrated leftover feature branches and had not known what branches existed. The problem is not merely branch creation: it includes discoverability, destination expectations, unmerged context versus canonical state, stale branch visibility, and appropriately communicating material Git decisions. Investigate how task/docs/KB maintenance should relate to software implementation branches; direct-to-main authorized maintenance is a candidate preference, not a globally approved change that overrides repository policies or explicit human Git gates. Do not create a standing new rule or edit skills from this capture.

Workspace Infra now provides deterministic inventory-driven status/fetch/safe pull/eligible existing-commit push, Start/Stop and Sync Skills via phone workflows and shared local scripts. Startup only mutates clean eligible main checkouts when idle-session probe succeeds; uncertain activity means fetch only. Stop never automatically commits/pushes. Those helpers intentionally do not decide what to commit or publish, create/switch branches, resolve conflicts or merge PRs. Agent Core owns those judgments. Avoid duplicate infrastructure. Validate actual installed capabilities, multi-session/shared-checkout risks, recovery and user visibility before selecting a skill design. Preserve explicit approval boundaries and avoid unnecessary ceremony. Human asked for problem capture only, not implementation.
