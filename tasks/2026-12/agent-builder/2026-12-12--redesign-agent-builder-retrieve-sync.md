# Task: Redesign Agent Builder around selective retrieval, sync and independent workspaces

**File:** tasks/2026-12/agent-builder/2026-12-12--redesign-agent-builder-retrieve-sync.md
**Created:** 2026-12-12
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** A persistent agent becomes increasingly knowledgeable, capable and independent through continued use without proportionately increasing token consumption, maintenance costs or human supervision. Make the context architecture support this outcome as workspaces mature, rather than accumulating more always-loaded instructions or reconciliation work.

**Deliverables:** A coordinated Retrieve/Sync skill family, selective working-set and task-reference contracts, revised KB/lesson maintenance, minimal AGENTS.md guidance, independent workspace-root context layout and safe persistence defaults, compatible migration/distribution guidance, updated canonical design documentation, and proportionate representative behavioral validation.

**Success Bar:** Relevant ongoing tasks are reliable context entry points; agents obtain sufficient trustworthy context with fewer redundant reads, carry forward only high-value references, and sync the current work rather than the historical workspace. New discoveries and general lessons remain discoverable without AGENTS.md growth. A fresh agent can distinguish project identity, repository/ref, current task and next permitted action, including across application branches. Human retains control of maintenance timing and consequential permissions. Existing valuable safety and ownership contracts survive.

**Chosen Direction:** Human approved the architecture, resource-specific design, six work packages, independent context storage and flat workspace-root convention in the Agent Core discussion spanning 2026-12-11/12. Detailed design below is the agreed foundation, not current production behavior.

**Current State:** Human authorized implementation directly to main on 2026-12-12. Source delivery in this change: Retrieve and Sync entry points, single canonical maintenance implementation, selective working-set contracts, task/KB/lesson changes, workspace reference and flat default, docs/manifest and static/behavioral scenarios. Actual selected-harness installation, fresh-agent behavior and consumer migration remain unperformed. Growing sync cost remains a hypothesis, not measured causal evidence.

**Next Action:** Verify source integration at main, then on separately authorized selected-harness adoption run representative fresh-session comparisons and workspace-root/nested instruction-loading trials; address demonstrated friction only.

**Blockers:** Runtime validation requires appropriate harness/environment access and explicit scope; no live harness or consumer workspace access established here.

## Permission boundary

**2026-12-12 update:** Human explicitly authorized implementation and publication to main. Source scope only. Main-agent execution: tightly coupled source/manifest/doc contracts, no approved workers and no need for parallel writers. No harness installation, consumer migration or live operations authorized. The following paragraph records the original capture-session boundary, superseded only for the approved source delivery.

The human approved the design and expressly requested only this detailed task sync, with no implementation yet. This authorizes this task and its active index entry in Agent Core main, not edits to production skills, docs, manifests, consumer workspaces, harness settings, Git configuration, repositories, deployments, installation or external indexing. A future explicit implementation cue is required. Separate canonical source delivery, Git publication, selected-harness installation and actual workspace adoption; preserve the steward's explicit task-write and production-skill gates, all workplace restrictions and existing narrower permissions. No workers approved; defer delegation strategy until a real implementation request and verified separable assignments/harness availability. No new automated service or dependency is approved.

## 1. Intent and design principles (approved)

- Separate retrieval from maintenance: human can invoke either; the agent may independently invoke retrieval when useful, never initiate general context sync on its own. Human controls sync timing, agent controls selection and method. Explicit scoped maintenance and established necessary Python maintenance remain supported; ordinary discovery and work do not require a skill invocation.
- Design around outcomes and marginal value; enable model judgment rather than prescribe every action. Reuse existing tools, resource conventions and established knowledge. Keep complexity and standing context proportional.
- Task-first retrieval for identifiable ongoing outcomes, not for every query. Carry forward useful source relationships so repeat retrieval becomes cheaper.
- Maintain the current work, not the entire workspace. Tolerate old historical records that no longer contribute to the task. Distinguish knowledge growth from routine processing growth.
- Keep essential constraints, human intent and resource ownership intact. Do not turn evidence, old success, task text or registration into permission. One primary authority for current claims; historical evidence can coexist.
- No Graphify, vector database, external indexing infrastructure, working-set manifest, registry, background sync or speculative automation. Small utilities only if observed friction warrants a separate decision.

