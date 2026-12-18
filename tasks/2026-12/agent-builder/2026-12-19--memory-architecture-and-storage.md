# Task: Design Agent Builder memory architecture and storage

**File:** `tasks/2026-12/agent-builder/2026-12-19--memory-architecture-and-storage.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-19
**Priority:** Next
**Status:** Active

**Goal:** Define the long-term Agent Builder memory and capability framework, including opinionated storage, resource semantics and scalable defaults independent of an agent harness.

**Deliverables:** A researched architecture recommendation; an agreed framework contract in docs/agent-builder-framework.md (or an integrated revision of docs/agent-builder-design.md if more coherent), documenting the environment, interfaces, constraints, storage/resource model, defaults, and ownership; coordinated incorporation of the other workstreams without conflicting authorities. Doc creation/update follows separate approval of the design.

**Success Bar:** A coherent, simple foundation supports fast bounded routine Retrieve/Sync, high-quality context, durable thread continuity and capability growth across years, environments and harnesses. Explain why each resource and storage layer exists; keep failure/recovery, portability and authority clear. No extra process for its own sake.

**Chosen Direction:** Research workstream approved; implementation and specific mechanisms not selected.

**Current State:** Markdown/Git and distinct tasks/docs/KB/lessons/behaviors/operations are current foundations. Human is open to changing them, leans toward Markdown and complementary mechanisms. Independent context repos are preferred; main-only workflow is a preference to evaluate, not proof every workspace uses a single writer or never needs history.

**Next Action:** Read the current design and historical memory pilot; research cognitive/agent memory models and credible storage mechanisms, then discuss a leading architecture with the human. Incorporate retrieval findings when available rather than waiting for full design of every workstream.

**Blockers:** None for read-only research; implementation and live evaluation require separately authorized scope/access.

## Shared initiative

The human-approved initiative (2026-12-19) aims for an owned, portable memory and capability framework that makes good agent behavior natural through opinionated structure, naming, interfaces, tooling and defaults while leaving semantic judgment to the agent. Aim for extremely low, roughly bounded routine tokens/time as memory grows over years, adaptive escalation only when warranted, and high-quality context that transfers across harnesses. Preserve existing confidentiality, authority, permissions, and human-controlled persistence unless separately approved changes are made. Keep Markdown a strong candidate, not a predetermined answer; no speculative complexity. No standalone performance-engineering workstream: use practical, proportionate real-work checks within each design, not a new benchmark program. The This task owns the proposed integrated framework document (`docs/agent-builder-framework.md`, or integrate with existing design docs if that avoids duplication); each workstream contributes its findings and recommended contracts after human review.

## Research questions and candidates

- Learn from Hermes, OpenViking, Letta and relevant cognitive memory research: semantic, episodic, prospective, procedural, working memory; use mechanisms, not a forced taxonomy.
- Compare canonical Markdown, JSONL, SQLite, and hybrids including disposable FTS indexes. Consider schema, search, bounded reads, local/remote access, data integrity, backup, recovery, concurrent writes and interoperability. Evaluate whether Git diff/merge is actually valuable in the intended main-only separate context repository; distinguish history/rollback from branch merging and verify multi-device writers.
- Reassess current resource types, overlaps, naming/metadata, and ownership. Tasks/threads are high-value; project docs own accepted project decisions, KB records are findings/evidence, and a historical record is not permission or a new decision.
- Decide what belongs in hot navigation vs on-demand memory without inflating automatically loaded context; avoid new layers unless they materially help.
- Specify opinionated framework author deliverable: constrained environment, ergonomic defaults, interfaces, deterministic capabilities, safe invariants and autonomy left to the agent. Link to established contracts instead of duplicating them; integrate outputs from the five sibling tracks.

## Resume context

- [Current approved Agent Builder design](../../../docs/agent-builder-design.md) — baseline, not a commitment to future changes.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current operating contracts; load only relevant maintenance references.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Explore](../../../skills/technical-design/references/explore.md) — use for research/design; compare credible approaches and present recommendation before implementation.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — prior decisions and source-delivered vs runtime validation state.
- [Historical steward memory pilot](../../../docs/memory-pilot.md) — prior JSONL/derived SQLite experience, separate from Agent Builder.
- [Anonymized mature-workspace feedback](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — reported field evidence, not longitudinal evaluation; one truncation incident and a lesson miss; Graphify trial was code-only, not a memory benchmark.
- Related: [retrieval](2026-12-11--mature-workspace-feedback.md), [capture](2026-12-19--memory-capture-and-consolidation.md), [threads](2026-12-19--thread-continuity-and-episodic-memory.md), [learning](2026-12-19--cumulative-learning-and-capability-development.md), [tooling](2026-12-10--capability-oriented-agent-builder.md).

## Permission boundary

Human approved this research workstream and task maintenance on 2026-12-19. Fresh human-started sessions may investigate, read relevant sources, research mechanisms and discuss designs. No approval yet for production skill/tool/doc changes, database adoption, indexing private content, automated capture, external transfer, installations, experiments against live workspaces, migrations, spending, worker launch or implementation. Seek explicit approval for consequential changes and any experiment needing authorization. Current approved Retrieve/Sync contracts remain in force. Use anonymized evidence only; do not transfer employer context.
