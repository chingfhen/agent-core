# Task: Implement high-performance Agent Builder memory retrieval

**File:** `tasks/2026-12/agent-builder/2026-12-11--mature-workspace-feedback.md`
**Created:** 2026-12-11
**Last Updated:** 2026-12-20
**Priority:** Next
**Status:** Blocked

## Current

**Goal:** Let a fresh agent start useful work quickly and accurately after years of accumulated memory, with roughly bounded routine context cost and no human database upkeep.

**Current State:** Source complete: lean next-action preflight, offline task-first `resume`, scoped `search`, batch `read`, disposable FTS5 and private diagnostics. Verified synthetic exact, ambiguous, legacy, stale, scope-change, corruption, contention and no-write paths. Corrected and regression-tested late-reference and filtering defects found in review. See [measured source evidence](#delivery-evidence). Installed behavior remains unverified.

**Chosen Direction:** Deliver the smallest sufficient current context. Skip retrieval when possible; otherwise use direct reads, task-first continuation or scoped discovery. Markdown is canonical, Git optional, SQLite FTS5 disposable. Favor fast discovery with safeguards. Keep execution lean and **Sync exclusively human-triggered**.

**Permission Boundary:** Human authorized these six workstreams in the Agent Core development checkout, including production source, synthetic checks, these tasks/index and verified direct delivery to `main` for this undertaking. No live installation, consumer migration, private indexing, access changes, other repo edits or live trials. Recheck current authority; this record grants none.

**Next Action:** On separately authorized adoption, run equivalent cold continuation and discovery cases through native, unindexed and indexed routes. Include remote non-default ref and unavailable/unpublished source cases. Verify actual first decisions, source coverage and context cost.

**Blockers:** Installed route and live evaluation permissions and targets are not approved. Native/GitHub and matched model-level cost acceptance are outstanding.

## Resume context

Use the delivered source and current evidence first. Below, implementation sequences and review findings are the approved baseline at `aab560b`, not instructions to repeat completed steps or statements of current permissions.

### Required before source changes

- [Steward contract](../../../AGENTS.md) and [workspace configuration](../../../docs/workspace-configuration.md) — ownership, routing, permissions and source versus installation.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md) and [Tasks](../../../skills/agent-builder-sync/references/tasks.md) — reconcile current activation, execution safeguards and bookkeeping together. Follow current loading rules until replaced.
- [Agent Builder design](../../../docs/agent-builder-design.md) — start with “Current architecture”; distinguish operating contracts from historical defaults.

### Conditional

- [Launcher](../../../agent_core/bootstrap.py), [packaging](../../../pyproject.toml), [distribution contract](../../../docs/consumer-repo-enrollment.md) and [operating manual](../../../docs/agent-core-operating-manual.md) — interface, availability and delivery.
- [KB conventions](../../../skills/agent-builder-sync/references/knowledge-base.md) — metadata, aliases, indexes and recall scope. [Memory pilot](../../../docs/memory-pilot.md) — separate steward-only ledger, outside this feature.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — historical rationale and reported workspace feedback only; former skill paths and past approvals are not current instructions.

## Deliverables and success bar

Deliver coordinated source guidance, retrieval helpers, disposable local acceleration, a GitHub-only route, changed-content validation, bounded diagnostics and representative verification. A fresh agent should find the intended task or authoritative evidence, distinguish present state from history, identify the next permitted action and stop when sufficiently grounded. An agent without the helpers must still be able to work from Markdown. No additional model inference inside retrieval mechanics.

Optimize total cost from request to correct action, including standing instructions, skill loads, retries, source reads and tool calls. A faster query that increases irrelevant reading or obscures an authority gap is a regression.

## Delivery evidence

Linux, Python 3.13.17; disposable workspace with 501 eligible synthetic documents and one exact diagnostic identifier match. Five observations per warm/native/live route; one fresh cache creation. End-to-end CLI timings include process startup, scoping, JSON, live verification and (for FTS) observations. Native baseline is a small in-process literal scan plus source read, without the helper's metadata or scope checks. All routes found the same source.

| Route | Median elapsed | Returned bytes |
| --- | ---: | ---: |
| Native literal scan and source read | 17.9 ms | 835 |
| Offline live search | 310.2 ms | 453 |
| First FTS operation | 359.4 ms (one run) | 486 |
| Warm FTS | 98.5 ms (91.0–129.3 ms) | 485 |
| Exact resume (separate small fixture) | 74.2 ms | 561 |

