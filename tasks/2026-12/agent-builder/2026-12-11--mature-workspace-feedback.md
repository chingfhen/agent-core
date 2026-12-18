# Task: Design high-performance Agent Builder memory retrieval

**File:** `tasks/2026-12/agent-builder/2026-12-11--mature-workspace-feedback.md`
**Created:** 2026-12-11
**Last Updated:** 2026-12-19
**Priority:** Now
**Status:** Active

**Goal:** Make routine context retrieval extremely fast, low-token and accurate as Agent Builder scales, with adaptive deeper retrieval only when necessary.

**Deliverables:** Evidence-informed comparison of current task-first retrieval and candidate tools/defaults; a concrete fast-path and escalation design; prioritized changes to recommend for the framework. Include relevant mature-workspace findings rather than treating them as measured causal results.

**Success Bar:** A fresh agent quickly pinpoints the right thread/task and applicable authorities, reads only high-value context, avoids unnecessary historical reconciliation, and escalates when evidence is insufficient or a material conflict exists. Routine context spend stays roughly bounded with corpus growth; no arbitrary cap that sacrifices critical evidence or safety.

**Chosen Direction:** Research workstream approved; implementation and specific mechanisms not selected.

**Current State:** User reports OCBC Devin increasingly token-hungry; cause is unknown (harness, new skills, growing corpus, excessive reads/reconciliation, or other factors). Existing task-first references and selective working-set design are valued; new retrieval tooling and deeper mode are hypotheses. Prior mature-workspace feedback reported instruction truncation, missed lessons, stale navigation and authority drift; no fresh-session comparison established.

**Next Action:** Start here: review anonymized feedback and current Retrieve/task contracts, investigate concrete fast-path and ranked-search mechanisms, and discuss what should become opinionated behavior versus deterministic tooling. Identify likely sources of token waste without accessing employer material; compare against no-change baseline.

**Blockers:** None for read-only research; implementation and live evaluation require separately authorized scope/access.

## Shared initiative

The human-approved initiative (2026-12-19) aims for an owned, portable memory and capability framework that makes good agent behavior natural through opinionated structure, naming, interfaces, tooling and defaults while leaving semantic judgment to the agent. Aim for extremely low, roughly bounded routine tokens/time as memory grows over years, adaptive escalation only when warranted, and high-quality context that transfers across harnesses. Preserve existing confidentiality, authority, permissions, and human-controlled persistence unless separately approved changes are made. Keep Markdown a strong candidate, not a predetermined answer; no speculative complexity. No standalone performance-engineering workstream: use practical, proportionate real-work checks within each design, not a new benchmark program. The [architecture task](2026-12-19--memory-architecture-and-storage.md) owns the proposed integrated framework document (`docs/agent-builder-framework.md`, or integrate with existing design docs if that avoids duplication); each workstream contributes its findings and recommended contracts after human review.

## Research questions and candidates

- Preserve and challenge task-first navigation: direct task or thread match, relevant reference cues, minimal necessary source reads, stop when sufficient. Explore one/few-call discovery and small excerpts before full source reads.
- Research Hermes FTS5, QMD hybrid retrieval, OpenViking hierarchical retrieval, Anthropic just-in-time context, native search, and SQLite BM25/FTS5; compare practical local and remote access. Graphify only where relation discovery warrants complexity.
- Explore bounded ranked results, date filters, recency and last substantive update metadata vs creation date, Git log/history and filesystem timestamps after checkout, aliases, relevance, scope and authority. Test whether date actually helps; a recent record is not necessarily authoritative. No need to reconcile all old records.
- Explore cheap default retrieval with optional/adaptive deeper round (human cue or concrete insufficient-context/conflict trigger); define what must always be read, when to stop, and how to surface missing sources. No blind top-N truncation of critical evidence.
- Hot memory: minimal essential instructions, task summaries/active thread candidates, avoid lessons appended to AGENTS.md; investigate truncation and discoverability as separate issues. Distinguish retrieval from applying retrieved lessons (learning track).
- Diagnose possible overhead using a few representative ordinary scenarios and available evidence, not a formal benchmark project. Do not assume latest skill caused Devin usage. Compare end-to-end calls/tokens/time qualitatively or with lightweight available data; no workplace data export.

## Resume context

- [Current approved Agent Builder design](../../../docs/agent-builder-design.md) — baseline, not a commitment to future changes.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current operating contracts; load only relevant maintenance references.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Explore](../../../skills/technical-design/references/explore.md) — use for research/design; compare credible approaches and present recommendation before implementation.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — prior decisions and source-delivered vs runtime validation state.
- [Anonymized mature-workspace feedback](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — reported field evidence, not longitudinal evaluation; one truncation incident and a lesson miss; Graphify trial was code-only, not a memory benchmark.
- [Task reference](../../../skills/agent-builder-sync/references/tasks.md) — resume context contract.
- [Architecture](2026-12-19--memory-architecture-and-storage.md), [thread continuity](2026-12-19--thread-continuity-and-episodic-memory.md), [portable tooling](2026-12-10--capability-oriented-agent-builder.md) — coordinate search contracts rather than duplicate implementations.

## Prior task context retained

This expands the 2026-12-11 mature-workspace feedback task into the retrieval workstream. Original evidence remains intact. Other original themes are assigned to the architecture (authority/consistency), thread continuity (fresh sessions), capture (maintenance/uncaptured discoveries), and learning (lesson applicability) siblings. Review feedback across these tasks as relevant; no standalone redundant review. Original permission was discussion only.

## Permission boundary

Human approved this research workstream and task maintenance on 2026-12-19. Fresh human-started sessions may investigate, read relevant sources, research mechanisms and discuss designs. No approval yet for production skill/tool/doc changes, database adoption, indexing private content, automated capture, external transfer, installations, experiments against live workspaces, migrations, spending, worker launch or implementation. Seek explicit approval for consequential changes and any experiment needing authorization. Current approved Retrieve/Sync contracts remain in force. Use anonymized evidence only; do not transfer employer context.