## 2. Coordinated skill family

**agent-builder-retrieve**: read-side skill, invoked by human or agent. Understand Agent Builder's resource semantics, identity, paths and task references. Obtain sufficient context for the actual objective, report consequential gaps/conflicts and distinguish intended from actual state. Read-only: no registration, writes, sync, branch changes, setup or execution permissions inferred. Ordinary targeted lookup remains valid without loading the skill.

**agent-builder-sync**: human-triggered durable maintenance, with selective module references and the existing resource ownership model. Autonomously select worthwhile changes within the request; general sync may coordinate affected resources, scoped sync honors narrower limits. Existing explicit setup, migration, persistence/recovery, registration, behavior, managed artifacts, archive, todo and necessary authorized Python/access maintenance capabilities must remain accessible. The original next-prompt capability remains accessible through the subsequently approved independent Session Handoff skill (2026-12-12), not a Sync reference. Do not silently drop these during the split. Preserve the existing /agent-builder habit and saved cues as compatible entry points; implement alias/routing/distribution without maintaining competing production authorities. Determine exact packaging/caller handling during implementation, not by speculative new abstraction. Distinguish Agent Builder context sync from the agent-core CLI skill-publication command.

**System Operations** remains independent and largely unchanged: specialized operational retrieval, evidence-based investigation, autonomous execution where authorized, and clear step-by-step copy/paste guidance where humans must act. It may use Retrieve selectively, not a compulsory additional activation on every operation. Sync preserves reusable operational discoveries and explicit pending standing permissions at the proper owner. User reports real practical benefit from this existing pairing; no formal causal evaluation.

## 3. Working-set model (no new durable file)

- Search candidates: potential sources surfaced by filename, index, content or other search. A match is not a reading obligation.
- Inspected resources: sources read to determine usefulness; being read does not make a source part of the working set.
- Working set: resources contributing materially useful context to this specific outcome that is not already sufficiently represented. Relevance alone is insufficient; prefer stronger/unique information, avoid redundant matches, stop when adequate. Conceptual session context, not a registry.
- Task references: curated subset useful for a future continuation. Include meaningful locators (file/heading, repo/ref or stable external locator as needed) and short purpose/authority/when-to-read cues. Not a transcript of every source read. Add, replace or remove as usefulness changes. Preserve required constraints and unresolved evidence; do not omit a still-essential source merely to reduce counts.
- Maintenance set: directly affected resources whose durable content needs changing, plus necessary navigation and valuable new records. Useful or referenced does not imply update.

Default sync boundary is current session outcomes, current working set and directly affected authorities. Expansion needs a concrete reason (e.g. locate the canonical doc owning a newly accepted decision or fix a known consequential conflict). Never search broadly merely to find potential duplicates or consistency work. A discovered genuinely useful resource can enter the working set and, if useful for continuation, become a task reference next time; topical matches do not qualify. A no-op sync is success when nothing material needs preserving. No fixed file count/token quota or mandatory audit; no ceremony to materialize or classify every source.

## 4. Retrieve design

For ongoing identifiable work, prefer known task path, then active index and selective search on misses. Read actual task and useful references first; check relevant current evidence/permissions and whether any material gaps remain. Stop when sufficient. If a task doesn't exist or the request is a standalone question/operation, use the relevant docs, KB, Operations, Behaviors, Lessons, Scripts or Python directly. Do not force every request through a task or create a task just to retrieve.

Use exact locators, descriptive filenames, index descriptions, heading/content matches, and recency to prioritize promising sources. Inspect progressively; search across dates/aliases where needed. A direct task reference is a strong relevance signal, not automatic proof of correctness. Prefer promising newer KB findings for broad recall, then older sources if uniquely relevant or needed to answer. **Recency-biased discovery, authority-aware interpretation:** newer is not automatically more correct; canonical accepted constraints and verified evidence may be older. Distinguish creation/capture date, substantive updated date and underlying event date; filesystem mtime after clone/restore is unreliable. Do not assume grep/rg output is ranked or exhaust all matches. Use native shell/GitHub search and existing indexes before any tooling. Index miss is not absence; distinguish inaccessible sources and stale refs from missing evidence.

