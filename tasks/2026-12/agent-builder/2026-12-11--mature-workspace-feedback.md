# Task: Design high-performance Agent Builder memory retrieval

**File:** `tasks/2026-12/agent-builder/2026-12-11--mature-workspace-feedback.md`
**Created:** 2026-12-11
**Last Updated:** 2026-12-19
**Priority:** Now
**Status:** Active

**Goal:** Make routine memory retrieval extremely fast, low-token and accurate as Agent Builder scales. Excellent first-pass retrieval should make years of accumulated knowledge usable at roughly bounded routine context cost. Prefer productive work over exhaustive historical recall.

**Deliverables:** Reviewed retrieval architecture and framework recommendations, including local and ChatGPT/GitHub-only routes, opinionated interfaces, conventions, reference handling, automatic index lifecycle, validation and diagnostics; practical acceptance criteria and integration with sibling workstreams. Independent Astra review precedes implementation approval.

**Success Bar:** A fresh agent quickly identifies the intended task or relevant authorities, reads only materially useful context, recognizes gaps and proceeds where safe. Deterministic capabilities remove repeated mechanical reasoning without weakening permissions or source fidelity. Retrieval works across harnesses, scales without routine context growth, tolerates imperfect files, and requires essentially no human database maintenance. Failures and fallbacks are observable without interrupting useful work.

**Chosen Direction:** Human-endorsed design direction, checkpointed for independent review; not implementation authorization. Canonical Markdown/Git, automatically managed gitignored local SQLite FTS5 search index, GitHub-native remote access; one memory contract with multiple mechanisms; opinionated defaults, strict writing/tolerant reading, bounded discovery and minimal escalation. Semantic retrieval explicitly excluded. Specific interfaces and mechanics below are proposed for vetting, not irrevocable choices.

**Current State:** Research and collaborative design discussion complete for this checkpoint. No tools, production skills, database, docs, or workspace configurations changed; no performance measurements, live indexing or fresh-session validation. The human wants Astra to independently vet the design before committing to implementation. User reports increasing Devin token use; its cause remains unknown.

**Next Action:** Astra: independently critique this proposal against current Agent Core contracts and actual tool availability; challenge assumptions, identify meaningful omissions, simpler or stronger alternatives, and changes needed before approval. Recommend a coherent direction and proportionate validation plan. Discuss only; do not implement, run experiments, or edit persistent resources without separate authorization.

**Blockers:** No blocker to read-only review. Production changes and experiments require separate human approval.

## Shared initiative

The human-approved initiative (2026-12-19) aims for an owned, portable memory and capability framework that makes good agent behavior natural through opinionated structure, naming, interfaces, tooling and defaults while leaving semantic judgment to the agent. Extremely low, roughly bounded routine tokens/time and high-quality context across years, environments and harnesses. Preserve confidentiality, authority, permissions and human-controlled persistence. No standalone performance-engineering workstream. The [architecture task](2026-12-19--memory-architecture-and-storage.md) owns the eventual integrated framework document; this task contributes retrieval findings after review. Coordinate tooling, capture, threads and learning rather than duplicating contracts or implementations.

## Agreed principles and human intent

- Framework authors make the best available tools obvious and accessible; executor agents should not have to rediscover optimal mechanics. Opinionated defaults and conventions are desirable. Prefer deterministic computation for search, ranking, filtering, formatting, validation and reference resolution; agents retain semantic judgment, applicability, authority, and decisions.
- One memory contract, multiple retrieval mechanisms. Include ChatGPT explicitly alongside local coding agents and OpenCode Mobile/Sprite; Devin, Codex and Claude Code are examples where filesystem/tool capabilities differ. Exact paths and existing native tools remain valid, especially when cheapest. Skills should clearly explain capability-dependent preferred routes with practical examples and fallbacks.
- Markdown remains canonical and Git-trackable for all memory importance levels. SQLite is an automatically generated, disposable local search accelerator, not a second authority or inaccessible store of lower-value knowledge. Human accepts gitignored designated runtime storage and wants not to manage it. Rebuild from canonical sources rather than require porting a database. Preserve current explicit workspace locators and permissions.
- Local working files, including uncommitted and newly created artifacts, are authoritative for local retrieval. Human often commits/pushes manually. ChatGPT/GitHub can see published state only; main is normal for context repos, not a guarantee of access or freshness. Preserve explicitly selected refs, independent code repo authority and legacy branch-coupled contexts.
- Strict writing, tolerant reading: validate new/changed content against conventions, but retain searchable readable text even when metadata is missing/malformed. Do not hide legacy records, mass-migrate or interrupt work for minor formatting issues.
- Bounded discovery by default, with expansion when critical evidence warrants it. One good initial attempt, one targeted expansion if likely useful; then proceed using available evidence and reasoning where safe or report the gap. Missing required authority/evidence must be obtained or block the dependent action; never invent it. A miss is not proof of absence. No compulsory deep mode or repeated search for context that may not exist.
- Graceful degradation: continue useful work when a capability fails, disclose meaningful limitations and automatically log fallback/failure observations where tooling supports it. Framework authors should be able to review actual usage and improve the system without burdening executor agents.
- Use selectable questions for meaningful collaborative choices and approvals where host capabilities support them, consistent with Grilling. No new approval ceremony, repeated approval of settled decisions, or interruption of authorized autonomous work.