Warm refresh contributed 10.9 ms median; first refresh 272.7 ms. The matching search uses one CLI invocation; warm filtering reopens only live candidates in the regression test. Warm FTS reduced this helper's work; cold indexing was slower than unindexed search and the simple native scan was quickest on this small corpus. These are mechanical wall times and response sizes, not model-token counts, semantic recall rates or cross-harness savings. Use direct/native reads when sufficient. No private-workspace indexing was performed.

## Implementation sequence and approved decisions

### 1. Make continuation inexpensive and preserve human control

- If supplied context suffices, proceed. Ordinary exact lookups need no mandatory skill activation. Retrieve owns orientation and a compact execution contract for already-authorized saved work. Put the checks in one place, inline or in a short shared reference; avoid duplicate operating rules.
- Preserve identity, applicable instructions, target repo/ref, actual task state, goal, acceptance, constraints, blockers, dependencies, legacy gates, relevant permissions, required sources, next-action preflight, verification and stop conditions. Reconcile stale commands with current evidence. Status, priority, access, search results and past approvals do not grant authority. Missing required evidence blocks only the dependent action.
- **The human chooses when to Sync.** Resuming, executing, finishing or reaching a checkpoint does not trigger Sync, task/index bookkeeping, capture, reconciliation or any other durable memory update. Report outcomes, unsaved checkpoints and remaining obligations in chat. Load Sync and relevant authoring references on an explicit human maintenance cue, respecting narrower scope and local gates. Preserve independent operational and Python safeguards; this work grants no new environment or maintenance permissions.
- Replace the mandatory full Sync + Tasks load for execution and the execution-time bookkeeping allowance together. Reconcile skill descriptions, callers, setup fragments, handoff instructions, affected guidance and tests. Keep essential before-action constraints inline; do not accumulate lessons or task summaries in AGENTS.md. Check actual harness activation separately from source delivery.

### 2. Make canonical Markdown useful without tooling

- For new or substantively maintained tasks, put a complete **Current** entry point first: identity, status, goal, actual state, current direction, next action, permission and blockers. Follow with **Resume context** and explicit **Required** / **Conditional** references with purpose and applicability. Keep decisions, detailed work and evidence below. Use this task as an example, not a rigid template. Retain Brief/Standard/Detailed flexibility and exact stable paths.
- Extract current wording and locators from the actual task, not a separately saved or generated summary. Recognize legacy headers, varied casing and permission sections anywhere in the file. Never imply a partial extract is the whole task. Surface ambiguity, conflicting gates, unparsed critical content and additional sections; read the necessary original text before dependent work.
- During authorized Sync, use descriptive titles, headings, descriptions, established aliases, ticket IDs and exact technical strings where useful. Preserve compact unfinished-task and KB navigation indexes for humans, remote access and fallback. No mandatory tags, new catalogue, wholesale rewrites or migration.
- Validate only changed artifacts and directly affected links/index entries during Sync. Check relevant structure, status, uniqueness, navigation, permissions and required references. Correct consequential defects within scope; flag unresolved blockers, warn on minor issues and preserve successful authoritative writes if navigation fails. Tolerate malformed readable text on retrieval: fall back to filename/body and unknown metadata. No historical sweep.

### 3. Deliver three operations before adding acceleration

Use native reads where cheapest. Provide three composable operations locally; equivalent outcomes via available tools elsewhere. Illustrative CLI spellings:

| Operation | Contract |
| --- | --- |
| `agent-core memory resume "retrieval design"` | Prefer exact task, then active index, then targeted task search across aliases and months. Return current source-backed brief, required/conditional pointers and gaps. Present plausible alternatives when materially ambiguous. |
| `agent-core memory search "deployment timeout" --type operations` | Scope before ranking. Return distinct candidates, short excerpts, source/section locators, useful metadata, more-results and coverage indicators. Support useful project, type, status, date and limit filters. |
| `agent-core memory read <source> --section "Recovery"` | Read current source directly, without database initialization or refresh. Support selected sections, batched sources and applicable reference resolution. |