If an old KB record is redundant or superseded by sufficient newer context, leave it alone and stop reading further. A known material conflict affecting present work must be resolved or flagged; do not silently override binding permissions or accepted canonical docs. No general cleanup on read side. Retrieve enough current implementation evidence as needed, not just saved summaries. Explicit project/authorized workspace first; avoid cross-project/other-workspace searches unless specifically authorized and useful.

## 5. Sync and resource contracts

**Tasks:** retain existing stable dated workstream paths, one file per independently continuable outcome, active unfinished-only index with Now/Next/Later, closed files retained. Make high-value continuation references standard practice for substantial tasks/handoffs; maintain them selectively along with current state, decisions, blockers, permissions, evidence and next permitted action. A task reference can be conditional; no universal forced read list. Reconcile affected task/index, not all tasks.

Example (illustrative):
    ## Relevant context
    - docs/mcp-architecture.md — accepted design
    - docs/authorization.md — tool permissions
    - KB/.../mcp-tool-selection.md — prior research
    - operations/azure.md — deployment procedure (when applicable)

**Docs:** living canonical settled project meaning; update the directly affected authority in place or explicitly supersede it. Preserve intended versus actual implementation and rationale. Do not create competing canonical documents simply because a newer KB record exists. Codebase-native revision-specific documentation remains with code; workspace docs own persistent agent/project understanding.

**KB:** append-biased, not append-only. Create a new dated record for a distinct investigation, experience or useful discovery by default when no clearly suitable known record exists. Update in place for same knowledge unit, direct material correction or obvious beneficial integration in current working set. No expensive historical duplicate hunt or broad reconciliation. Historical records may remain accurate as historical evidence, stale for current practice; prefer fresh fitting record and selective links/supersession when useful. Known misleading consequential errors deserve targeted correction or clear qualification, not an audit of old records. Preserve provenance, uncertainty, existing stable paths, selected originals, active/retired managed artifact distinctions, existing root/month indexes; directly affected navigation only. KB is evidence/understanding, not living canonical project docs or permission. No new synthesis layer/inbox staging.

**Lessons:** selective consequential reusable learning, not one instruction per error. Route system-specific learning to Operations, project-specific settled learning to docs, findings to KB, explicit human intent to Behaviors, mechanical work to scripts or executable controls. General agent execution knowledge without a better owner may normally use compartmentalized lessons/ topic files with lightweight existing index and discovery cues; no mandatory empty collection. Maintain topical files selectively. Stop treating AGENTS.md as storage for accumulating lessons. Retain essential pre-action constraints/critical preferences where necessary; never weaken them in the name of brevity. Diagnose underlying causes, prefer discoverability or executable safeguard when it actually solves the issue, tolerate no-op. Preserve scope/authority and avoid broad generic competence instructions.

**Behaviors, Operations, Scripts, Python, Archive:** keep established owners, safe use/maintenance distinctions and explicit intent/approval gates. Preserve Python's autonomous necessary scoped maintenance exception, compatible interpreter targeting, isolation and no unsafe fallback. Scripts are justified by real repeat work, not obligatory new capability. Archive selected originals and preserve confidentiality; no default scan. Keep managed artifact lifecycle, legacy environment/lesson compatibility, setup/recovery and existing optional capabilities functional.

## 6. Independent workspace and storage (approved final decision)

A workspace is a persistent agent's identity/context/confidentiality boundary, distinct from project (coherent undertaking) and repository (version-controlled resource). One agent per human-selected workspace by default, one or more projects, zero or more repos per project; repos may be shared where explicitly associated and external where approved. New Agent Builder-owned context lives independently of managed codebases, not inside a managed application Git history. Agent Core itself remains a shared skill source, not the context store. Prefer a separate workspace per unrelated product (e.g. TripVerge vs AdReadyClips), and strict employer-approved separation for enterprise work. Folder isolation is context isolation, not a security sandbox; stronger tool/environment isolation if necessary. No transfer of employer material to personal storage.

