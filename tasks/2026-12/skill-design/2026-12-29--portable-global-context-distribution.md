# Task: Publish portable Agent Core global context alongside skills

**File:** tasks/2026-12/skill-design/2026-12-29--portable-global-context-distribution.md
**Created:** 2026-12-29
**Last Updated:** 2026-12-30

## Current

**Priority:** Next
**Status:** Active — Sprites 2 owner-contribution source implementation prepared locally; coordinated review/publication and runtime adoption pending. Standalone publication remains a post-migration follow-up.

**Goal:** Agents opening any appropriate project or nested code folder know Agent Core's purpose, portable workflow/skill affordances and activation without repeated global guidance in project AGENTS.md. Deliver reliable capabilities for current personal and future approved work environments, with strict personal/employer separation.

**Deliverables:** Minimal reviewed extension to existing `agent-core sync` for an independently owned portable context contribution; selected-harness ownership/publication and safe retirement/recovery contract; Infra integration via native OpenCode references; deterministic source/deployment checks and representative fresh-session evidence. No new service.

**Success Bar:** Approved portable guidance is published from verified clean canonical source alongside skills, usable independently on a supported harness with explicit authorized adoption, no repeated manual Agent Core introduction or personal workspace/KB/credential leakage into employer environments. Existing user/global/project instructions, unrelated settings/skills/harnesses and working state are preserved. Invalid or missing required contribution/unsafe ownership conflicts are visible. Test idempotence, stale content, ownership collisions, target isolation, rollback; prove actual discovery/behavior separately from file presence.

**Chosen Direction:** December 29 user accepted Agent Core ownership of portable global content and safe distribution; Workspace Infra owns native OpenCode composition/deployment/readiness for Sprites, including its own inventory-derived navigation/tool context. KB owns compact reviewed discovery/safety metadata; Infra supplies environment-specific paths, Agent Builder owns recall/persistence. Prefer explicit approved source/manifest and version/fingerprint via existing sync transaction; derive compact capability cues where useful. Prior global guidance retired to avoid coupling office/personal context; do not restore old global/AGENTS.md wholesale. Research minimal native OpenCode path and standalone adoption model, preserve skills-only behavior for unselected/unsupported targets. No global project/task/KB dumps or duplicated project boilerplate.

**Current State:** Existing [distribution contract](../../../docs/consumer-repo-enrollment.md) expressly leaves global guidance/settings unmanaged; README records retirement of former global guidance because office/personal context was coupled. Native skills deployed successfully on Sprites 2. The approved coordinated **source-only** implementation was prepared locally (not published or deployed): Agent Core's root `global-context.md` and KB's separate contribution are read from known approved main by Infra's guarded Sprites 2 refresh, with separate content-addressed installed files and native instruction references. Existing standalone skills-only sync is unchanged. December 30 added the human-approved concise cue to prefer `agent-core memory` for substantial local retrieval while preserving simple/native/remote routes and existing safe invocation rules. The broader [executable Agent Builder improvement](../agent-builder/2026-12-30--executable-agent-builder-memory.md) is a distinct follow-up.

**Next Action:** Preserve existing local coordinated source changes and verify scoped publication/review authority. After migration passes, complete coordinated review and deployment acceptance (owner contributions before Infra; no live change inferred). For standalone installations, separately design minimal approved selected-harness contribution with existing sync/ownership machinery, privacy/opt-in and conflict/failure/retirement tests; no broad redesign.

**Blockers:** Coordinated source publication/review and runtime adoption not yet approved or verified; standalone distribution implementation remains open. Migration does not depend on this.

**Permission Boundary:** December 29 docs/tasks Sync approved for publication; subsequent source-only coordinated implementation and December 30 retrieval cue approved. December 30 task checkpoint/index and related new task explicitly authorized to publish to Agent Core main; broader source publication, merge and live adoption remain separate. No live settings, credentials or employer resources changed. Preserve fixed clean `~/.agent-core`, selected-harness and transaction guarantees and existing permission gates.

## Resume Context

- [Current distribution contract](../../../docs/consumer-repo-enrollment.md) — current versus future publication and native ownership.
- [Workspace configuration](../../../docs/workspace-configuration.md) — portable context and project-scoped authority.
- [Infra context architecture task](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md) — owner-contributed context, executable conventions, tool registry and practical Mobile acceptance; Infra coordinates KB.
- [Infra context architecture](https://github.com/chingfhen/agent-workspace-infra/blob/main/docs/workspace-context-architecture.md) — workspace roles and boundaries, not cross-environment authority.
