# Task: Design fast memory capture, ingestion and consolidation

**File:** `tasks/2026-12/agent-builder/2026-12-19--memory-capture-and-consolidation.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-19
**Priority:** Next
**Status:** Active

**Goal:** Make Sync and ingestion extremely fast and token-efficient while producing valuable, trustworthy durable context.

**Deliverables:** A recommended capture/consolidation model and opinionated minimal write workflow, including when task-only updates suffice, when broader maintenance adds value, and which deterministic capabilities would remove overhead.

**Success Bar:** Ordinary session maintenance saves exactly the high-value state required for future use, without rediscovery, needless reconciliation or routine updates across all resources; preserves fidelity, authority, and next permitted action. Bigger ingestion or consequential changes receive adaptive extra effort.

**Chosen Direction:** Research workstream approved; implementation and specific mechanisms not selected.

**Current State:** Sync currently has Normal and explicit Quick modes, multiple resource owners and scoped human-controlled timing. User suspects broad Sync may be causing unnecessary updates and token spend; not yet measured. Tasks are often the highest-value context and may be sufficient for many sessions.

**Next Action:** Examine current Sync and relevant tasks/KB references; compare minimal task-first maintenance, narrow cues, adaptive broader consolidation and opinionated deterministic write/index tools. Discuss recommendations before any changes.

**Blockers:** None for read-only research; implementation and live evaluation require separately authorized scope/access.

## Shared initiative

The human-approved initiative (2026-12-19) aims for an owned, portable memory and capability framework that makes good agent behavior natural through opinionated structure, naming, interfaces, tooling and defaults while leaving semantic judgment to the agent. Aim for extremely low, roughly bounded routine tokens/time as memory grows over years, adaptive escalation only when warranted, and high-quality context that transfers across harnesses. Preserve existing confidentiality, authority, permissions, and human-controlled persistence unless separately approved changes are made. Keep Markdown a strong candidate, not a predetermined answer; no speculative complexity. No standalone performance-engineering workstream: use practical, proportionate real-work checks within each design, not a new benchmark program. The [architecture task](2026-12-19--memory-architecture-and-storage.md) owns the proposed integrated framework document (`docs/agent-builder-framework.md`, or integrate with existing design docs if that avoids duplication); each workstream contributes its findings and recommended contracts after human review.

## Research questions and candidates

- Separate extracting useful knowledge (model judgment) from routing, persistence, indexing and verification (potential deterministic tooling). Reuse current working context; no re-reading history merely to deduplicate.
- Consider routine task-only or minimal sync as a default candidate, explicit broader sync and adaptive justified escalation; distinguish task continuation from reusable findings, settled project decisions and enduring instructions. Do not lose important material simply to minimize writes.
- Learn from Hermes, Letta, Mem0 and capture-before-compaction approaches; compare deliberate capture, optional automatic event/session capture and hybrid modes with privacy, approval, quality and cost tradeoffs.
- Explore batch ingestion of user-selected discussions, articles, transcripts and docs; provenance, concise reusable records, duplicates, stale findings, incremental updates, idempotent writes, no-op success, atomic or guarded batches.
- Investigate whether existing resource rules, length conventions and maintenance procedures can be simplified; compare speed and quality in typical task handoff, substantive learning, and bulk ingestion without setting up a separate benchmark initiative.
- Coordinate concrete helper contracts with tooling and thread tracks; don't add a new capture queue or background process without demonstrated value and approval.

## Resume context

- [Current approved Agent Builder design](../../../docs/agent-builder-design.md) — baseline, not a commitment to future changes.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current operating contracts; load only relevant maintenance references.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Explore](../../../skills/technical-design/references/explore.md) — use for research/design; compare credible approaches and present recommendation before implementation.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — prior decisions and source-delivered vs runtime validation state.
- [Tasks reference](../../../skills/agent-builder-sync/references/tasks.md), [KB reference](../../../skills/agent-builder-sync/references/knowledge-base.md) — current write semantics.
- [Anonymized mature-workspace feedback](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — reported field evidence, not longitudinal evaluation; one truncation incident and a lesson miss; Graphify trial was code-only, not a memory benchmark.
- [Architecture](2026-12-19--memory-architecture-and-storage.md), [threads](2026-12-19--thread-continuity-and-episodic-memory.md), [tooling](2026-12-10--capability-oriented-agent-builder.md).

## Permission boundary

Human approved this research workstream and task maintenance on 2026-12-19. Fresh human-started sessions may investigate, read relevant sources, research mechanisms and discuss designs. No approval yet for production skill/tool/doc changes, database adoption, indexing private content, automated capture, external transfer, installations, experiments against live workspaces, migrations, spending, worker launch or implementation. Seek explicit approval for consequential changes and any experiment needing authorization. Current approved Retrieve/Sync contracts remain in force. Use anonymized evidence only; do not transfer employer context.
