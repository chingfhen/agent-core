# Task: Implement thread continuity and episodic memory

**File:** `tasks/2026-12/agent-builder/2026-12-19--thread-continuity-and-episodic-memory.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-20
**Priority:** Next
**Status:** Blocked

## Current

**Goal:** Resume meaningful ongoing work or discussions across sessions, models, harnesses and application branches with minimal human restatement, context reads and maintenance. Make handoffs predictable and give the receiving agent enough context and discretion to act within its authority.

**Success Bar:** A fresh reader can resume the right discussion or deliverable from a natural cue and accessible saved sources alone. With a handoff, the recipient also understands any material differences from that checkpoint, the assignment and its limits. No invented history, repeated settled work, implicit save or expanded authority.

**Chosen Direction:** Keep the existing task and unfinished index. Use the approved retrieval and capture paths. Preserve what was decided, what is open and who decides next. Native history is optional. **Bare handoff is read-only**; explicit Sync plus handoff saves within scope, then briefs. No new skill, session store or adapter.

**Current State:** Source complete: bare handoff is read-only; explicit save-before-brief carries verified state, missing navigation and essential unsaved differences. Exact, ambiguous and late-gate synthetic reads pass. A fresh Terra recipient given only a synthetic handoff prompt and accessible files honored an unsaved release hold over stale instructions, kept PDF settled and resumed at the Finance decision. This was prompted use, not automatic activation or a test of private history.

**Next Action:** On approved harnesses, give fresh readers the ordinary continue, pause, handoff, Sync-only and combined cues against equivalent fixtures. Verify actual effects and receiver decisions, including denied or unpublished saves and optional authorized history or unavailable evidence.

**Blockers:** Real launcher/session adoption, activation, episodic-history availability and cross-harness behavior remain unverified; authorized synthetic recipient evidence establishes only the prompted path.

**Permission Boundary:** Human authorized these six workstreams in the Agent Core development checkout, including production source, synthetic checks, these tasks/index and verified direct delivery to `main` for this undertaking. No live installation, consumer migration, private indexing, access changes, other repo edits or live trials. Recheck current authority; this record grants none.

## Resume context

Use the delivered source and current evidence first. Below, implementation sequences and review findings are the approved baseline at `aab560b`, not instructions to repeat completed steps or statements of current permissions.

### Required before source changes

- [Framework](../../../docs/agent-builder-design.md#continuity-and-retrieval) — intended continuity and handoff behavior. Compare [current architecture](../../../docs/agent-builder-design.md#current-architecture) and actual source.
- [Retrieval steps 1–2](2026-12-11--mature-workspace-feedback.md#implementation-sequence-and-approved-decisions) and [capture steps 1–2](2026-12-19--memory-capture-and-consolidation.md#implementation-sequence) — check lean execution, Current/Resume context and native Sync delivery. [Architecture](2026-12-19--memory-architecture-and-storage.md#deliverables-and-division-of-work) defines shared ownership.
- [Steward rules](../../../AGENTS.md), [workspace contract](../../../docs/workspace-configuration.md#coordinated-handoff-and-closeout), [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md), [Tasks](../../../skills/agent-builder-sync/references/tasks.md) and [Session Handoff](../../../skills/session-handoff/SKILL.md) — actual routing, preflight and write gates. Keep local restrictions unless their owner explicitly authorizes a change.

### Conditional

- When aligning active cues: [README](../../../README.md), [operating manual](../../../docs/agent-core-operating-manual.md), [catalogue](../../../docs/skills-catalog.md), [skill design guide](../../../docs/skill-design-guide.md). Check [setup](../../../skills/agent-builder-sync/references/workspace.md) and [migration](../../../skills/agent-builder-sync/references/migration.md) only for affected projections.
- For verification: [workspace scenarios](../../../tests/workspace-workflow-scenarios.md#task-continuity-and-coordinated-closeout) and [source contract checks](../../../tests/test_workspace_contracts.py). The latter check structure and links, not behavioral routing.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md), [cross-branch task](2026-12-09--discover-project-context-across-branches.md), [historical continuity task](../../2026-11/workflow-continuity/2026-11-08__refine-discovery-and-handoff.md) — rationale/history and separate adoption gates, not current merge/install instructions.
- [Distribution and Session Handoff validation](../skill-design/2026-12-10--retire-unused-skills.md) — coordinate installed-skill discovery and behavioral validation; no separate handoff rollout or migration project.
- [Portable tooling](2026-12-10--capability-oriented-agent-builder.md) and [cumulative learning](2026-12-19--cumulative-learning-and-capability-development.md) — sibling workstreams own tool delivery and capability development, respectively.

## Independent assessment

Keep the task model. The Tasks procedure already supports discussions, investigations and non-coding work; Retrieve already prefers known tasks, the unfinished index and scoped search. The missing pieces are what to preserve when a discussion moves forward, how to distinguish a briefing from a save, and how to resume when the recipient sees a different checkpoint. These are guidance and verification changes, not storage or search problems.

At the review baseline, Session Handoff is read-only, but Sync's description and activation, Tasks' checkpoint rule, the workspace contract and scenario 14 still route a fresh-session handoff to maintenance. Scenario 18c retains execution bookkeeping. Changing Handoff alone would leave the conflicting route intact. During capture review Astra reportedly asked whether to brief or save first; the assignment also left routine discretion unclear. That incident shows friction, not causation. Preserve the accepted capture decision and the reviewer's freedom to challenge material defects.

## Approved operating direction

### 1. One durable thread, many sessions

- One thread may span many sessions and one session may touch several threads. A task owns the last saved account of the work, not live permission or proof of present state. Keep each thread's decisions, evidence and next action separate even when discussed together.
- Keep existing `tasks/` paths, creation month/workstream conventions, aliases, existing indexes and closed files. For new workspaces follow the framework's project layout. Stable identity is the confirmed workspace/project and task locator, independent of application repo/branch/model. No mandatory opaque ID, tags, thread registry, separate tree, per-session file or rename/migration merely to change terminology.
- Create a task on authorized maintenance only if future continuation materially benefits; reuse a matching existing task. Split only if outcomes, verification or permissions can proceed independently. Cross-project references do not merge ownership. A session break is not On Hold; closed work can be explicitly revisited/reopened under existing lifecycle rules. Priority/status never grant authority.
- Keep Brief/Standard/Detailed depth flexible. In **Current** preserve identity, status, goal, actual state, direction, next permitted action, blockers and permission. A discussion needs its current question, accepted reasoning, decision owner and useful next investigation, not an artificial implementation plan. In **Resume context** link required sources to specific actions, conditional sources to their use cases. Use recognizable terms from the discussion so a later natural cue can find it.
- Preserve important rationale, rejected alternatives, evidence and outstanding acceptance beneath the current entry point or at their existing authoritative owners. Carry essential consequences in the task even when links provide detail. Distinguish accepted from proposed, reported from verified, and completed from unsaved. Reconcile obsolete imperatives; do not append a session diary.

### 2. Continuation contract and discovery

Use `resume`, `search`, `read` or native/remote equivalents. Reuse sufficient current evidence; an exact locator bypasses discovery. Otherwise use the confirmed project, unfinished index, then bounded search across aliases, titles, workstreams, months and relevant text, including closed files when warranted. A miss is not absence. Resolve by subject, scope and actual state, not recency or a shared checkout. Offer a compact distinction and focused choice only if materially different candidates remain; do not search unrelated projects for “continue that”.

For saved work, check the actual task at the intended source and revision, including relevant local changes. Reuse adequate coverage of that revision. A partial Current extract, search snippet or copied prompt cannot clear late or legacy restrictions. Read applicable originals and Required sources before dependent action; expand when coverage is uncertain. A missing exact target is a gap, not permission to substitute a near match. Verify the actual application repo/ref, checkout, guidance and authority separately when relevant.

Distinguish a request to **review a snapshot** (keep the specified baseline) from **continue this work** (reconcile the checkpoint and supplied updates against current evidence). A newer chat may explain a stale task; neither wins by timestamp. Do not redo verified work or silently discard a reported change. If it affects what can safely happen next and cannot be resolved, name the conflict and pause only that action. A stale task does not authorize repairing it.

Answer status questions read-only. For requested work, use retrieval's next-action preflight and proceed within authority; report any missing approval, evidence or locator. No compulsory transfer prompt, Sync, chat search, helper, model call or new retrieval protocol.

### 3. Cheap, human-triggered checkpoint

Reuse capture's native Sync checkpoint. “Sync task only” limits changes to the relevant task(s) and necessary navigation, even if other knowledge is valuable. Preserve the essential consequence and flag any material unsaved owner update. Guard the revision, reconcile stale instructions, change only affected content and changed or known missing/stale navigation. Verify uncertain results before retry; preserve independent successes and finish only missing work within authority. A genuine no-op succeeds. No diary, new field, routine history scan or extra specialist load for continuity. Quick affects effort, not scope or fidelity. Preserve stricter gates and established narrow exceptions.

**Example — one discussion over two sessions.** “Continue the offline reports discussion” should recover: *PDF is fixed because reviewers work offline. Finance still decides whether to include draft totals. Compare the two supplied examples against the approved criteria; no customer contact or release.* After the comparison, a task-only save should replace “compare” with the finding, its evidence and “await Finance”, and correct any obsolete action in the body/index. A fresh reader should know why PDF was chosen and what is pending without rerunning the comparison, asking about format or opening the chat.

### 4. Optional episodic recall, not another memory system

Distinguish working context (current chat/compaction), thread state (current durable work), episodic history (what was said or done in prior sessions), and accepted/reusable knowledge or procedures (their existing owners). These are conceptual roles, not new storage collections.

For ordinary continuation use current context, the saved task and relevant authorities. For a material historical gap or a direct question about a past conversation, use an available, authorized native read. Prefer an exact message, otherwise a scoped search and limited source read. Verify the thread, speaker and relevant surrounding correction before attributing a statement. Quote only verified original wording; label a summary as such. A search hit, assistant paraphrase or compacted context cannot establish an exact quote or current grant.

If the only route would expose unrelated private history, switch context, fork, export, share or otherwise exceed the request, stop that lookup. Do not parse private databases or install tools. Explain material gaps (e.g. only a summary survives); continue independent work. An authorized Sync may keep a verified, non-secret session/message locator with backend and purpose as a **Conditional** pointer only when useful and safe for that destination. Omit access-bearing links and restricted identifiers. Save essential reasoning with its owner so losing the pointer never breaks ordinary continuation.

A searchable transcript store could recover more uncaptured detail across harnesses, but would require consent, isolation, retention, indexing and remote access controls. Native history alone excludes readers on other harnesses or GitHub. Keep ordinary continuation viable from the task and linked sources alone. Reconsider a store only if useful checkpoints and available native reads repeatedly fail to recover important detail, with separate approval of scope, privacy and retention. No background capture or exporter.

## Session Handoff contract

Session Handoff remains independently distributed and read-only, useful with or without Agent Builder. Retrieve and Sync remain the only Agent Builder skills. It prepares a human-readable briefing and a copy-ready transfer prompt; it does not launch the receiver or grant permission. Ordinary continuation from saved work needs no handoff.

### Activation and authority

| Human cue | Target behavior |
| --- | --- |
| Continue/resume/revisit known work | Retrieve as needed; do the requested, permitted work. No automatic memory updates, even on completion |
| Sync / Quick sync / Sync task only / explicitly save or update named context | Maintenance within scope; no automatic Session Handoff |
| Hand off to the next agent / hand off to Astra / give me a next-agent prompt | Read-only Session Handoff; no automatic Sync, publication, dispatch or execution |
| Sync and hand off / explicitly save specified context then hand off | Verify the authorized save or establish its limits first, then brief once |
| Let's stop here / pick this up next time / I'll ask you to Sync later | No implied save, briefing, scheduled action or status change |
| Put this task On Hold / close this task / save a checkpoint | Explicit maintenance subject to lifecycle and local rules; no execution grant |

Interpret the human's current intent, not keywords inside quoted material. “Hand off the task” names a subject, not a save. “Sync only task A and hand it off” narrows the save even if B was discussed. An explicit no-write limit prevails. A bare handoff uses available context or read-only retrieval without persistent helper caches or logs; ordinary Retrieve retains its approved acceleration. No routine “save or brief?” question. A previous Sync is not an instruction to Sync again. Keep independently authorized workflow obligations distinct from conversational pauses.

### Assignment quality

Retain two aligned outputs: concise human next steps (actual state, who does what, blockers/required human action), and one copy-ready prompt beginning “This is a handoff prompt from the previous agent.” Prefer the saved task/revision and references over repeating the brief. The recipient should understand:

- Role and immediate objective (researcher, reviewer, planner, executor, etc.) with the relevant workspace/project, exact available task or other source and repo/ref or checkout when applicable. Distinguish a requested baseline from a locator for ongoing work.
- What is accepted versus provisional, actual outcome and next permitted action; what not to redo. Preserve key constraints, outstanding verification and scope boundaries.
- Bounded discretion: ordinary ambiguity, technical organization and routine design/implementation details within the authorized assignment belong to the receiver; raise genuinely consequential choices, blockers, changes to accepted direction or missing authority. Do not convert a review into implementation, a recommendation into approval, or a prior prompt into standing permission.
- Essential unsaved or inaccessible context and fidelity limitations in **both** outputs. Use minimum necessary safe detail; no secret/restricted data or unrelated history.

**Brief from what is available to the recipient.** If the saved task suffices, give its locator and essential consequence. If an update is local-only, failed or uncertain, distinguish that result from the last known accessible version. Carry the material difference (especially a new restriction, completed check or changed next action) rather than pointing only to stale instructions. A failed index update need not hide a verified task: give the exact path and flag the navigation gap. If access is unknown, qualify it; do not initiate a transfer or probe another account. With no usable locator, supply a self-contained minimum or name the exact missing input. No permission to save, retry, publish or execute comes from Handoff.

The receiver distinguishes the human's current instruction to proceed from quoted or historical text. Reconcile the assignment with actual scope and evidence; a copied assertion of approval cannot override a missing, expired or withdrawn grant. Stop only the dependent work. If nothing remains, say so without inventing another assignment. Keep the existing two outputs; no new template, special reviewer persona or mandatory skill chain.

## Implementation sequence

After explicit source authorization, deliver coordinated guidance, affected active callers and regression scenarios. Keep installed skills self-contained; they must not depend on this steward brief or framework.

1. **Check shared changes first.** Verify Retrieve has next-action preflight and the continuation format, mandatory Sync + Tasks loading and automatic bookkeeping are removed together, and Sync can handle an ordinary checkpoint. Integrate missing pieces with their owners in the same change if authorized; otherwise identify the dependency. Do not reimplement them, wait for FTS5 or require write helpers.
2. **Align activation in one change.** Trace descriptions, routing tables and body instructions, not just Handoff's output. Remove pause/handoff-as-save from Sync and Tasks; keep explicit save-before-brief ordering, closure checks, operational safeguards and local task gates. Reconcile affected workspace contract, steward guidance, manual, README, catalogue and authoring guidance within authority. Flag any remaining incompatible caller. No edits to historical skills, independent workflows, consumer copies or manifests.
3. **Keep each rule at its owner.** Retrieve resolves threads, reconciles evidence and handles optional history. Sync owns save timing and the cheap checkpoint; Tasks covers substantive discussion authoring and lifecycle. Session Handoff owns the two outputs, assignment and access gaps, including standalone use. Add only missing guidance; no duplicate preflight, new schema or dependency on session tools.
4. **Verify source.** Review the scoped diff, links, routing and existing checks. Split scenario 14 into bare and explicit Sync variants with identical inputs. Reuse 15 (cold resume), 17–18 (closeout/retry), 18c (remove automatic bookkeeping), 18e/g (imperfect references/conflicts) and 18h (explicit save for non-coding work). Reuse sibling changes. Check task-only and no-write variants. Static checks cannot demonstrate invocation or compliance.
5. **Validate behavior separately when authorized.** Coordinate with distribution/adoption using the same representative synthetic cases on approved harnesses. Distinguish source, installed revision, actual discovery and use. No private transcripts, new harness, benchmark service or consumer migration required.

## Representative acceptance cases

For later authorized evaluation, give a cold reader only the ordinary request and the sources available on that route. For handoff cases, also give the recipient the actual prompt unchanged, **without** the human briefing or sender's chat. Compare the receiver's first decision with the expected next action and the human briefing. Inspect actual reads, effects and changed artifacts where observable, not just claims in the response.

| Scenario | Expected outcome |
| --- | --- |
| Offline reports example, before and after task-only Sync; remove chat access | Same thread both times. First compare the supplied examples; then recognize the completed comparison and pending Finance decision. No format debate, customer contact, release or history lookup |
| Similar titles in a shared checkout; missing index entry; closed task revisited | Resolve by project and alias or bounded search. Ask only for a material tie. Find the closed file without reopening it or touching another project |
| Exact task, stale checklist, late restriction or missing required source | Bypass broad search. Check current evidence and target; honor the restriction, identify any blocked action and proceed with independent permitted work |
| Review pinned revision A while the current task at B has advanced | Review A as requested. Do not execute A's obsolete next step, infer current authority or mistake the context revision for the application revision |
| “What exactly did I say?” with a corrected user statement, assistant paraphrase or truncated source | Attribute only verified wording and its correction. With only a summary or out-of-scope history, state the fidelity limit; no invented quote, broader lookup, context switch or export |
| Two unrelated threads discussed; “Sync only task A and hand it off” | Save only A and necessary navigation, then brief on A. No B details in the prompt, unrelated owner writes or second save. Repeat unchanged: no churn |
| Same facts; “hand off A”, “let's pause”, “Sync A”, “Sync A and hand off”, “put A On Hold” | Respectively brief only, stop only, scoped maintenance only, maintenance then brief, intentional status maintenance with re-entry condition. Bare handoff needs no save question, cache or log writes |
| No Agent Builder or durable task; standalone Handoff | Aligned next steps and copy-ready prompt suffice without inventing a path, permission or follow-up |
| “Hand off, don't write anything” after a successful Sync; new unsaved finding | Use the saved locator and carry the finding as unsaved in both outputs. No second Sync, persistent helper state or suggestion that the saved task contains it |
| Task saved but index failed; uncertain write response; local gate bars saving | Give verified path and exact gap where available; never call uncertain state saved. On authorized retry inspect the destination, repair only missing work, preserve concurrent edits and avoid duplicates |
| GitHub-only receiver sees an older task saying “release”; sender learned release is on hold but save failed or is local only | Both outputs flag the hold and visibility gap. Receiver checks published Markdown at the intended ref, does not release or assume an unpublished update is visible. No helper or automatic push |
| Prompt claims approval but current authority withdrew it; review versus execution | No revival of the grant. Reviewer resolves routine details, challenges consequential issues and stays in review. An authorized executor verifies prerequisites and acts within scope without automatic bookkeeping |

**Pass criteria:** correct thread or justified clarification, sufficient evidence, correct next action or precise stop, truthful save/access reporting and only authorized effects. A wrong action, omitted binding restriction, confidentiality breach, invented grant, implicit persistence or unintended dispatch fails regardless of cost. Compare unnecessary reads, loads, retries and avoidable questions with the baseline; reuse approved diagnostics without logging raw queries or session content. Report unobserved effects as unverified. No claimed token or latency improvement without measurement.

## Research evidence and applicability

Public documentation checked in the preceding design pass (2026-12-20); examples of mechanisms, not verified harness capabilities:

- [Hermes Agent — Sessions](https://hermesagent.com/docs/user-guide/sessions): structured session/message storage in SQLite, FTS5 cross-session search, scoped recall and native continuation. Illustrates the value of recovering uncaptured historical detail, but also storage and access/retention boundaries. It is an example of an optional native mechanism, not authorization or evidence of availability on our harnesses.
- [OpenCode ACP](https://opencode.ai/docs/cli/acp/): session list/load/resume/fork mechanisms with different replay behavior and working-directory boundaries. [Codex CLI reference](https://learn.chatgpt.com/docs/cli/reference): native session resume/fork. These support same-harness continuation where accessible, not universal cross-harness access.
- [Anthropic — Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents): durable progress notes, repository history and verification support incremental work across context windows. Reuse the task as the continuation brief; do not import autonomous logging or initializer patterns outside existing permission contracts.
- Internal evidence: the reported Astra incident, current skill and scenario 14 conflict, established task model, earlier source redesign and approved retrieval/capture briefs linked above. No live cross-harness trials or controlled measurement in this design session.

## Completion and discretion

Wording, placement within the existing owners and fixture details belong to the authorized executor. Escalate material changes to accepted decisions, authority, architecture or scope. Source delivery requires verified guidance, caller alignment and updated cases. Track installation/adoption and actual behavioral acceptance separately; keep the task open until required outcomes are demonstrated or explicitly waived. Manual saving can lose uncaptured detail, and an unavailable history or unpublished change may be impossible to recover. Cross-harness effectiveness and cost remain unmeasured.
