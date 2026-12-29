# Task: Publish portable Agent Core global context alongside skills

**File:** tasks/2026-12/skill-design/2026-12-29--portable-global-context-distribution.md
**Created:** 2026-12-29
**Last Updated:** 2026-12-29

## Current

**Priority:** Next
**Status:** Active — accepted direction, implementation not approved; resume after Sprites 2 practical acceptance/cutover.

**Goal:** Agents opening any appropriate project or nested code folder know Agent Core's purpose, portable workflow/skill affordances and activation without repeated global guidance in project AGENTS.md. Deliver reliable capabilities for current personal and future approved work environments, with strict personal/employer separation.

**Deliverables:** Minimal reviewed extension to existing `agent-core sync` for an independently owned portable context contribution; selected-harness ownership/publication and safe retirement/recovery contract; Infra integration via native OpenCode references; deterministic source/deployment checks and representative fresh-session evidence. No new service.

**Success Bar:** Approved portable guidance is published from verified clean canonical source alongside skills, usable independently on a supported harness with explicit authorized adoption, no repeated manual Agent Core introduction or personal workspace/KB/credential leakage into employer environments. Existing user/global/project instructions, unrelated settings/skills/harnesses and working state are preserved. Invalid or missing required contribution/unsafe ownership conflicts are visible. Test idempotence, stale content, ownership collisions, target isolation, rollback; prove actual discovery/behavior separately from file presence.

**Chosen Direction:** December 29 user accepted Agent Core ownership of portable global content and safe distribution; Workspace Infra owns native OpenCode composition/deployment/readiness for Sprites, including its own inventory-derived navigation/tool context. KB owns compact reviewed discovery/safety metadata; Infra supplies environment-specific paths, Agent Builder owns recall/persistence. Prefer explicit approved source/manifest and version/fingerprint via existing sync transaction; derive compact capability cues where useful. Prior global guidance retired to avoid coupling office/personal context; do not restore old global/AGENTS.md wholesale. Research minimal native OpenCode path and standalone adoption model, preserve skills-only behavior for unselected/unsupported targets. No global project/task/KB dumps or duplicated project boilerplate.

**Current State:** Existing [distribution contract](../../../docs/consumer-repo-enrollment.md) expressly leaves global guidance/settings unmanaged; README records retirement of former global guidance because office/personal context was coupled. Native skills deployed successfully on Sprites 2. Accepted direction documented; no implementation, skill edit or runtime adoption.

**Next Action:** After migration passes, use existing contract, sync code/ownership machinery and Infra context task to propose smallest compatible design and verification plan. Coordinate exact owner source/destination and native reference responsibility with Infra; validate privacy/opt-in, standalone sync registration without replacing user config, and conflict/failure/retirement behavior. Obtain separate implementation/live authorization before changing distribution; verify fixtures and authorized representative sessions. No broad redesign.

**Blockers:** No approved detailed implementation or runtime change; native support and standalone adoption must be verified. Migration does not depend on this.

**Permission Boundary:** December 29 docs/tasks Sync approved for publication; no production skills, publication engine, settings, live guidance, credentials or employer resources changed. Separate approval for implementation and runtime adoption. Preserve fixed clean `~/.agent-core`, selected-harness and transaction guarantees and existing permission gates.

## Resume Context

- [Current distribution contract](../../../docs/consumer-repo-enrollment.md) — current versus future publication and native ownership.
- [Workspace configuration](../../../docs/workspace-configuration.md) — portable context and project-scoped authority.
- [Infra context architecture task](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md) — owner-contributed context, executable conventions, tool registry and practical Mobile acceptance; Infra coordinates KB.
- [Infra context architecture](https://github.com/chingfhen/agent-workspace-infra/blob/main/docs/workspace-context-architecture.md) — workspace roles and boundaries, not cross-environment authority.
