# Task: Design thread continuity and episodic memory

**File:** `tasks/2026-12/agent-builder/2026-12-19--thread-continuity-and-episodic-memory.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-19
**Priority:** Next
**Status:** Active

**Goal:** Make ongoing work and meaningful discussions easily resumable across sessions and harnesses, with task/thread memory as a first-class, high-value resource.

**Deliverables:** A recommended thread/task/session memory model, retrieval entry point, lightweight continuation and capture semantics, optional episodic-history approach with practical portability boundaries, and a reviewed Session Handoff contract and integration with Agent Builder.

**Success Bar:** A new session can locate the intended ongoing thread quickly from ordinary human wording, understand its current goal, rationale, progress, relevant context and next permitted action with minimal reads, and resume without the human restating the discussion. Routine updating of only the thread is sufficient when no other durable knowledge needs saving. Ordinary continuation should not require a handoff prompt if durable context suffices; explicit handoff should communicate the receiving agent's objective, discretion, authority and consequential unresolved choices without needless questions or duplicated context.

**Chosen Direction:** Research workstream approved; implementation and specific mechanisms not selected.

**Current State:** Existing tasks and selective resume references are valued as a highly effective hot/navigation memory. User is open to rebranding or changing the model, not asking to eliminate other resources. Native cross-harness session search/access is not guaranteed. On 2026-12-19 the human approved extending this research to Session Handoff effectiveness and its integration with Agent Builder; no skill edits approved.

**Next Action:** Study current tasks and handoff contracts, distinguish discussion threads from execution tasks and historical sessions, then explore the smallest change that materially improves continuity and cheap updates, including the handoff incident below.

**Blockers:** None for read-only research; implementation and live evaluation require separately authorized scope/access.

## Shared initiative

The human-approved initiative (2026-12-19) aims for an owned, portable memory and capability framework that makes good agent behavior natural through opinionated structure, naming, interfaces, tooling and defaults while leaving semantic judgment to the agent. Aim for extremely low, roughly bounded routine tokens/time as memory grows over years, adaptive escalation only when warranted, and high-quality context that transfers across harnesses. Preserve existing confidentiality, authority, permissions, and human-controlled persistence unless separately approved changes are made. Keep Markdown a strong candidate, not a predetermined answer; no speculative complexity. No standalone performance-engineering workstream: use practical, proportionate real-work checks within each design, not a new benchmark program. The [architecture task](2026-12-19--memory-architecture-and-storage.md) owns the proposed integrated framework document (`docs/agent-builder-framework.md`, or integrate with existing design docs if that avoids duplication); each workstream contributes its findings and recommended contracts after human review.

## Research questions and candidates

- Treat tasks as potential hot/navigation cache or primary thread memory; distinguish durable authoritative execution state from disposable cache/index. Consider aliases, stable identities, titles, recent activity and relationships; compare keeping task name vs thread terminology.
- Explore locating the intended thread from a short natural-language follow-up, resuming multiple projects, disambiguating related threads, and maintaining selective references across branches/harnesses.
- Study Hermes searchable session history and other native conversation recall/compaction mechanisms. Compare relying on native histories, curated thread checkpoints, or optional raw episodic capture. Avoid indiscriminate duplication and unauthorized exports; account for inaccessible chat history and remote GitHub-only agents.
- Explore task-only updates, cheap checkpointing, selective summaries with provenance and next permitted action; coordinate scope/quality with capture and retrieval. Existing code/context repository separation stays in force.
- Include research, decisions-in-progress and brainstorming as legitimate ongoing work, not only coding tasks. Preserve distinction between priority/status and approval.

## Session Handoff effectiveness and integration (scope approved 2026-12-19)

Session Handoff is an independently distributed read-only skill; Retrieve and Sync remain the two Agent Builder skills. It can work standalone, or after authorized Sync. Review the integration and whether the human experience can become simpler without conflating permission to save with permission to generate a prompt.

Concrete incident: during the capture-design review handoff, Astra surfaced a selectable question about bare "hand off to the next agent" (brief only vs save then brief). Current Sync and Tasks treat an explicit project handoff as a maintenance cue, while Session Handoff itself is read-only; scenario 14 in the existing workflow scenarios expects maintenance on a bare handoff. The prior prompt asked Astra to challenge the design and surface unresolved decisions but did not sufficiently emphasize autonomous resolution of routine ambiguity; an extra human clarification was needed. Human approved investigating these issues within this workstream, not a specific redesign. Brief-only was recommended as a candidate, not approved as policy. Check the outcome of Astra's capture review before reopening it.

- Align activation semantics across Sync, Retrieve, Tasks, Session Handoff, applicable guidance and tests. Compare bare handoff, prompt-only, explicit "Sync and hand off", pause/checkpoint and natural continuation. Preserve human-controlled persistence, local gates and publication boundaries; avoid routine clarification.
- Review handoff prompt quality: receiving agent role, exact task/revision locator, purpose, accepted decisions, bounded discretion, consequential unresolved choices and next permitted action. Distinguish review from implementation and routine executor decisions from human-owned choices. Prefer pointers over repetition; carry essential unsaved context and disclose gaps when durable sources are missing.
- Compare standalone Session Handoff (current) with simpler integration or direct natural-language retrieval without a prompt. Do not make handoff mandatory for resuming known work; preserve standalone usefulness without Agent Builder or local tools. Avoid additional skills, duplicate protocols and mandatory questions unless justified.
- Acceptance candidates: fresh reviewer continues an approved design without reopening routine details; executor identifies actual authority and next action; prompt-only makes no durable writes; explicitly authorized Sync plus handoff saves then briefs; unsaved or inaccessible context is disclosed; direct continuation avoids needless handoff. Check bare phrase against the ultimately approved policy. Evaluate effort, clarity, avoidable interruptions and cross-harness behavior under authorized validation.
- Coordinate with capture's independent review and existing distribution/adoption validation; no separate handoff task or competing tool architecture. See [workflow scenarios](../../../tests/workspace-workflow-scenarios.md), [distribution and Session Handoff validation task](../skill-design/2026-12-10--retire-unused-skills.md) and historical [workflow continuity task](../../2026-11/workflow-continuity/2026-11-08__refine-discovery-and-handoff.md); historical tasks are not instructions to merge or install.

## Resume context

- [Current approved Agent Builder design](../../../docs/agent-builder-design.md) — baseline, not a commitment to future changes.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current operating contracts; load only relevant maintenance references.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Explore](../../../skills/technical-design/references/explore.md) — use for research/design; compare credible approaches and present recommendation before implementation.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — prior decisions and source-delivered vs runtime validation state.
- [Task reference](../../../skills/agent-builder-sync/references/tasks.md) and [Session Handoff](../../../skills/session-handoff/SKILL.md) — existing continuity contract.
- [Cross-branch context task](2026-12-09--discover-project-context-across-branches.md) — coordinate; do not reopen implementation.
- [Retrieval](2026-12-11--mature-workspace-feedback.md), [capture](2026-12-19--memory-capture-and-consolidation.md), [architecture](2026-12-19--memory-architecture-and-storage.md).

## Permission boundary

Human approved this research workstream and task maintenance on 2026-12-19. Fresh human-started sessions may investigate, read relevant sources, research mechanisms and discuss designs. No approval yet for production skill/tool/doc changes, database adoption, indexing private content, automated capture, external transfer, installations, experiments against live workspaces, migrations, spending, worker launch or implementation. Seek explicit approval for consequential changes and any experiment needing authorization. Current approved Retrieve/Sync contracts remain in force. Use anonymized evidence only; do not transfer employer context.
