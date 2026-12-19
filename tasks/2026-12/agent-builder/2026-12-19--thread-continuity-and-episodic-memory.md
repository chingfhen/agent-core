# Task: Implement thread continuity and episodic memory

**File:** `tasks/2026-12/agent-builder/2026-12-19--thread-continuity-and-episodic-memory.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-20
**Priority:** Next
**Status:** Active

## Current

**Goal:** Resume meaningful ongoing work or discussions across sessions, models, harnesses and application branches with minimal human restatement, context reads and maintenance. Make handoffs predictable and give the receiving agent enough context and discretion to act within its authority.

**Success Bar:** A fresh agent finds the intended thread from ordinary wording, understands the current goal, accepted reasoning, progress, unresolved questions, relevant evidence and next permitted action, and resumes without a transfer prompt when durable context suffices. Task-only updates suffice when nothing belongs elsewhere. Bare handoff is read-only; explicit Sync plus handoff saves within scope then briefs. Recover additional historical detail only through authorized available sources; never require original chats for ordinary continuation.

**Chosen Direction:** Retain tasks as the durable thread representation and the existing active index as navigation. Adopt the approved retrieval and capture contracts intact. Preserve the discussion's current frontier; use optional native episodic recall and conditional references when useful. Keep independent Session Handoff; **bare handoff is read-only**, with no implied save or execution. Defer a separate session store, transcript exports, adapters and new skills.

**Current State:** Human approved the read-only handoff decision and authorized detailed task/framework finalization and independent review. The [framework](../../../docs/agent-builder-design.md#continuity-and-retrieval) records the intended design. First-round design brief is implementation-oriented; Astra independent review is pending. No production source changes, private session reads, indexing, experiments or runtime acceptance performed under this workstream.

**Next Action:** Astra independently vet and refine this brief and its directly affected framework/index text. Resolve routine design ambiguities independently; surface only consequential choices genuinely requiring human judgment. Finalize the brief and report findings, residual uncertainties and readiness; do not implement. Once review is complete, on a separate explicit implementation instruction, coordinate source delivery with retrieval steps 1–2 and capture's lean Sync work.

**Blockers:** No known unresolved design decision preventing independent review. Production implementation authorization, and later approved environments/access for behavioral validation, remain outstanding.

**Permission Boundary:** Human authorized research, this task and its index, relevant framework design maintenance and Astra's independent review/refinement of those same surfaces. Review may read relevant sources and public documentation and make proportionate non-production design refinements within the selected direction; preserve settled choices and raise consequential changes before adoption. No authority to edit production skills/tools, change operating guidance, index private sessions, export data, install, migrate, launch workers, spend, run live experiments or implement. Publication of the scoped design maintenance to Agent Core main is authorized by this request; it grants no further publication or production authority. Current operating contracts, local steward rules and confidentiality remain binding until authorized source delivery.

## Resume context

### Required for independent review and before relevant source work

- [Framework — continuity and retrieval](../../../docs/agent-builder-design.md#continuity-and-retrieval) — intended design authority; distinguish target from current source.
- [Approved high-performance retrieval brief](2026-12-11--mature-workspace-feedback.md) — owns the lean execution path, Current extraction, resume/search/read, scoped discovery, caching and remote fallback. Check actual delivery of steps 1–2; no parallel retrieval implementation.
- [Approved capture brief](2026-12-19--memory-capture-and-consolidation.md) — owns inexpensive Sync, task checkpointing, admission and consolidation. Independent review complete; do not reopen.
- [Architecture brief](2026-12-19--memory-architecture-and-storage.md) — coordinated delivery and storage/authority boundaries; same integrated framework page.
- [Steward rules](../../../AGENTS.md), [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md), [Tasks](../../../skills/agent-builder-sync/references/tasks.md), [Session Handoff](../../../skills/session-handoff/SKILL.md) — current operating contracts and the activation conflict. Keep actual local write gates until deliberately changed within authorized implementation.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Develop](../../../skills/technical-design/references/develop.md) — independent design refinement where applicable.

### Conditional

- Activation alignment: [workspace configuration](../../../docs/workspace-configuration.md), [workspace setup guidance](../../../skills/agent-builder-sync/references/workspace.md), [migration](../../../skills/agent-builder-sync/references/migration.md), [operating manual](../../../docs/agent-core-operating-manual.md), [workspace scenarios](../../../tests/workspace-workflow-scenarios.md), [source contract checks](../../../tests/test_workspace_contracts.py). Inspect active callers and examples, not historical references as current instructions.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md), [cross-branch task](2026-12-09--discover-project-context-across-branches.md), [historical continuity task](../../2026-11/workflow-continuity/2026-11-08__refine-discovery-and-handoff.md) — rationale/history and separate adoption gates, not current merge/install instructions.
- [Distribution and Session Handoff validation](../skill-design/2026-12-10--retire-unused-skills.md) — coordinate installed-skill discovery and behavioral validation; no separate handoff rollout or migration project.
- [Portable tooling](2026-12-10--capability-oriented-agent-builder.md) and [cumulative learning](2026-12-19--cumulative-learning-and-capability-development.md) — sibling workstreams own tool delivery and capability development, respectively.

## Diagnosis and evidence

Current Tasks already admits ideas, investigation, design and non-coding work, retains stable paths, supports selective continuation links and separates priority/status/permission. Current Retrieve already prefers known tasks, then the active index and targeted search. The approved framework has already selected unified thread semantics, Markdown, optional Git and disposable local FTS5. The remaining work is to make that behavior reliable, including for ongoing discussions, and align handoff cues with explicit maintenance.

Observed incident: during capture-design review, Astra asked the human to choose whether a bare handoff meant brief-only or save-then-brief. Current Session Handoff declares itself read-only; Sync description/routing and Tasks checkpoint guidance treat explicit project pause/handoff as a maintenance cue; the steward guidance and scenario 14 reinforce that older interpretation. The original transfer prompt also emphasized challenging decisions without clearly assigning routine ambiguity resolution to the recipient. The incident establishes friction, not a controlled attribution of cause. The capture-design review subsequently concluded and was approved; do not reopen it.

## Approved operating direction

### 1. One durable thread, many sessions

- A thread is one independently resumable subject/outcome. A session is an interaction in a particular harness; one thread may span many sessions and one session may touch several threads. Task files represent durable thread state, not transcripts or ephemeral session records. The task itself is authoritative for current work; indexes/caches are derived navigation.
- Keep existing `tasks/` paths, creation month/workstream conventions, aliases, existing indexes and closed files. For new workspaces follow the framework's project layout. Stable identity is the confirmed workspace/project and task locator, independent of application repo/branch/model. No mandatory opaque ID, tags, thread registry, separate tree, per-session file or rename/migration merely to change terminology.
- Create a task on authorized maintenance only if future continuation materially benefits; reuse a matching existing task. Split only if outcomes, verification or permissions can proceed independently. Cross-project references do not merge ownership. A session break is not On Hold; closed work can be explicitly revisited/reopened under existing lifecycle rules. Priority/status never grant authority.
- Keep the approved Current + Resume context format flexible by consequence and depth. Current must convey goal, actual state, accepted direction, next permitted action, blockers and applicable permission. For a discussion preserve the **current frontier**: the unresolved question or trade-off, what is already accepted, evidence still needed, decision owner and useful next investigation. No artificial deliverable or implementation plan merely because it is a discussion.
- Preserve important rationale, rejected alternatives, evidence and outstanding acceptance beneath the current entry point or at their existing authoritative owners. Carry essential consequences in the task even when links provide detail. Distinguish accepted from proposed, reported from verified, and completed from unsaved. Reconcile obsolete imperatives; do not append a session diary.

### 2. Continuation contract and discovery

Reuse approved `resume`, `search`, `read` operations (native or remote equivalents). If the current conversation or supplied task is sufficient, skip discovery. For a known thread, resolve exact locator first; otherwise scope to confirmed project(s), active index, and bounded search across aliases, titles, workstreams, dates and relevant task text. Prefer active/recent candidates for continuation but do not infer authority or identity from recency. A historical/reopened discussion may require closed tasks; an index miss is not absence.

Read the actual source at the configured ref, with Current and selective Required/Conditional references, expanding late/legacy restrictions and evidence when needed. Honor actual repository/ref, checkout and authority independently of context ref. Never silently substitute a different workspace, assume unpublished updates are visible, or follow historical commands without checking state.

Disambiguate using supplied context, goal, scope, aliases and current state; if materially different candidates remain, present a compact distinction and ask only the consequential question. A generic follow-up with no usable subject across projects is not grounds for arbitrary selection or corpus-wide search. Preserve exact path and ref/commit for cross-harness transfers when available; recheck current sources before dependent action. A pinned snapshot proves review context, not live authority.

Return or internally establish the smallest useful working set: current objective, reasoning/constraints, unresolved issues, next permitted action and required evidence. Continue when within request and authority; otherwise identify the exact missing approval, evidence or locator. Do not require a handoff prompt, new Sync, or native chat search for already sufficient saved context. No extra mandatory model invocation, index or retrieval protocol.

### 3. Cheap, human-triggered checkpoint

Use the approved capture path. The human may say “Sync,” “Quick sync” or “Sync task only”; the last restricts durable writes to the affected thread(s) and required navigation. Update material current state, decisions, next action, permissions, evidence and high-value links in place, with directly affected index entry only if changed or known stale. When the index write fails, preserve valid task update and report the mismatch; retry only missing work. A no-op is success. No automatic durable execution bookkeeping, mandatory new KB/docs records, history scan, session logs, or checkpoint on ordinary completion/compaction/pause. Maintain other owners only under an applicable explicit cue when independently useful. Preserve existing narrow exceptions and stricter local gates from the approved architecture; no new exceptions here.

### 4. Optional episodic recall, not another memory system

Distinguish working context (current chat/compaction), thread state (current durable work), episodic history (what was said or done in prior sessions), and accepted/reusable knowledge or procedures (their existing owners). These are conceptual roles, not new storage collections.

For normal continuation, prefer current context, then task and relevant authoritative references. If a material historical detail remains missing, or the human directly asks about a prior conversation, use an already available authorized native session search/read/resume capability when its scope and privacy are suitable. Prefer exact session/message reference, scoped queries and limited excerpts; expand only for consequential gaps. A native resume/fork that changes working context or creates a session is not required for a read-only lookup. Do not assume shell access, install a history tool, parse private harness databases, expand confidentiality scope, export or copy transcripts merely because technically possible.

During authorized Sync, optionally retain an accessible, safe session/message locator in ordinary Resume context as a conditional evidence pointer (harness/backend, verified ID/link, relevant topic and purpose when known). No mandatory locator, dedicated schema, session ID list, new search type, raw conversation copy or exhaustive source scan. Preserve necessary reasoning and permission consequences in their durable owner; ordinary continuation must work without the original chat. Do not rely on historical instructions or assistant recollection as current authorization; reconcile actual user decisions against current authorities and distinguish quotes from summaries. Never include secrets or restricted content in prompts, links, records or diagnostics. If history is unavailable, stale, deleted, ambiguous, truncated or outside scope, explain only the material fidelity gap and proceed with independent permitted work; do not fabricate recollection.

Strongest alternative is a dedicated searchable transcript store (better cross-harness access to uncaptured detail if acquisition succeeds). Reject for now: introduces capture/consent, isolation, retention, deduplication, migration, indexing and remote-access burdens; conflicts with human-controlled persistence unless separately authorized. Native-only continuity is insufficient for GitHub-only agents or changed harnesses. Task-only continuity is the YAGNI baseline and must remain adequate for ordinary work; native recall is optional enrichment, not a dependency. Reconsider only on repeated meaningful unrecoverable historical context despite useful checkpoints and available native mechanisms, with a separately approved scope, privacy and retention policy. No new adapter, database, background capture, exporter or ingestion pipeline in this workstream.

## Session Handoff contract

Session Handoff remains independently distributed and read-only, useful with or without Agent Builder. Retrieve and Sync remain the only Agent Builder skills. It prepares a human-readable briefing and a copy-ready transfer prompt; it does not launch the receiver or grant permission. Ordinary continuation from saved work needs no handoff.

### Activation and authority

| Human cue | Target behavior |
| --- | --- |
| Continue/resume/revisit known work | Retrieve as needed; do the requested already permitted work; no durable writes |
| Sync / Quick sync / Sync task only / explicitly save or update named context | Authorized maintenance within scope; no compulsory handoff |
| Hand off to the next agent / hand off to Astra / give me a next-agent prompt | Read-only Session Handoff; no automatic Sync, task/index edit, capture, publication or execution |
| Sync and hand off / explicitly save specified context then hand off | Complete authorized maintenance first; verify actual outcome and then brief |
| Let's stop here / ordinary pause | No implied save; brief only if requested |
| Explicitly close a task or save a checkpoint | Existing applicable maintenance contract and local gates; not an implied new execution grant |

Interpret natural language by intent rather than exact spelling. A clear separate save instruction can accompany a handoff; bare handoff or a pause does not supply it. Never ask a routine “brief only or save then brief?” question for bare handoff. When unsaved context materially affects continuity, provide the minimum safe context and disclose its unsaved state, optionally suggest Sync if useful, without blocking the requested brief or silently saving. Explicit read-only/no-write limits also exclude persistent retrieval cache/log writes; do not relax them through helper invocation. Ordinary Retrieve's approved runtime acceleration remains otherwise unchanged. Local stricter gates and publication boundaries prevail. If combined Sync partially fails, preserve verified independent results, disclose exact unsaved/unpublished context and produce a usable bounded prompt if possible; do not imply the receiver can access missing files. If missing context prevents safe action, receiver should stop only the dependent action.

### Assignment quality

Retain two aligned outputs: concise human next steps (actual state, who does what, blockers/required human action), and one copy-ready prompt beginning “This is a handoff prompt from the previous agent.” Prefer the saved task/revision and references over repeating the brief. The recipient should understand:

- Role and immediate objective (researcher, reviewer, planner, executor, etc.) with the exact accessible workspace/project/task and repo/ref or checkout; use a verified commit when useful and clarify latest-state checks.
- What is accepted versus provisional, actual outcome and next permitted action; what not to redo. Preserve key constraints, outstanding verification and scope boundaries.
- Bounded discretion: ordinary ambiguity, technical organization and routine design/implementation details within the authorized assignment belong to the receiver; raise genuinely consequential choices, blockers, changes to accepted direction or missing authority. Do not convert a review into implementation, a recommendation into approval, or a prior prompt into standing permission.
- Essential unsaved or inaccessible context and fidelity limitations if the durable brief is insufficient. Use minimum necessary safe detail; no secret/restricted data or unrelated history.

These are semantic quality requirements, not a fixed prompt template or mandatory repeated sections in addition to existing human briefing/prompt. If the task already states a fact, a pointer and essential consequence suffice. Avoid redundant explanation, compulsory Grilling, new skill calls or an artificial handoff on ordinary resume.

The Astra incident should be addressed through both activation alignment and clearer discretion; not through a hard-coded Astra-specific prompt or universal rule suppressing valid questions. Preserve independent review's ability to challenge material defects.

## Implementation sequence (only after explicit source authorization)

1. **Coordinate lean continuation and Sync with approved siblings.** Check actual delivery of retrieval steps 1–2 and capture's root checkpoint. Align Retrieve's preflight, task Current and resume behavior, and Sync's removal of automatic bookkeeping. Reuse their code/interfaces and tests; do not duplicate work. A prerequisite may be delivered in the same explicitly authorized source change. Preserve all operational, permission and legacy safeguards.
2. **Align handoff activation in one coherent change.** Update affected descriptions and rules in Sync, Tasks, Retrieve where necessary, Session Handoff and active callers/routing examples in workspace setup/migration, steward guidance, operating manual and existing tests/scenarios. Remove bare pause/handoff-as-save language, retain explicit maintenance + handoff ordering and intentional closeout/checkpoint semantics. Inspect actual current callers for other conflicting cues before claiming alignment. Do not rewrite historical docs, unrelated skills, manifests or local/consumer copies; installed packages remain self-contained and cannot depend on this steward task/framework. No added skill or distribution target.
3. **Refine current thread and handoff instructions at their owners.** Add only the missing discussion-frontier and optional history/provenance rules to the relevant retrieval/task authoring contracts, preferably reusing current text. Clarify independent Handoff's objective, discretion, next permitted action, unsaved-gap and failed-save behavior. The existing task/index structure and approved retrieval helpers must remain valid; no mandatory new field, parser, schema or session adapter. Any mechanical refinement belongs with the retrieval/tooling owners, not a competing interface.
4. **Verify changed source and representative cases.** Inspect actual diff, changed active cue alignment, relevant links and existing source contracts/tests; extend scenario 14 and applicable 18-series cases rather than create a separate harness. Cover standalone use and combined Sync, read-only, task-only, ordinary continuation and scope constraints. Use synthetic fixtures where authorized; no access to actual private history required for source verification. Report source delivery separately from installation/adoption.
5. **Separately authorized fresh-session validation.** Compare behavior with existing workspace workflow scenarios and distribution/adoption task, using representative accessible harnesses and anonymized/synthetic content. Verify native vs GitHub-only paths, incomplete history and actual installed discovery. No compulsory live experiments, new benchmark program, consumer migration or release in this brief. Record concrete failures and revise only demonstrated weaknesses under authorization.

## Representative acceptance cases

| Scenario | Expected outcome |
| --- | --- |
| Short natural-language resume of non-coding design discussion | Finds correct task, knows accepted choices and current unresolved question; continues without a handoff or implementation assumption |
| Exact saved implementation task; old body checklist contradicts Current | Reads applicable source/late constraints, verifies real target/evidence; reconciles before acting; no automatic writes |
| Similar titles in different projects or ambiguous “continue that” | Scope/aliases/context resolve when sufficient; otherwise one focused material question, no arbitrary choice or unrelated search |
| Closed thread revisited | Finds stable path by targeted search; distinguishes historical outcome from current request; no implicit reopening/write |
| Fresh GitHub-only agent without local history/helper or newer unpublished context | Uses Markdown/ref/index and actual sources; reports inaccessible/local-only state; no invented content or required adapter |
| Explicit historical wording query with authorized native history | Uses limited relevant session evidence, identifies source/fidelity and current applicability; no export or automatic persistence |
| Native history unavailable, restricted or conflicting | Saved thread remains sufficient for ordinary continuation; exact gap disclosed; no unauthorized search or historical grant revival |
| Sync task only; unrelated useful knowledge exists | Saves only relevant task and necessary navigation, no unrelated KB/docs/lesson changes; preserves important rationale/permissions |
| Task unchanged; index known stale or previous save failed | Repair only authorized missing navigation or state; no repeated captures; report partial outcome if blocked |
| Bare handoff / prompt-only / explicit pause without save | Handoff is read-only if requested; no task/KB/docs/index writes, no routine “save or brief?” interruption; pause alone does not imply briefing |
| Standalone Handoff without Agent Builder | Produces aligned next steps and prompt from available context, no dependency or invented durable locator |
| Explicit Sync and handoff (including failure or unpublished state) | Saves only authorized scope first, accurately briefs verified state and minimum safe unsaved gaps; no extra save or publication |
| Fresh independent reviewer | Understands role and decision owner, resolves routine ambiguities and challenges consequential issues appropriately, no reopening settled decisions or implementation without approval |
| Fresh executor from reviewed task | Identifies current authority, acceptance and next permitted action; handles routine choices without needless approval questions; stops at actual gates |
| Confidentiality and permissions | No transcript indexing, export, restricted content in prompt, secret exposure, transfer, worker launch, spending or unsupported authority |

Evaluate correct thread selection, sufficient context, correct next permitted action, unnecessary reads/skill loads, avoidable questions and accurate save/access reporting. Compare representative cases with current baseline, using approved bounded diagnostics where available; no claimed token/latency improvement without measurement, no raw queries or session bodies in logs. Static inspection and source tests cannot establish fresh-agent compliance.

## Research evidence and applicability

Public documentation checked during design finalization (2026-12-20):

- [Hermes Agent — Sessions](https://hermesagent.com/docs/user-guide/sessions): structured session/message storage in SQLite, FTS5 cross-session search, scoped recall and native continuation. Illustrates the value of recovering uncaptured historical detail, but also storage and access/retention boundaries. It is an example of an optional native mechanism, not authorization or evidence of availability on our harnesses.
- [OpenCode ACP](https://opencode.ai/docs/cli/acp/): session list/load/resume/fork mechanisms with different replay behavior and working-directory boundaries. [Codex CLI reference](https://learn.chatgpt.com/docs/cli/reference): native session resume/fork. These support same-harness continuation where accessible, not universal cross-harness access.
- [Anthropic — Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents): durable progress notes, repository history and verification support incremental work across context windows. Reuse the task as the continuation brief; do not import autonomous logging or initializer patterns outside existing permission contracts.
- Internal evidence: the reported Astra incident, current skill and scenario 14 conflict, established task model, earlier source redesign and approved retrieval/capture briefs linked above. No live cross-harness trials or controlled measurement in this design session.

## Review and completion boundaries

Astra may refine details, catch contradictions, tighten contracts and acceptance criteria, and finalize the task/framework/index within the approved scope. Preserve the explicit read-only bare handoff policy, two Agent Builder skills, independent Session Handoff, manual persistence, existing storage/retrieval and capture decisions. If a materially different architecture, authority change, private history access or production experiment appears warranted, present the specific evidence and human decision needed rather than silently adopting it. Do not repeat already accepted research without a material discriminator.

Implementation completion requires scoped source changes and verification, not just this brief or review. Record source delivery, actual installation/adoption and behavioral acceptance separately. Keep the task Active until applicable required work is verified or explicitly waived. Routine implementation details remain executor-owned within separately authorized scope.