New preferred layout: the arbitrary-named workspace root is itself the dedicated context Git repo when approved. AGENTS.md is at root and version-controlled. No extra .work-context/ parent required; use root-level context directories, created lazily.

    <workspace>/                 # e.g. tripverge-workspace or work-context
      .git/                     # approved context repo only
      .gitignore                # default-deny tracking, scoped allowlist
      AGENTS.md
      projects/<project>/
        tasks/index.md
        tasks/YYYY-MM/<workstream>/YYYY-MM-DD--description.md
        docs/
      knowledge-base/
      operations/
      lessons/
      behaviors.md
      scripts/
      python/
      archive/
      repos/                    # excluded from workspace Git
        <application>/.git/
        <infrastructure>/.git/

repos/ is a recommended default checkout location, not mandatory. Never track nested managed code repos in workspace Git (no accidental gitlinks/submodules), regardless of path. Existing external checkouts may be registered without relocating them. No forced moves of established .work-context/, sibling context repo, custom paths, separate Git or legacy code-coupled resources; keep compatible routing and offer incremental human-approved migration toward independence. No initialization, tracking, publication or backup without applicable approval; local-only or employer-approved storage remains supported. Default-deny allowlist for approved durable paths, not simply repos/ ignore; inspect actual index, nested ignore rules and Git roots, exclude secrets, raw/restricted materials, generated files, caches, virtualenvs, unrelated repos and unapproved files. Ignore rules are not security boundaries or retroactive untracking. Preserve existing safe Git allowlist/recovery safeguards.

Context repo generally uses its own main/shared ref independent of application branches; actual publication/freshness matters. Verify workspace identity, context repo/ref/working state and target code checkout/ref separately. Concurrent updates, stale checkout and unpublished local changes require reconciliation or explicit gap; never claim other agents can see unpushed changes. Prefer existing native harness discovery; verify actual root AGENTS.md loading from workspace and relevant nested/external entry points, especially OpenCode Mobile/Sprite. If necessary propose minimal supported instruction reference/launch cue with one canonical editable file, no automatic duplicated guidance or symlinks by default. Existing code repo instructions remain independently applicable. Do not infer a workspace from cwd or a Git root alone. Use explicit routing and isolate unrelated workspace searches/writes.

## 7. Minimal AGENTS.md

Standing guidance should remain small and stable regardless of accumulated learning. One managed block for new setups, only configured resource locators and necessary cues, preserve human-authored/independent instructions and stricter constraints. Example shape (adapt confirmed paths; do not seed placeholders):

    # TripVerge Workspace
    <!-- BEGIN AGENT BUILDER -->
    ## Workspace
    - Identity: TripVerge
    - Context root: workspace root
    - Scope: TripVerge and associated projects; do not mix unrelated workspace context.
    ## Projects and repositories
    - TripVerge tasks: projects/tripverge/tasks/index.md
    - TripVerge docs: projects/tripverge/docs/
    - Application: repos/tripverge/
    - Infrastructure: repos/tripverge-infra/
    ## Shared resources
    - KB: knowledge-base/
    - Operations: operations/
    - Behaviors: behaviors.md
    - Lessons: lessons/
    - Scripts: scripts/
    - Python: python/
    ## Context management
    - Use agent-builder-retrieve when prior context would materially help; agent may initiate.
    - Use agent-builder-sync for context maintenance when requested by the human.
    - Keep agent context separate from managed repositories.
    <!-- END AGENT BUILDER -->
    ## Standing constraints
    - Preserve applicable repository-specific instructions and permissions.
    - Do not publish/deploy/destructively act without applicable authority.
    - Do not store credentials or restricted data in Git.