- Exact reads and resolved continuations bypass broad discovery. For standalone questions go to the relevant owner directly. Try one good discovery pass and one targeted expansion when useful; proceed safely or report the gap. A miss never proves absence. Required evidence is not subject to a silent budget cutoff.
- Use confirmed workspace/project/resource locators, not cwd or Git root alone. Respect explicit operation overrides, legacy path bases, external checkouts, independent context/code refs and confidentiality boundaries. Never silently substitute an inaccessible resource. Exclude unrelated roots, code scans, archive, inbox, generated state and diagnostics from ordinary discovery. Retain applicable legacy and retired KB evidence.
- Resolve a small, documented Markdown subset: relative links, headings, anchors and explicit classification. Deduplicate and batch selected reads. Respect scope after path resolution, including redirects through filesystem links; require confirmed backend/repo/ref for cross-repo reads. Skip fenced examples; expose ambiguous anchors, broken links, unsupported syntax and deferred required reads. Unclassified links remain agent-selected. No inferred obligations, recursive traversal or command execution.
- Keep the command path lightweight, offline and independent of skill publication. Do not route retrieval through `refresh_and_launch`, a Git pull, clean-checkout gate or publication process. Preserve existing launcher safeguards for publication. Python 3.10+, standard library only, Windows and Linux; no assumption that CLI, shell `rg`, FTS5 or programmable batching exists. Document discovery and fallback examples. Verify helper availability independently of skill installation.

### 4. Accelerate scoped discovery with SQLite FTS5

- Use one disposable local index per approved workspace/confidentiality boundary with independently refreshable resource scopes. Only index approved readable memory roots. Search for tasks must not require refreshing unrelated KB history. Canonical local files include uncommitted and newly created material; Git is optional and HEAD alone is insufficient.
- Index documents and sections with parent title/heading context. Prefer exact IDs, paths, aliases and titles, then weighted headings/descriptions/body using lexical ranking. Preserve literal matching for punctuation-heavy identifiers, paths, flags and errors. Return each document with its strongest relevant section rather than filling results with one long file. Prefer unfinished tasks for resumption; recency helps discovery, never authority. Distinguish capture, substantive update and event dates; mtime is not any of them.
- **Approved consistency trade-off: fast with safeguards.** Refresh relevant scopes lazily with inexpensive metadata and selective content checks. Detect ordinary edits, new files, deletions, renames, pulls and restores on the next relevant search. Reopen selected sources, discard stale hits and use targeted live discovery on weak results, suspected gaps or uncertain freshness. A rare replacement preserving all observed metadata may escape otherwise convincing broad discovery. Never rely on cached state for consequential evidence or permissions.
- Use transactional updates, bounded contention handling and safe rebuilds after interruption, corruption, schema or scope change. Never expose old-scope results after access or routing changes. Fall back to scoped live reads/search on unavailable FTS5, unsafe/unwritable storage, failed refresh or contention. Include eligible untracked files; do not assume default Git/native ignore behavior matches approved recall scope. Report material coverage limitations.
- Treat derived data, including SQLite sidecars and residual deleted content, as sensitive. Lazy automatic upkeep is limited to designated, approved, untracked runtime storage (e.g. `.agent-builder/`); verify ownership, isolation and exclusion. No implicit Git/ignore changes. Explicit no-write operation or absent runtime approval means no persistent cache or logs. No daemon, watcher, scheduled job or human reindex ritual.

### 5. Support remote retrieval and observable degradation

- ChatGPT/GitHub-only: prefer exact paths, existing compact indexes, scoped filtering/batching where supported, then targeted search or directory/tree inspection. Verify actual sources at the configured ref; pin related reads to one commit when supported. Account for default-branch search, lag, size limits, truncation, inaccessible sources and unpublished local changes. Never promise visibility of local edits. Verify code revisions separately. Provide a direct-read route without scripting or a new remote service.
- In approved runtime storage, automatically record bounded local observations: operation/route, total and refresh durations, result count, output bytes, truncation, validation/reference warnings, fallback reason and outcome, rebuilds and tool version. Best-effort, concurrency-safe, rotated or otherwise bounded, with a compact on-demand summary. No raw queries, bodies, sensitive paths, secrets, automatic exports or promotion to memory. Logging failures cannot block work. Disclose material failures when logging is unavailable.
- Tool success does not establish correct recall. Native bypasses and remote-only activity may be unobservable. Defer sophisticated export tooling; any future export requires explicit authorization and review.

