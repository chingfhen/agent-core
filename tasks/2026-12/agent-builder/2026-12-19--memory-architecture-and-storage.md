# Task: Implement the Agent Builder workspace and memory framework

**File:** `tasks/2026-12/agent-builder/2026-12-19--memory-architecture-and-storage.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-19
**Priority:** Next
**Status:** Active

## Current

**Goal:** Make it inexpensive to resume work, share knowledge across related projects and develop reusable capabilities over years. The human should be able to work from one workspace without administering the agent, indexes or skill installations.

**Current State:** Independent review complete. The human approved the refined architecture on 2026-12-19 and requested this detailed implementation brief and the [first framework draft](../../../docs/agent-builder-design.md). The integrated design is implementation-ready. No production changes, installation, indexing, migration, performance trial or runtime adoption performed under this task.

**Chosen Direction:** Exactly two Agent Builder skills: Retrieve and human-triggered Sync. Keep `AGENTS.md` repository pointers, `projects/<project>/{tasks,docs}/` even for one project, unified thread semantics in `tasks/`, shared knowledge and Operations, workspace-local managed skills and selective human decisions. Adopt the approved retrieval design intact.

**Next Action:** For the next planning session, use the framework and the human-selected sibling task; capture/Sync efficiency is the suggested next refinement. Integrate accepted changes into the same document on an explicit maintenance cue. For implementation, obtain explicit source authorization and start with [high-performance retrieval](2026-12-11--mature-workspace-feedback.md), currently **Now**. Reuse its results here. Do not repeat the architecture review or wait for every sibling exploration to finish.

**Permission Boundary:** Design, this task and its index entry, and the first framework draft were authorized. Read-only orientation is permitted. This is **not** authorization to implement, edit production skills or tooling, change workspace guidance, initialize resources, index private material, run experiments, install, migrate, launch workers, spend, transfer, commit, push or deploy. Later maintenance and implementation require their own applicable cues. Current production contracts, local steward rules and stricter employer/workspace controls remain binding.

**Blockers:** No unresolved framework decision prevents a scoped start. Source authorization is outstanding. Live acceptance depends on separate authorization, target harnesses, approved storage and access.

## Resume context

### Required before implementation

- [Agent Builder framework](../../../docs/agent-builder-design.md) — single design authority. Start with “Current architecture” and the sections affected by the requested change. The intended design is ahead of production.
- [Approved retrieval implementation brief](2026-12-11--mature-workspace-feedback.md) — owns lean execution, continuation extraction, search, read, indexing, diagnostics and comparison cases. Check its actual progress before assigning work here.
- [Steward rules](../../../AGENTS.md), [workspace configuration](../../../docs/workspace-configuration.md), [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md) and [Sync](../../../skills/agent-builder-sync/SKILL.md) — current ownership, loading, execution and write gates. Until changed, use the current [Tasks procedure](../../../skills/agent-builder-sync/references/tasks.md) for saved-task execution.

### Conditional

- Routing or migration: [workspace](../../../skills/agent-builder-sync/references/workspace.md), [migration](../../../skills/agent-builder-sync/references/migration.md) and [distribution](../../../docs/consumer-repo-enrollment.md). Preserve independent owners, previous locators and legacy local retirement boundaries.
- Continuation or authoring: [Tasks](../../../skills/agent-builder-sync/references/tasks.md), [Session Handoff](../../../skills/session-handoff/SKILL.md), [Docs](../../../skills/agent-builder-sync/references/docs.md), [KB](../../../skills/agent-builder-sync/references/knowledge-base.md) and applicable backend sections. Use only the owners involved.
- Human decisions, learning or skills: [Grilling](../../../skills/grilling/SKILL.md), [skill design guide](../../../docs/skill-design-guide.md), [Behaviors](../../../skills/agent-builder-sync/references/behaviors.md), [Lessons](../../../skills/agent-builder-sync/references/lessons.md), [Scripts](../../../skills/agent-builder-sync/references/scripts.md), [Python](../../../skills/agent-builder-sync/references/python.md). Recheck [Agent Skills](https://agentskills.io/specification), [OpenCode](https://opencode.ai/docs/skills/) and [Codex](https://developers.openai.com/codex/skills/) at relevant versions before relying on native behavior.
- Operational knowledge, authority or access: [System Operations](../../../skills/system-operations/SKILL.md), [Operations](../../../skills/agent-builder-sync/references/operations.md), applicable [legacy Environment](../../../skills/agent-builder-sync/references/environment.md) and the actual permission owner. Preserve both direct and human-assisted execution.
- Verification: [workspace scenarios](../../../tests/workspace-workflow-scenarios.md), [source contracts](../../../tests/test_workspace_contracts.py), [retirement checks](../../../tests/test_agent_builder_retirement.py) and the affected feature's tests. Static assertions do not establish fresh-session behavior.

## Deliverables and division of work

1. **Framework design — first draft delivered.** Maintain [the existing design page](../../../docs/agent-builder-design.md) as the one integrated contract. It distinguishes current source from approved target behavior. Update the relevant sections in future authorized design sessions, preserving rationale and remaining verification limits. Do not create a parallel framework page or require installed agents to read steward docs.
2. **Coordinated source behavior — pending authorization.** Deliver portable skill guidance, affected specialized references, setup fragments, callers, relevant documentation and checks together. Use the retrieval task for its implementation, not a second tool chain. Keep ordinary execution, targeted Sync and optional capability development independently usable.
3. **Evidence — pending separate scope.** Demonstrate correct continuation, bounded routine cost, permission handling, operational parity and capability reuse. Report source coverage, installed copies, discovery, actual use and unresolved gaps separately.

| Workstream | What it owns or can refine | Framework boundary |
| --- | --- | --- |
| [Retrieval](2026-12-11--mature-workspace-feedback.md) | Approved execution and lookup implementation; baseline comparisons | First delivery. Reuse the same brief, parser, scope checks, refresh and validation mechanics. |
| [Capture](2026-12-19--memory-capture-and-consolidation.md) | Cheap checkpoints, selective authoring, selected-source ingestion, safe batch updates | Keep general Sync human-triggered and bounded; autonomous background capture is outside scope. |
| [Continuity](2026-12-19--thread-continuity-and-episodic-memory.md) | Natural resumption, discussion examples, minimal checkpoints and useful evidence | One task store, stable paths and statuses. No dependency on native chat history. |
| [Learning](2026-12-19--cumulative-learning-and-capability-development.md) | Identify missed opportunities, choose interventions, validate reuse and interference | Improve the point of use. A lesson need not become a skill or even a new record. |
| [Tooling](2026-12-10--capability-oriented-agent-builder.md) | Portable delivery and useful deterministic write assistance | Preserve the approved read operations and plain Markdown fallback. No mandatory runtime, service or second registry. |

These links coordinate independent tasks, not new approvals. When planning a sibling, inherit the settled boundaries and investigate its open details. If new evidence materially contradicts a decision, present the consequence and choices before changing the framework. Keep exploratory alternatives in the owning task; incorporate accepted design changes here by reference rather than copying plans between tasks.

## Implementation sequence after authorization

### 1. Establish the lean continuation path

Follow the retrieval brief's first two steps. Align skill descriptions, current callers, task guidance, setup examples, local instructions within scope and regression expectations. Remove the full Sync + Tasks execution requirement **and** the automatic execution-bookkeeping allowance together. Preserve the next-action preflight, required evidence, real repo/ref and working state, legacy gates, blockers, verification and stop conditions. Ordinary work may finish with an unsaved chat summary. A handoff prompt alone remains read-only.

Use the existing project `tasks/` tree and unfinished index. Treat “thread”, “task”, “continue our discussion” and similar cues as routes to the same subject. No migration or new type/status field. A thread can be a question without a delivery plan. Split only for independent continuation, acceptance or authority. Preserve file paths, creation dates, meaningful decisions, failed approaches and verification. Reconcile stale imperatives rather than appending a contradictory checkpoint.

Maintain **Current** followed by **Resume context** with action-specific Required and Conditional pointers. For example, a model and permission source may be required before a connectivity check; a diagnostic skill may only be relevant if that check fails. Curate references on authorized Sync, not during reading. Avoid a compulsory link inventory. Keep the compact task and KB navigation useful without helpers. Missing or ambiguous required evidence blocks only the dependent action.

### 2. Deliver retrieval once and verify project routing

Use the approved `resume`, `search`, `read` operations, native/GitHub equivalents, then disposable scoped FTS5 as specified in the retrieval task. No additional inference inside tools. Exact reads bypass broad discovery and cache refresh. Compare native, helpers without persistent indexing and helpers with FTS5. The retrieval task owns consistency trade-offs, performance targets and diagnostics.

Exercise routing throughout, including the no-helper path:

- Always use `projects/<project>/tasks/` and `projects/<project>/docs/` for new conventional workspaces, even the first project. Keep existing flat, custom and legacy locations authoritative. A second project adds a peer, never a relocation. Retain one workspace-wide KB and applicable shared resources, not automatic per-project copies.
- Keep verified project aliases, task/index and doc pointers, repository identities, roles and actual durable checkout locations in the owned `AGENTS.md` block. Keep before-action, operational and Python constraints visible. Respect external paths, multiple worktrees, independent instructions and separate context/application Git roots. Never assume a found file was automatically loaded.
- During authorized registration, use a clear request as confirmation of its stated scope. Verify identity, reuse compatible existing resources, select conventional child paths, obtain any missing initialization authority once and update only affected pointers. Verify saved targets and routes. Avoid empty collections, unrelated discovery, a second registry or repeated naming prompts.
- Resolve a shared checkout from the request, task and associations. If still ambiguous and the choice changes the work, offer selectable projects before the dependent action. Do not search every project's tasks by default. Keep a project's unfinished work scoped there; share applicable knowledge with qualifications. Support projects with no code repository.

### 3. Make ordinary Sync inexpensive and decisions selective

Refactor the root into a short coordination contract with a sufficient routine checkpoint path. Reconcile references and local instructions so they do not force the old full procedure back onto that path. Keep substantive planning, complex closure, workspace setup/recovery, backend handling and specialist authoring available on demand. Preserve Quick/Normal semantics, Brief/Standard/Detailed authoring, explicit opt-ins and stricter local task-write gates.

1. Resolve the authorized outcome and reuse session evidence. Select the smallest useful change: continuity, knowledge, capability, a justified combination or no-op. No mandatory three-way review, historical deduplication, live probes or reflection report.
2. Inspect only affected sources. For a checkpoint, change Current and relevant references, reconcile conflicting body text and update the navigation entry only when necessary. Keep detailed evidence intact. For closure verify required outcomes, remove only the completed index entry and retain the file. Preserve paused/re-entry, cancellation, supersession and reopening semantics.
3. Save supporting material before replacing detail with pointers. Guard against concurrent local changes and remote revision conflicts. Verify changed content, necessary authority, links and navigation. Preserve successful writes on partial failure; retry missing steps without duplicate files or entries. Never describe local-only success as publication.
4. Use deterministic helpers only where they eliminate mechanical work (path/metadata handling, scoped link checks, navigation edits, guarded batching). Retain equivalent manual Markdown operation. Do not automate semantic admission, permission decisions or broad reconciliation.

**Decision policy for both skills:** embed the relevant selectable-question behavior without requiring Grilling on every invocation. Resolve discoverable facts first. Within existing authority, proceed autonomously with ordinary organization, small repairs and bounded capability improvements. When a genuinely useful option materially increases effort, cost or scope, explain the trade-off, recommend a route and present concrete choices at that point. Use native selectable questions where available, with free-form input or plain text fallback. Example: save the proven procedure now / invest in a tested helper / defer. Do not interrupt for every learning, file or skill. Reuse settled answers and continue independent work.

Human authorization remains distinct: require it for unapproved project/resource scope, consequential policy changes, destructive consolidation, installation, publication, spending or external effects. Never preselect or infer a grant. A decision about effort does not silently confer other permissions.

### 4. Add managed workspace capability stewardship

Add a selectively loaded managed-skill procedure to Sync, aligned with Lessons and Scripts. Keep Agent Builder at two published skills. Do not route workspace packages through Agent Core's personal manifest, global ownership state, deprecated `apply` or `retire-local`.

- **Admission:** use current evidence of meaningful friction or success. Check for a relevant existing capability first. Fix discovery when the right procedure was missed. Prefer a fact, command, procedure, check or script if sufficient. Author a skill when an independently recognizable future request needs workspace-specific judgment and likely benefit justifies its recurring context and upkeep. One consequential example can suffice. No quota, post-session audit or routine skill creation outside human-triggered Sync.
- **Scope and ownership:** establish the approved managed location and intended launch point at setup. Prefer workspace-root `.agents/skills/<distinct-name>/SKILL.md` where supported. Keep one editable package; align portable directory/name, use concise descriptions and explicit applicability. Confirm ownership from agreed scope and evidence; lightweight metadata can distinguish managed entries but must not claim an existing one. Identify name/path collisions, wrong native source, unsafe parents, independent owners or legacy ownership before mutation. Choose a noncolliding name for new work; preserve ambiguous or edited content. No automatic adoption, global change, checkout projection or deletion.
- **Authoring:** keep the entry short; move detail into selective references. Link shared Operations facts and independent utilities at their owners. Bundle only tightly coupled helpers. Respect verified Python environments and no-fallback rules. Preserve existing callers on updates and consolidation. Review effects before running unfamiliar code. Validate touched package structure, scope, references and safe fixtures within authority. A successful fixture does not authorize live work.
- **Discovery:** native discovery at the designated workspace entry is the target. Verify actual loaded identity and content, selection for a relevant request and non-selection for a similar unrelated request. From nested/external checkouts, use verified native support when present; otherwise use an approved pointer and direct reads when permitted. GitHub-only readers use published source at the configured ref. Do not bypass a denial, assume ancestor discovery, change harness settings or promise suggestions everywhere.
- **Upkeep:** improve directly relevant managed skills during authorized Sync; protect independent content, known consumers and previous usable methods. Require applicable authority for removal, relocation or destructive consolidation. Avoid large advertised lists. Ask at substantial investment decisions, not for routine naming and filing.

### 5. Simplify storage without weakening authority or System Operations

Change new defaults and reconcile affected guidance fragments, natural-language cues, cross-skill callers and migration guidance together. Preserve current confirmed resources until a separately approved transition. Do not bulk move existing files.

- **Behaviors:** keep explicit preferences and conventions at the appropriate portable owner, task or native preference surface according to scope. Do not assume harness preferences travel. Keep essential constraints inline. For grants prefer an existing authoritative human source, otherwise an approved narrow `permissions.md` with a reliable `AGENTS.md` route. Preserve exact applicability, provenance, exclusions, expiry and revocation. No cached grant, task link or past success substitutes for current authority.
- **Revocation:** reconcile Sync, Behaviors, Operations and System Operations together. An unambiguous withdrawal of an existing standing grant immediately stops use and counts as targeted human maintenance of that owner only. Verify the change where permitted. If blocked, report the unsaved risk immediately; if local only, flag remote visibility. Never silently publish or invent another authority. New standing grants still require explicit durable intent and applicable Sync/permission maintenance. Once/session grants never become standing. A temporary stop or review-only discussion is not a durable withdrawal.
- **Lessons:** preserve the ability to learn autonomously during Sync. Diagnose discovery versus procedure versus tooling failure; improve the point of use. Retain useful general topics when justified and compatible existing collections. No default new Lessons collection, generic reminder accumulation or permission expansion.
- **Operations:** retain shared `operations/` and applicable legacy Environment owners. Keep current models and verified non-secret commands with host, shell, tools, network origin, account/role, prerequisites, outcomes, limitations and recovery. Link authority, do not duplicate grants. Preserve access setup/check/repair boundaries and actual capability checks. System Operations must still work independently without mandatory Sync, new live diagnostics solely to save findings, or durable writes merely to operate.
- **Other resources:** preserve KB managed/retired artifacts, selected-source capture, archive fidelity, scripts, Python recipes and opt-in Todo. Keep tracking, retention and publication separate. Exclude raw originals by default, generated state, independent repos and sensitive runtime data from context Git. Existing scoped exceptions stand.

### 6. Verify and adopt in separately authorized stages

Use small representative cases alongside each change. Prefer synthetic fixtures and existing scenario checks; reserve live trials for approved targets. Distinguish source review, installation, native loading, actual choice, successful use and measured benefit. Capture evidence only on an authorized maintenance cue.

| Case | Acceptance |
| --- | --- |
| One project grows to two | Add a peer with its own tasks/docs; retain the first project's paths, one KB, multiple repos per project and one shared repo. No application edits. Also resolve an external worktree and a non-code project. |
| Shared checkout | Clear task selects the right project without prompting. Material ambiguity offers choices; selecting a project grants no repo mutation authority. |
| Fresh continuation | A recent discussion is found over a stale candidate; an older binding source still governs. Required/Conditional links lead to the right sections, no recursive crawl. Broken, inaccessible or escaping required references stop only dependent work. |
| Authorized work and cheapest Sync | No mandatory full maintenance load or automatic durable checkpoint during execution. Explicit checkpoint changes only necessary content and navigation. Unchanged work can be a no-op. Task-only scope does not create a skill. |
| Human effort decision | A small in-scope improvement proceeds without administration. Substantial optional automation offers a clear choice before investment; declining still permits independent requested work. Verify a harness without native choices. |
| Managed skill | Correct workspace source selected in a fresh session; unrelated request skips it. Colliding global/team/legacy content is preserved. Nested launch and GitHub-only access use allowed fallback or disclose missing access. |
| AWS / remote IDE | Identify actual shell, origin, account and authority. Run directly if capable; otherwise give one compatible copy-ready step or batch with location, purpose, effects and safe output. Interpret the reply without reinvocation. Management-plane success alone is insufficient. Never ask the human to bypass denial. |
| Standing permission changes | Preserve scope through an authorized routing change. Revoke without general Sync; verify saved withdrawal, blocked-write and unpublished cases. A fresh reader using the updated owner cannot reuse the old grant. |
| Local, remote and recovery | Observe uncommitted edits, protect concurrent updates, detect unpublished differences and verify the configured ref. Simulate failed navigation after a successful source write; retry without duplication. No-write produces no persistent cache/logs. |

Compare end-to-end time to correct action, calls, tokens or output bytes where observable, irrelevant context, incorrect authority and avoidable human interruptions. Include routine Sync as well as retrieval. Separate cold/warm and local/remote results. Use the retrieval brief's provisional budgets, not hard cutoffs or claimed gains. No standalone benchmark project.

**Completion:** verify requested source slices and directly affected callers/navigation, then report remaining adoption and acceptance obligations. Keep incomplete required outcomes open until verified or explicitly waived. Stop on material scope, trust, confidentiality, ownership or authority conflict. Preserve independent safe work and identify the smallest next permitted step. Routine module boundaries, helper spelling and fixture design are executor decisions.

## Evidence and limits

Review baseline: `main` at `b2c27e9`, including architecture handoff `16e3548` and retrieval revision `d027615`. Current Sync and Tasks totaled 2,785 + 2,189 words before task content. These are source counts, not token or latency measurements. Current Tasks already supports discussions; the workspace contract already supports many projects and shared checkouts. This is why the design retains the existing paths and semantics rather than introducing another collection.

The human values paced System Operations assistance and workspace-wide knowledge reuse. Earlier anonymized feedback (~62 KB standing guidance, ~43 KB inline lessons, truncation and a missed lesson) motivates selective access; it does not establish causation. OpenCode documents ancestor discovery and ID precedence; Codex documents repository-root limits, duplicate names and version-dependent metadata budgets. These differences motivate workspace-first discovery and compact skills. Actual cross-harness discovery, token savings and capability reuse are unverified. The [review input at 16e3548](https://github.com/chingfhen/agent-core/blob/16e35488d8c4e354bdde51f0dd8a3c262aa3c849/tasks/2026-12/agent-builder/2026-12-19--memory-architecture-and-storage.md) preserves earlier exploration and alternatives, not current instructions.