## Proposed retrieval design for review

### Routes and primary toolkit

Prefer direct source reads for exact locators; otherwise local structured CLI where available; GitHub API with programmable filtering/batching for remote-only agents such as ChatGPT; native filesystem search (rg/Git grep/targeted reads) or targeted API search/read as fallbacks. Do not assume uniform tool availability or require every harness to execute scripts. No new capability registry or server.

Illustrative interface under existing agent-core CLI (names and flags provisional):
- `agent-core memory resume "high-performance memory retrieval"` — identify intended task, return actual state and continuation references; surface ambiguous matches rather than selecting a consequential wrong task.
- `agent-core memory search "deployment" --type operations` — scoped ranked candidates, excerpts and locators; support useful limit/date/project/status filters.
- `agent-core memory read <path> --section "heading"` — read current source by exact locator/section; allow multiple selected sources in one request.
- `agent-core memory references <task-path> --required` — resolve and retrieve explicitly applicable required continuation references together within sensible bounds; report unresolved or deferred required evidence.

Commands are illustrative, not implemented. Assess whether fewer operations or native composition suffice; integrate with existing CLI namespace and steward-only memory pilot without conflating their authority. Keep runtime dependency constraints (Python 3.10+, standard library) and selected-harness distribution contract; detect FTS5 availability and use fallback if unavailable. Don't require SQL knowledge or separate index management by the executor.

### Search and context structure

Use existing task headers, Markdown headings, titles, descriptions, paths, resource types and dates before introducing new metadata. Index at document granularity for task/artifact discovery and section granularity for precise source retrieval. Preserve parent title and heading context; deduplicate candidates so one long document does not crowd out others. Prefer exact title/identifier/alias, weighted title/heading/description and body matching, active task status for resumption; apply explicit workspace/project and resource scope before ranking. Recency aids discovery, not authority; capture date and substantive update dates are distinct from filesystem mtime. Keep date unknown when not established. Calibrate ranking against real scenarios instead of fixing arbitrary weights.

SQLite FTS5/BM25 is preferred local indexed mechanism because it offers mature lexical ranking, snippets, phrase/prefix matching and structured metadata filtering without extra inference or a service. Native search is a viable baseline and fallback, not discarded. Do not implement several elaborate competing search engines. At current corpus size filesystem search could already be fast; end-to-end reasoning/output/calls may be the dominant bottleneck. Validate actual benefit rather than assume indexing is faster overall.

Use progressive access without new storage taxonomies: small standing context (identity, routing, essential before-action constraints), bounded discovery (titles, metadata, excerpts), selected actual source sections/task state, ordinary investigative tools only if warranted. No dedicated deep retrieval infrastructure. Keep essential instructions available despite harness truncation; do not accumulate lessons in AGENTS.md. Do not use ranking to decide what is authorized or superseded; consult appropriate actual authority and preserve current Retrieve/Sync boundaries.

Illustrative targets, not measured or fixed acceptance thresholds: warm local search under 100 ms including relevant freshness cost where practical; ~5 discovery results and ~300 tokens (roughly 100–500); 1–3 routine retrieval tool calls; zero additional model inference inside retrieval mechanics. Measure end-to-end task tokens and latency where available, not merely output length. Never truncate required evidence silently; explicitly indicate more results, partial coverage and required reads that exceed budget.

### Executable references