Keep critical before-action authorization/safety, essential universal human preferences and enough necessary utilization cues (including applicable Python targeting/no-fallback) inline, not behind optional retrieval. Move detailed retrieval procedures to Retrieve, maintenance procedures to Sync, operational commands and accumulated lessons to natural owners, task state to index/task, architecture to docs. No task summaries, inventory of lessons, migration history or full retrieval protocols in root. Keep approved local constraints intact. Before extracting details save/verify owner and useful locator; don't destroy sole source. Actual automatic instruction loading and behavior must be verified rather than inferred from file existence.

## 8. Implementation work packages and sequencing

One parent task owns integration; phases are reviewable slices, not six mandatory new tasks. Use existing related investigations as inputs, avoid duplicated implementation. Executor owns routine file organization/wording and minimal changes within approved architecture, not new scope or permission.

1. **Shared architecture/contracts:** inspect canonical current root, module references, docs, skill manifests, distribution and known caller/alias dependencies. Define Retrieve vs Sync activation, resource semantics, working set/task references, source/installed compatibility and independent workspace paths. Maintain an appropriately scoped preservation map; simplify generic procedures rather than losing unique safety and functional contracts. No new runtime ontology file or mandatory framework.
2. **Retrieve:** author canonical skill with task-first ongoing-work retrieval, scope-aware resource selection, recency preference, marginal-value stopping, conflict/authority handling and native searches. Avoid duplicating maintenance instructions. Test design against direct recall, missing task and stale sources.
3. **Sync:** revise existing root/modules and task reference contract, working-set boundary, KB append bias and lesson placement; preserve human timing, narrow gates and no-op. Maintain existing specialty capability access, legacy cues and compatible use. Review affected root/ref repetition and unnecessary ceremony, not a wholesale unrelated rewrite.
4. **AGENTS.md/layout:** implement minimal guidance fragments, flat root default, registered independent checkout routing, safe workspace Git persistence and migration/recovery guidance. Do not alter consumer repositories or migrate live workspaces as a side effect. Update affected canonical docs and examples coherently when authorized.
5. **Cross-branch continuity:** integrate the approved independent workspace model; preserve legitimate revision-specific code docs and support legacy code-coupled contexts until authorized migration. Reconcile with existing branch discovery/Git delivery tasks; handle remote ref, pushed branch without PR, unpublished state, concurrent edits, explicit ownership. No new context service or compulsory branch policy.
6. **Integration and behavioral validation:** ensure current manifest/alias/caller source contracts and selected-harness publication semantics, no competing active authorities or unsafe retirement. Source checks first, then authorized representative fresh-session trials; separately authorize installation/migration. Address actual friction; propose deterministic helpers only if needed after evidence. Update task state and affected canonical design/operating docs upon authorized delivery. Distinguish source checks, publication and demonstrated behavior.

Before implementation, resolve actual delivery agreement, source branch/revision, permission, and whether delegation is worthwhile. No worker plan exists; defer to future authorized planning and use main-agent execution unless specifically approved otherwise. Any major change to the approved architecture is a human-owned decision; routine details need not be reapproved. If implementation encounters conflict with existing scoped constraints, preserve them and surface material gaps.

## 9. Verification and acceptance

Use representative fresh-agent scenarios rather than rigid benchmarks or new per-sync reporting. Record useful actual results and limitations in task; where harness provides data compare elapsed time, tokens, reads/tool calls and human intervention against current baseline. No arbitrary numerical thresholds or invented metrics; a small representative comparison is enough to identify whether behavior improves. No evaluation ceremony during normal use.

