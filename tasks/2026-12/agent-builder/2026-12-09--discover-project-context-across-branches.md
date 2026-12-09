# Task: Make Agent Builder project context discoverable across branches

**File:** tasks/2026-12/agent-builder/2026-12-09--discover-project-context-across-branches.md
**Created:** 2026-12-09
**Last Updated:** 2026-12-09
**Priority:** Next
**Status:** Active

**Goal:** Let a fresh agent find the right project task and its approved delivery agreement even when the current checkout is stale or the latest task progress lives on another branch. Preserve the distinct roles of task state, project docs and knowledge-base records.

**Current State:** Tripverge tracks `tasks/`, `docs/` and `knowledge-base/` in the application repository. A context update pushed to one branch is not automatically present in another branch's files. This already caused a discoverability problem in Workspace Infra: [PR #4](https://github.com/chingfhen/agent-workspace-infra/pull/4) held the readiness task and updates off `main` until an authorized merge. No new context store, branch policy or migration has been selected.

**Success Bar:** From “Continue the Tripverge integration,” a fresh agent can find the task, approved Git route, current PR or branch, and next permitted action without a supplied branch or PR number. It can distinguish published context from local-only progress, revision-specific docs from generally applicable project guidance, and older task text from actual Git/PR state. It reports missing evidence and leaves existing edits intact.

**Next Action:** Compare using the existing task index as a known entry point with bounded PR/branch discovery against a shared context location or GitHub issue used as a locator. Include a pushed development branch without a PR and a task update still local when the session ends. Specify which ref or location owns each kind of context, how the first pointer is found, and how a later agent detects stale or inaccessible state. Start with existing task infrastructure; only propose a new store if discovery still fails. Plan a read-only fresh-session verification before migration.

## Permission boundary

Direct publication of this task record was approved once. This track is for design; no moving context, changing `AGENTS.md`, editing skills, creating issues or branches, or modifying Tripverge is approved.

## Resume context

- Read [Agent Builder](../../../skills/agent-builder/SKILL.md) and its [Tasks reference](../../../skills/agent-builder/references/tasks.md); tasks already own execution state, permissions and the next action.
- Use [Tripverge’s guidance](https://github.com/chingfhen/tripverge/blob/main/AGENTS.md) and [task index](https://github.com/chingfhen/tripverge/blob/main/tasks/INDEX.md) as the concrete case. Verify the current refs and access rather than assuming the checkout represents GitHub `main`.
- The [Git delivery track](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) owns delivery choices, authorization and checkpoint behavior. This track owns where that information is saved and how it is found.