Retain normal Markdown links in task Resume context with existing relevance/authority descriptions. Parse links and resolve relative paths and anchors; only recognize explicit structured cues (e.g. Required / Conditional) mechanically where reliable. Unclassified links remain valid and agent-selected; do not infer mandatory status from ambiguous prose. Required means before the applicable action, not always indiscriminate loading. Batch selected reads, deduplicate, enforce confirmed workspace/backend boundaries, report broken references or missing required content. No recursive graph traversal or automatic command execution. Prefer one durable task/reference authority and no new relationship registry. Review parser robustness for legacy layouts, fenced code, anchors, malformed references, and scoped cross-repo links. Missing or ambiguous metadata must not silently suppress relevant sources.

### Automatic index lifecycle

Proposed gitignored workspace-local runtime directory (e.g. `.agent-builder/`); SQLite index derived solely from approved readable memory roots, not arbitrary filesystem/code scans. Lazy initialization, refresh on use as necessary; no daemon or manual reindex ritual. Incremental change detection includes new, modified, deleted, renamed, uncommitted and pulled files. Lightweight filesystem metadata can identify candidates; content fingerprints/appropriate verification where needed. Do not equate mtime with substantive recency or HEAD with local freshness. Address same-mtime changes, checkout/restore, schema changes, concurrent access, interrupted refresh, corruption and safe rebuild. Use transactional updates; read current actual source for consequential claims. If freshness cannot be established, report limitation and use source/native fallback; do not silently return stale permission or state. Respect existing gitignore/ownership gates; no installation or file changes authorized here.

### ChatGPT/GitHub-only route

Use current GitHub connector search, exact-path and line-range reads; use programmable tool orchestration to filter index/candidate results before they enter reasoning context and batch independent selected source reads where supported. A read-only lookup in this conversation fetched the actual 7,865-character task index and filtered to one matching line; this establishes available filtering capability, not end-to-end token savings. Earlier broad reads also returned excessive context. Skill authors should make the efficient pattern explicit. GitHub search has default-branch/index coverage limitations; verify actual sources at configured ref and report inaccessible/unpublished state. Native direct API reads remain fallback. No remote service, committed SQLite or generated remote catalogue required initially. Consider alternatives only if ordinary remote retrieval proves inadequate.

### Change-driven validation and observability

Integrate deterministic validation into authorized Sync writes for the changed artifact and directly affected links/index entries. Validate expected structure, task metadata/status, required references, relevant uniqueness and navigation consistency; do not scan all historical content per write. Strict writing means meaningful violations should be flagged and corrected where cheap and necessary, not that minor convention issues must block work. Critical validity/authority problems block only affected dependent actions; minor warnings log and continue. Missing metadata remains searchable (unknown status/date, filename fallback). Do not create a new approval gate or weaken existing ones. Full diagnostic/integrity review only when warranted/requested.

Automatic machine-generated diagnostics are a framework-wide requirement direction, especially graceful degradation. Collect bounded, structured local observations with no additional model inference: duration, result count, empty searches (not proof of failure), validation warnings, parse/metadata/reference errors, index refresh/rebuild/corruption, backend availability and fallback activation/reason, outcome and tool version. Failures including fallback success should be recorded automatically; do not make agents write routine reflections or fix incidental problems during work. Store locally in gitignored runtime state (illustrative JSONL with rotation or another simple bounded mechanism); exclude from ordinary recall. Logging must be best-effort, low overhead, concurrency-safe and not itself prevent useful work. Avoid raw queries, document bodies, secrets and sensitive paths by default. No automatic export or cross-workspace transfer. Provide compact on-demand aggregated summary and explicitly authorized, reviewable sanitized export (illustrative `agent-core diagnostics summary/export`) to let the author improve the framework from evidence. ChatGPT-only cannot automatically persist local logs; acknowledge gap and surface material failures without a new logging service. Exact schema/retention/interface remain executor design choices subject to review.

## Practical acceptance and review questions

Use a few representative ordinary cases, not a new benchmark program. Compare existing task-first/native search baseline and proposed path for end-to-end correctness, relevant-source recall, authority/applicability, tokens/calls, latency (including freshness/validation/logging), and maintenance cost. Keep performance targets provisional until observed.