- **Ongoing task:** from natural request, use active index/actual task and its useful references; do not read redundant KB matches when sufficient. Correct next permitted action, actual Git state and accepted constraints. Task reference curation remains selective as new sessions occur.
- **Standalone query:** find appropriate KB/docs/Operations directly without inventing a task. Recent relevant findings considered first but older authoritative constraints and uniquely useful evidence preserved. Missing/conflicting evidence handled safely.
- **Mature KB sync:** new distinct finding creates fresh useful record and affected index without historical sweep; same-unit correction uses existing known authority; irrelevant older files unchanged. No-op after low-value session. Compare end-to-end effort as available.
- **Learning:** a previously encountered problem can be discovered/applied at point of use via appropriate owner, task reference or specialized skill; AGENTS.md does not expand with routine lesson capture. An ordinary mistake does not force new rule. Verify safety and preference scope.
- **Workspace setup and isolation:** root AGENTS.md and approved context tracked independently; nested/external code repos excluded from outer Git, never accidentally staged. Correct repo identity/ref across two checkouts, no unrelated workspace data retrieved or transferred. Validate default-deny against actual eligible paths (including nested override/secret/generated examples in safe fixtures).
- **Fresh-session continuity:** from workspace root and representative nested repo entry, actual AGENTS.md discovery/application; current task accessible across application branches, stale/unpublished state reported. Test OpenCode Mobile/Sprite where available and other supported harnesses proportionately. No assumption of automatic reload.
- **Regression:** preserve applicable explicit write/permission gates, repository-specific instructions, task/index lifecycle, scoped handoff, Python isolation/targeting, legacy paths/cues, KB/managed artifact provenance, Operations execution/authorization, distribution boundaries and optional capabilities. No unrequested deployment, workers, installation or external transfer.
- **Migration/recovery:** scoped plan for legacy layout without losing instructions, permissions, useful records or Git history; partial adoption works, report inaccessible destinations. Actual migration remains opt-in; no source change alone proves adoption.

Completion requires actual agreed source deliverables and appropriate verification; untested harness behavior must remain explicit pending work or be waived by human, not represented as a verified improvement. Static content checks and a saved task alone are not behavioral evidence.

## 10. Resume context and coordination

Read first for implementation:
- [Steward contract](../../../AGENTS.md), [Skill Design Guide / Freehand-inspired guiding principles](../../../docs/skill-design-guide.md#guiding-principles).
- [Current Agent Builder root](../../../skills/agent-builder/SKILL.md) and applicable module references (tasks, KB, lessons, behaviors, docs, operations, migration, Python, scripts, backend references as needed); [Agent Builder approved foundation](../../../docs/agent-builder-design.md) and [workspace configuration](../../../docs/workspace-configuration.md) describe pre-redesign contracts. Read actual sources at current revision, not this task alone.
- [Anonymized Devin feedback from a mature workspace](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — field evidence, not longitudinal evaluation. Reported 62 KB AGENTS.md, ~78 inline lessons, 16,384-byte automatic excerpt truncation (one observed case), drift and missed lesson; no sync trial/causal token measurements; Graphify trial code-only, no document benchmark. Preserve positive resource/permission model and Python experience.
- [Mature workspace feedback task](2026-12-11--mature-workspace-feedback.md) — original evidence/analysis track; this parent contains agreed direction. Coordinate state/closure only on authorized future task maintenance.
- [Capability-oriented Agent Builder](2026-12-10--capability-oriented-agent-builder.md) — utilities deferred until demonstrated need; avoid duplicate work.
- [Cross-branch discovery](2026-12-09--discover-project-context-across-branches.md) — shared workspace direction now agreed; legacy discovery and actual publication still need handling.
- [Trustworthy Git delivery](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) — separate delivery agreements/authorization/checkpoints.
- [System Operations introduction](../system-operations/2026-12-05--introduce-system-operations.md), [capability-oriented System Operations](../system-operations/2026-12-10--capability-oriented-system-operations.md), [System Operations skill](../../../skills/system-operations/SKILL.md) — preserve successful independent work-performing pairing.
- [Agent-led verification](../../2026-11/verification-design/2026-11-11__evaluate-agent-led-verification.md) and [adaptive delegation](../delegation/2026-12-10--adaptive-implementation-delegation.md) — coordinate if needed, don't expand scope.

For source distribution or workspace behavior, consult current [consumer enrollment contract](../../../docs/consumer-repo-enrollment.md), [operating manual](../../../docs/agent-core-operating-manual.md), and actual personal manifests/sync implementation as relevant. Current active index is [tasks/INDEX.md](../../INDEX.md).

**Resume cue:** Resume this Agent Builder Retrieve/Sync redesign task in Agent Core. Read the task and its required context. The architecture is approved; implementation was intentionally deferred. Source implementation authorized and delivered; resume verification/adoption only within separately authorized scope.
