# Task: Make Agent Builder project context discoverable across branches

**File:** tasks/2026-12/agent-builder/2026-12-09--discover-project-context-across-branches.md
**Created:** 2026-12-09
**Last Updated:** 2026-12-13
**Priority:** Now
**Status:** Blocked

**Goal:** Let a fresh agent find the right project task and approved delivery agreement independently of the application branch, preserving distinct roles of task state, project docs, KB and actual Git evidence.

**Success Bar:** From “Continue the TripVerge integration,” a fresh agent finds the task, approved Git route, current PR or branch, and next permitted action without a supplied branch or PR number. It distinguishes published context from local-only progress, revision-specific docs from generally applicable guidance and older task text from actual Git/PR state. It preserves existing edits and reports missing evidence.

**Chosen Direction:** Independent context architecture approved 2026-12-12 and concrete personal workspace adoption agreed 2026-12-13: one context repository per workspace, not per application repo; default per-product personal workspaces, multiple codebases supported; employer-approved multi-project workspaces remain supported. Context normally on its own main; application repos nested under ignored root repos/ by default. ChatGPT manages desired state/configuration; human creates private remotes and triggers Start; OpenCode admin workspace handles live diagnosis and scripts perform safe mechanical reconciliation. This is harness-independent, not a Mobile-specific skill.

**Current State:** Agent Builder Retrieve/Sync source delivered; adoption/live verification outstanding. TripVerge main tracks tasks/, docs/, KB and guidance in application repo. Earlier Infra PR #4 hid task context off main until authorized merge. Workspace Infra owns implementation and pilot; three task records and independent-workspace source implementation merged in [PR #12](https://github.com/chingfhen/agent-workspace-infra/pull/12) at 5412cab0a8dd01b39eb365d77dca489fe3d4cc3e; [regression CI](https://github.com/chingfhen/agent-workspace-infra/actions/runs/49076456548) passed; existing registrations deliberately unchanged. No migration, installed behavior or runtime evidence established here.

**Next Action:** Source implementation published; on separately authorized live acceptance and migration follow the [inventory task](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-13--workspace-inventory-and-reconciliation.md) and [TripVerge migration pilot](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-13--migrate-tripverge-independent-context.md). After actual fresh-session cross-branch evidence, reconcile this acceptance track and resume Git delivery redesign only when the foundation is demonstrated. No need to reopen the selected storage architecture.

**Blockers:** Scoped migration approval, human-created private context remote, runtime access and fresh-session evidence. The infra tasks own execution; this track owns Agent Core continuity acceptance, not another migration.

## Permission boundary

Human approved task maintenance and chosen direction on 2026-12-13. No source edits, branch changes in application repos, migrations, context publication, workspace initialization or live tests authorized here. Preserve existing gates. Git workflow redesign explicitly on hold pending demonstrated foundation.

## Resume context

- [Agent Builder approved design](../../../docs/agent-builder-design.md) and [workspace configuration](../../../docs/workspace-configuration.md): current contracts; [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md), [Tasks](../../../skills/agent-builder-sync/references/tasks.md), [migration](../../../skills/agent-builder-sync/references/migration.md) for affected work.
- [TripVerge guidance](https://github.com/chingfhen/tripverge/blob/main/AGENTS.md) and [task index](https://github.com/chingfhen/tripverge/blob/main/tasks/INDEX.md): observed legacy layout, verify current refs and live state.
- [Infra task handoff PR #12](https://github.com/chingfhen/agent-workspace-infra/pull/12) and [onboarding/recovery](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-13--workspace-onboarding-and-recovery.md); main task paths now canonical; reconcile subsequent progress.
- [Git delivery track](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) owns later per-task Git delivery choices and publication gates. Preserve distinction between context location and delivery authority.