- Fresh agent resumes known or imperfectly named task, resolves ambiguity, reads actual current state and only needed references; does not re-read full catalogue.
- Search across old/recent records, relevant sections, and operational context with conflicting/superseded guidance; current authority wins, not timestamp or relevance score.
- Malformed or legacy readable artifact remains discoverable; validation catches affected structural issues without blocking unrelated work.
- New/modified/deleted/renamed uncommitted files appear correctly; stale/missing/corrupt index, unsupported FTS5 and concurrent access recover or gracefully fall back, with automatic diagnostics.
- Missing required reference or authority blocks dependent action rather than fabricating or silently truncating evidence; ordinary nonexistent knowledge stops after bounded discovery/justified expansion.
- ChatGPT/GitHub-only route can access the same published canonical memory using efficient filtering/batching; note coverage and unpublished state.
- Validation and diagnostics scale with changed artifacts/operations, not total corpus; logs remain bounded, isolated and privacy-preserving. Author can inspect/export diagnostics without reading whole memory.
- Verify actual runtime use/adoption separately from static source checks. No authorized live experiment yet.

Independent review should especially challenge freshness cost vs index benefit, convention/parser robustness, overly ambitious interface surface, remote/local divergence, lifecycle and permission interaction, diagnostics usefulness/privacy, and whether first-pass ranking actually reduces total context consumption. Identify the cheapest decisive checks, what should remain executor discretion, and what warrants human choice. Suggest simpler mechanisms or scope cuts if better.

## Deferred / excluded

Semantic search, embeddings, vector databases, QMD-style model reranking, GraphRAG/knowledge graphs, dedicated deep retrieval modes/infrastructure, mandatory generated summaries, always-on servers, telemetry services, automatic exports, automatic skill rewriting, comprehensive validation each invocation, speculative migrations and formal benchmark project. QMD/OpenViking/Letta/Hermes are inspiration, not dependencies. Do not reintroduce semantic retrieval merely because ordinary lexical search misses a query; human explicitly rejected it.

## Evidence and rationale

The current December 12 Retrieve/Sync redesign already values task-first navigation, selective references, independent context roots and bounded working sets. Preserve these while moving mechanical work into tooling. Mature-workspace feedback reported roughly 62 KB AGENTS.md (43 KB inline lessons), one automatic truncation incident, one applicable lesson miss, stale navigation and authority inconsistencies; these are reported observations, not causal performance measurements. Graphify trial was on code, not document memory. No evidence that latest skill caused Devin's increasing token consumption. Historical steward JSONL/SQLite pilot is separate; derived SQLite experience does not prove this proposed retrieval system. Research mechanisms informing the proposal: FTS5 lexical search, Hermes searchable session history, OpenViking progressive context layers, Letta core/archive distinction, Anthropic just-in-time context engineering and LongMemEval temporal/update/abstention considerations. Review original technical sources if material, without repeating broad research by default.

- [SQLite FTS5 documentation](https://sqlite.org/fts5.html) — ranking, snippets, tokenizer capabilities.
- [Anthropic context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — selective just-in-time context.
- [GitHub REST search](https://docs.github.com/en/rest/search/search) — remote search constraints.

## Resume context

- [Current approved Agent Builder design](../../../docs/agent-builder-design.md) — baseline and authority, not yet replaced by this proposal.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current operating contracts.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Develop](../../../skills/technical-design/references/develop.md) — review/deepen the proposal; Explore if evidence warrants alternatives.
- [Grilling](../../../skills/grilling/SKILL.md) — selectable questions for meaningful human decisions.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — prior decisions and source-delivered vs runtime validation state.
- [Anonymized mature-workspace feedback](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — reported field evidence; no longitudinal evaluation.
- [Historical steward memory pilot](../../../docs/memory-pilot.md) — separate JSONL and derived SQLite history.
- [Task reference](../../../skills/agent-builder-sync/references/tasks.md) — continuation contract.
- [Architecture](2026-12-19--memory-architecture-and-storage.md), [thread continuity](2026-12-19--thread-continuity-and-episodic-memory.md), [portable tooling](2026-12-10--capability-oriented-agent-builder.md), [capture](2026-12-19--memory-capture-and-consolidation.md), [learning](2026-12-19--cumulative-learning-and-capability-development.md) — coordinate contributions to shared framework; not all required for review.

## Permission boundary

Human approved research/task maintenance and this design checkpoint on 2026-12-19, and requested independent Astra review before implementation. Read-only review and discussion permitted. No approval for production skill/tool/doc changes, database adoption, indexing private content, automated capture, external transfer, installations, experiments against live workspaces, migrations, spending, worker launch or implementation. No task edits by reviewer unless separately requested. Current Retrieve/Sync contracts remain in force. Use anonymized evidence only; do not transfer employer context. Architecture workstream owns the eventual framework document after separate approval.
