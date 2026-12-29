# Task: Make Agent Builder memory executable by default where it helps

**File:** tasks/2026-12/agent-builder/2026-12-30--executable-agent-builder-memory.md
**Created:** 2026-12-30
**Last Updated:** 2026-12-30

## Current

**Priority:** Next (after Sprites 2 acceptance/cutover)
**Status:** Active — approved improvement direction; design and validation pending.

**Goal:** Make reliable Agent Builder retrieval and persistence mechanics progressively executable so that weaker models navigate and maintain a growing workspace correctly, without repeated rediscovery or human administration.

**Deliverables:** Assess and incrementally extend the existing `agent-core memory` tooling, Retrieve/Sync guidance and Infra integration. Prioritize substantial local retrieval and deterministic resource routing; then evaluate action-scoped reference batching, scoped structural checks and minimal task creation support. Reuse existing mechanisms rather than introduce a parallel memory system.

**Success Bar:** A fresh agent resumes the correct task, reads its relevant references and independently resolves the registered project task/docs roots and shared KB from normal project or nested code entry. Common mechanics require fewer redundant commands/context reads without sacrificing correct scope, fresh evidence, user-directed persistence, native fallback or authority checks. Validate missing references, ambiguous scopes, legacy paths, stale/incompatible helpers and failure visibility. Demonstrate actual use and compare end-to-end effort on representative larger/ordinary cases, not just CLI speed or file presence.

**Chosen Direction:** Human accepted on December 30: code owns deterministic mechanics; agents own judgment and meaning. Prefer the existing executable memory helper for substantial local retrieval when trusted and suitable; direct reads/native search remain appropriate for simple known paths, remote-only work and unavailable/incompatible helpers. Keep global cues concise, procedural decisions in Retrieve/Sync, executable validation at the owning source. Infra owns environment registry and verified paths; Agent Core owns portable helper and workflow behavior. No second registry, mandatory cache, blanket grep ban, extra model calls, automatic memory writes or bulk task migration.

**Current State:** The December 20 memory revamp delivered task-first `resume`, scoped `search`, batch `read`, optional private disposable FTS5, `validate` and guarded existing-task `checkpoint`; installed utilization remains unverified. Current Retrieve makes the helper optional and requires explicit roots. The source-only owner global-context implementation prepared during the Sprites 2 work now includes the approved short preference cue; global deployment remains pending coordinated review. Previous benchmark: native literal scan was fastest on one small synthetic corpus, warm FTS reduced the helper's own work; neither measured model-level retrieval quality/cost. Preserve the closed original revamp.

**Next Action:** After migration acceptance/cutover, inspect actual current helper/skills, registered Infra routes and available representative usage evidence. Apply Technical Design to the smallest compatible implementation slices below; seek approval for consequential design/source/live changes. Reuse existing observability work rather than creating a separate telemetry system.

**Blockers:** No broader implementation or live adoption approved. Pending global-context source publication and adoption are separate; actual usage and the marginal benefit of further executable changes remain unverified.

**Permission Boundary:** Human explicitly approved this task/index Sync and the concise cue in the pending Agent Core global-context source. No additional production skill/helper changes, automatic indexing or writes, cross-repo source changes, live deployment, credential/cost changes or broader publication inferred. Preserve current confidentiality, Python/interpreter rules, scope, revision and Git gates. Agent Builder Sync remains human-requested.

## Candidate increments (assess before implementation)

1. **Preferred retrieval route:** Decide when known direct reads, scoped live search, task-first resume and reference batching provide the cheapest sufficient result; prefer the existing helper for substantial local work, not for trivial exact reads. Make safe launch/discovery easy at the point of use. Verify availability before invocation, use native/GitHub fallback and preserve explicit no-write behavior.
2. **Executable resource routing:** Let approved environment-specific inventory supply exact roots/index/ref and known aliases to portable helpers, including code-entry-to-context and shared personal KB. Do not add a second manual registry or hardcode Sprites into the portable core. Reject ambiguous/unsafe paths, honor existing declared legacy locations and external roots, and never infer authority from registration. Keep remote workflows usable.
3. **Reference-driven continuation:** Extend existing `resume` and `read` rather than create a competing pipeline. Evaluate one-call selective extraction of task Current/Resume Context and explicitly applicable Required sources, deduplicated and bounded; report missing, deferred, ambiguous/truncated or unsupported links and later restrictions. The agent selects the relevant action and Conditional links, confirms sources, and judges sufficiency. No recursive crawl or execution of linked content.
4. **Task integrity and preparation:** Evaluate reusing `validate` and guarded `checkpoint` during authorized Sync for changed tasks, links, structural requirements and index correspondence. Where useful add a small standardized task creation operation (human-authorized creation, exact expected absence, verified scoped roots, index consistency, conflict/no-overwrite handling). The agent authors substantive meaning, chooses next action/status, adjudicates conflicts and decides closure based on evidence. Keep native Markdown compatible and avoid wide audits or automatic publication.
5. **Adoption and evidence:** Use the Infra observability follow-up for compact programmatic evidence of actual helper use, redundant searches, source provenance and correctness where authorized. Run representative fresh/resumed sessions (including smaller models), compare direct/native versus helper workflows with relevance/coverage, tool calls, total elapsed/context cost and failure behavior. Do not require another LLM call merely to summarize traces; avoid instrumentation of sensitive content.

## Resume Context

### Required before design/source work
- [Prior retrieval revamp and delivery evidence](2026-12-11--mature-workspace-feedback.md#delivery-evidence) — working baseline, benchmark caveats, not a reopened task.
- [Current Agent Builder framework](../../../docs/agent-builder-design.md#continuity-and-retrieval) — intended portable architecture.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [memory reference](../../../skills/agent-builder-retrieve/references/memory.md) — actual helper interface, opt-in private runtime, scope and fallbacks.
- [Sync](../../../skills/agent-builder-sync/SKILL.md), [Tasks](../../../skills/agent-builder-sync/references/tasks.md) and [guarded checkpoint](../../../skills/agent-builder-sync/references/checkpoint.md) — existing persistence and structural mechanisms; no implicit writes.
- [Agent Core global context distribution](../skill-design/2026-12-29--portable-global-context-distribution.md) — related owner source and delivery checkpoint; do not duplicate global instructions.
- [Infra context architecture](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md) — environment-owned executable conventions, registry and global context; coordinate without new routing authority.

### Conditional
- [Steward contract](../../../AGENTS.md), [standing permissions](../../../permissions.md), [operating manual](../../../docs/agent-core-operating-manual.md#offline-workspace-memory), [workspace configuration](../../../docs/workspace-configuration.md) — actual source and deployment boundaries.
- [Workspace Integration](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-28--workspace-integration.md) — existing observability and execution-integration work; defer until appropriate.
- [Sprites 2 migration](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--sprites-2-workspace-rebuild.md) — main objective and post-migration sequencing; this task is not a cutover gate.
