# Task: Make Agent Builder project context discoverable across branches

**File:** tasks/2026-12/agent-builder/2026-12-09--discover-project-context-across-branches.md
**Created:** 2026-12-09
**Last Updated:** 2026-12-21
**Status:** Closed

**Goal:** Let a fresh agent find the right project task and approved delivery agreement independently of the application branch, preserving distinct roles of task state, project docs, KB and actual Git evidence.

**Success Bar:** From “Continue the TripVerge integration,” a fresh agent finds the task, approved Git route, current PR or branch, and next permitted action without a supplied branch or PR number. It distinguishes published context from local-only progress, revision-specific docs from generally applicable guidance and older task text from actual Git/PR state. It preserves existing edits and reports missing evidence.

**Chosen Direction:** Independent context architecture approved 2026-12-12 and concrete personal workspace adoption agreed 2026-12-13: one context repository per workspace, not per application repo; default per-product personal workspaces, multiple codebases supported; employer-approved multi-project workspaces remain supported. Context normally on its own main; application repos nested under ignored root repos/ by default. ChatGPT manages desired state/configuration; human creates private remotes and triggers Start; OpenCode admin workspace handles live diagnosis and scripts perform safe mechanical reconciliation. This is harness-independent, not a Mobile-specific skill.

**Current State:** Independent context and the Agent Builder source revamp are delivered. The [Infra migration pilot](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-13--migrate-tripverge-independent-context.md) records the live consolidation, published context `c28cd3f` and app `35950b9`, and fresh OpenCode sessions identifying the same integration task, nested app branch, app-specific instructions and next permitted action across branches, including a legacy app revision containing stale copies of context. The context stayed on main and the app returned to clean main. The full consolidation was subsequently verified in fresh OpenCode sessions on app main and a temporary branch at `bf36902`. The independent context architecture is demonstrated for this Agent Core track.

**Closure:** Completed for Agent Core source and cross-branch continuity at the human's December 21 revamp closeout. The separate Infra pilot still owns normal phone-triggered Start and Mobile acceptance; this is not a claim of Mobile acceptance, all-harness adoption or a new migration. The [Git delivery track](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) remains independent active design work.

**Next Action:** None in this track. Consult the Infra pilot for any separately authorized Mobile acceptance; no repeat of the storage redesign or migration.

## Permission boundary

Human approved task maintenance and chosen direction on 2026-12-13. No source edits, branch changes in application repos, migrations, context publication, workspace initialization or live tests authorized here. Preserve existing gates. The former Git-design hold was conditional on demonstrated foundation; the separate Git delivery task now owns its own design and rollout gates.

## Resume context

- [Agent Builder approved design](../../../docs/agent-builder-design.md) and [workspace configuration](../../../docs/workspace-configuration.md): current contracts; [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md), [Tasks](../../../skills/agent-builder-sync/references/tasks.md), [migration](../../../skills/agent-builder-sync/references/migration.md) for affected work.
- [TripVerge context guidance](https://github.com/chingfhen/tripverge-context/blob/main/AGENTS.md) and [task index](https://github.com/chingfhen/tripverge-context/blob/main/tasks/INDEX.md); [app guidance](https://github.com/chingfhen/tripverge/blob/main/AGENTS.md): independent context/code authorities. Verify current refs for future work.
- [Infra task handoff PR #12](https://github.com/chingfhen/agent-workspace-infra/pull/12) and [onboarding/recovery](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-13--workspace-onboarding-and-recovery.md); main task paths now canonical; reconcile subsequent progress.
- [Git delivery track](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) owns later per-task Git delivery choices and publication gates. Preserve distinction between context location and delivery authority.