## Verification and acceptance

When authorized, compare **A** current task-first/native behavior, **B** improved Markdown and deterministic helpers without persistent indexing, **C** the same helpers with FTS5. Use the same small set of representative, safe cases. Measure correct source selection, first-pass recall, correct next permitted action, irrelevant context, calls, end-to-end latency and tokens where observable. Include startup, refresh, verification and diagnostics. Separate cold/warm and local/remote findings; no standalone benchmark project.

| Case | Required result |
| --- | --- |
| Sufficient context, known source, exact task | No unnecessary lookup, index startup or catalogue read. Current task state and applicable gates survive extraction. |
| Imperfect name, ambiguous siblings, stale index | Find the intended task or present alternatives. Never silently pick consequential work. |
| Authorized execution through completion | No full maintenance load solely for execution; no automatic durable updates. Explicit Sync updates only authorized surfaces. Explicit no-write leaves no persistent runtime state. |
| Older evidence, superseded guidance, technical aliases | Find useful sections without duplicate crowding; distinguish evidence, accepted intent, permissions and implementation. |
| Malformed metadata, late permission boundary, broken/escaping links, missing evidence | Readable material remains discoverable. No scope escape, silent omission or fabricated authority. Ordinary misses stop promptly. |
| Local changes, stale hits, unavailable FTS5, corruption, concurrent refresh | Observe normal changes, verify sources, recover or disclose fallback. Confirm scope isolation, bounded private diagnostics and no manual maintenance. |
| GitHub-only, non-default ref, unpublished change | Read available published evidence at the intended revision, identify coverage limits and avoid false local freshness claims. |

**Provisional targets, not measured guarantees:** one direct read for a known source; one operation for clear routine continuation where supported; 1–3 routine retrieval interactions; roughly 300–600 tokens for a continuation entry point and 200–400 for discovery (about five candidates); warm local search under 100 ms where practical including relevant overhead. Never truncate necessary evidence silently. Prefer correct low-cost action to meeting a number.

Verify source integration and relevant regression checks, then separately verify actual fresh-session use on authorized harnesses and representative workspace entry points. Report baseline comparisons, failures and unverified adoption explicitly. Do not claim completion of pending runtime acceptance without evidence or explicit waiver. Save outcomes only on human-triggered Sync.

## Scope, coordination and evidence

- **Executor discretion:** exact component layout, command spelling, narrow parsing conventions, SQLite schema, ranking weights, refresh heuristics, output formatting, runtime filenames and bounded retention. Preserve the three outcomes and safety contracts. Escalate material changes to authority, storage boundaries, dependencies or scope.
- **Excluded:** semantic search, embeddings, model reranking, knowledge graphs, compulsory deep mode, mandatory summaries, new registries, committed databases, background services, automatic durable capture, telemetry services and skill rewriting.
- **Shared initiative:** [Architecture](2026-12-19--memory-architecture-and-storage.md) owns the eventual integrated framework document. Coordinate the execution brief with [thread continuity](2026-12-19--thread-continuity-and-episodic-memory.md), manual persistence and validation with [capture](2026-12-19--memory-capture-and-consolidation.md), distribution with [portable tooling](2026-12-10--capability-oriented-agent-builder.md) and discoverability with [learning](2026-12-19--cumulative-learning-and-capability-development.md). Reuse shared contracts; no duplicate implementations or implied sibling-task approval.
- **Review baseline (`6d9f94e`):** Sync + Tasks totaled 4,974 words before the task itself. The prior brief placed permissions at the end; a predecessor linked a retired skill. Native file tools were available here while `agent-core` and shell `rg` were absent from PATH. These are source/environment observations, not token or latency measurements.
- **Field evidence:** the prior anonymized summary reported ~62 KB of standing guidance, ~43 KB of inline lessons, one truncation incident, a missed lesson and navigation drift. Original private record unavailable during review. No causal explanation for reported Devin token growth or proven cross-harness savings. Use anonymized evidence only.
- **Technical references:** [SQLite FTS5](https://www.sqlite.org/fts5.html), [GitHub REST search](https://docs.github.com/en/rest/search/search), [repository contents](https://docs.github.com/en/rest/repos/contents), [ChatGPT GitHub access](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt). Recheck changing capabilities when material.
