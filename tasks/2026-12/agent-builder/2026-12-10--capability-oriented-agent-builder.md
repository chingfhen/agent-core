# Task: Design opinionated tooling and portable memory interfaces

**File:** `tasks/2026-12/agent-builder/2026-12-10--capability-oriented-agent-builder.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-19
**Priority:** Next
**Status:** Active

**Goal:** Design opinionated, portable memory interfaces and executable capabilities that make good Retrieve/Sync behavior natural across agent harnesses.

**Deliverables:** A recommended minimal toolkit/interface design with rationale, local and remote compatibility, scope/authority boundaries, failure/recovery behavior and integration into the shared framework; practical proposals for reducing repeated maintenance work.

**Success Bar:** Agents use inexpensive deterministic tools for appropriate search, bounded reads, file/index updates and verification instead of spending tokens interpreting repeated procedures; semantic judgment stays with the agent. Supports multiple harnesses without a required always-on server or speculative dependency.

**Chosen Direction:** Research workstream approved; implementation and specific mechanisms not selected.

**Current State:** Original capability-oriented maintenance task identified potential small deterministic helpers; no implementation selected. Human now approves broader exploration of a harness-independent memory toolkit distributed through Agent Core, including possible CLI/MCP/interfaces.

**Next Action:** Compare existing commands, filesystem and GitHub access, executable helper approaches, and native harness capabilities. Coordinate with retrieval and capture workstreams; recommend the smallest useful interface before designing implementation.

**Blockers:** None for read-only research; implementation and live evaluation require separately authorized scope/access.

## Shared initiative

The human-approved initiative (2026-12-19) aims for an owned, portable memory and capability framework that makes good agent behavior natural through opinionated structure, naming, interfaces, tooling and defaults while leaving semantic judgment to the agent. Aim for extremely low, roughly bounded routine tokens/time as memory grows over years, adaptive escalation only when warranted, and high-quality context that transfers across harnesses. Preserve existing confidentiality, authority, permissions, and human-controlled persistence unless separately approved changes are made. Keep Markdown a strong candidate, not a predetermined answer; no speculative complexity. No standalone performance-engineering workstream: use practical, proportionate real-work checks within each design, not a new benchmark program. The [architecture task](2026-12-19--memory-architecture-and-storage.md) owns the proposed integrated framework document (`docs/agent-builder-framework.md`, or integrate with existing design docs if that avoids duplication); each workstream contributes its findings and recommended contracts after human review.

## Research questions and candidates

- Compare plain skills, native commands, scripts/CLI, libraries, MCP, and repository-distributed tools; what a Git repo can provide as a portable framework rather than an agent runtime. Consider local OpenCode/Codex, cloud Devin and ChatGPT/GitHub-only access; no assumption all platforms can execute scripts.
- Explore unified scoped search/read/write interfaces, top-N results and date filters, deterministic indexing, link/frontmatter/permission checks, guarded writes, batching and recovery. Distinguish generated index state from canonical memory and support fallbacks.
- Consider opinionated resource naming/layout and safe defaults that minimize tool instructions and calls. Avoid forcing a CLI, registry, or service on workflows where native capabilities suffice. Respect existing dependency/runtime constraints.
- Keep read/write permissions explicit, protect workplace isolation and prevent tool results from authorizing actions. Tooling must not replace semantic decisions or blindly reconcile history.
- Compare total end-to-end cost, maintainability and failure modes using representative workflows, without a standalone benchmark program. Coordinate with existing Agent Core sync distribution, trustworthy Git delivery, System Operations and branch continuity tasks.

## Resume context

- [Current approved Agent Builder design](../../../docs/agent-builder-design.md) — baseline, not a commitment to future changes.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current operating contracts; load only relevant maintenance references.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Explore](../../../skills/technical-design/references/explore.md) — use for research/design; compare credible approaches and present recommendation before implementation.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — prior decisions and source-delivered vs runtime validation state.
- [Skill design guide](../../../docs/skill-design-guide.md), [Agent Core operating manual](../../../docs/agent-core-operating-manual.md) — existing conventions and distribution.
- [Cross-branch context](2026-12-09--discover-project-context-across-branches.md) and [trustworthy Git delivery](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) — avoid overlapping implementation.
- [Architecture](2026-12-19--memory-architecture-and-storage.md), [retrieval](2026-12-11--mature-workspace-feedback.md), [capture](2026-12-19--memory-capture-and-consolidation.md), [learning](2026-12-19--cumulative-learning-and-capability-development.md).

## Prior task context retained

Expands the 2026-12-10 capability-oriented maintenance task; preserves original intent to reduce repeat maintenance, context reads, errors and supervision through narrowly scoped deterministic helpers. Original no-implementation gate remains; earlier references to retired Agent Builder skill replaced with current Retrieve/Sync.

## Permission boundary

Human approved this research workstream and task maintenance on 2026-12-19. Fresh human-started sessions may investigate, read relevant sources, research mechanisms and discuss designs. No approval yet for production skill/tool/doc changes, database adoption, indexing private content, automated capture, external transfer, installations, experiments against live workspaces, migrations, spending, worker launch or implementation. Seek explicit approval for consequential changes and any experiment needing authorization. Current approved Retrieve/Sync contracts remain in force. Use anonymized evidence only; do not transfer employer context.
