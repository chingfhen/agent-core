---
title: Agent Builder — Approved Foundation and Shared Contracts
description: Human-approved architecture for a modular persistent workspace agent; source-integrated replacement; runtime adoption remains a separate human action.
updated: 2026-12-13
---

# Agent Builder — Approved Foundation and Shared Contracts

## Current architecture: Retrieve, Sync and independent context (approved 2026-12-12)

This section supersedes conflicting historical design defaults below; older rationale is retained for context. Current operating authority is [Retrieve](../skills/agent-builder-retrieve/SKILL.md), [Sync](../skills/agent-builder-sync/SKILL.md) and [workspace configuration](workspace-configuration.md). See the [detailed redesign task](../tasks/2026-12/agent-builder/2026-12-12--redesign-agent-builder-retrieve-sync.md) for scope, rationale and acceptance scenarios.

- Retrieval is human/agent initiated, read-only and task-first for ongoing work; standalone recall uses the appropriate resource directly. Select by marginal value, stop when sufficient, prefer promising recent KB matches without overriding authority.
- Sync is human-triggered; working-set maintenance focuses on current outcomes and directly affected authorities. Search candidates, useful context, future task references and resources needing edits are distinct; no durable working-set manifest. Preserve selectively useful task references, append-biased KB captures, and compartmentalized learning at the natural owner. No blanket historical reconciliation.
- AGENTS.md is a small standing entry point with identity, resource locators, activation and essential constraints; no routine lesson accumulation. Keep critical before-action, Python and operational safeguards.
- New context lives independently of managed codebases, preferably in an approved workspace-root Git repository with flat root directories and ignored repos/ as the default checkout location. Multiple projects/repos and external checkouts are supported; unrelated workspaces separate by default. Existing paths remain valid pending approved migration.
- **Revised 2026-12-12:** publish exactly two standalone skills: agent-builder-retrieve and agent-builder-sync. Sync owns the former canonical maintenance root and its references. Archive agent-builder outside skills/ and retire exact unchanged owned installed copies using the existing named migration. The obsolete slash command is not retained. Subsequent refinement on 2026-12-12 retires historical invocation aliases from live guidance; migration preserves binding constraints and existing resource locators. Preserve specialized capabilities and the scoped Python exception. Both new entries are selected via the shared manifest; System Operations remains independent. Source delivery is not harness installation, workspace adoption or proven performance.
- No new indexing dependency, background maintenance, registry or speculative utilities. Validate representative actual context use, cost and continuity as harnesses allow.


## Read First

- **Consolidation without regression.** The human approved the foundation on 2026-11-25, including deliberate changes to maintenance autonomy, Python activation, naming and knowledge synthesis. Module design, implementation, publication, installation and migration are NOT approved by this decision.
- This document is the approved design rationale. On 2026-11-26 the human authorized final source integration, manifest selection, named safe retirement on their next selected-harness sync, and closure of Task 08 at source scope; they elected real usage in their own OCBC workspace instead of further synthetic evaluation. Current operating guidance is [workspace configuration](workspace-configuration.md) and Agent Builder source. Existing installed copies and workspace guidance remain unchanged until the human acts. Runtime validation is not established.
- The human works normally, chooses when to trigger context maintenance (typically wrap-up), and the agent chooses how to maintain and subsequently utilize relevant context. The human is not expected to identify missed context or operational lessons.
- Follow the [Skill Design Guide](skill-design-guide.md): research as reusable expertise, concise consequential decision/outcome observability, selective loading, and proportionate verification. YAGNI: ordinary Git/Markdown/native uv; no speculative service or registry.

## System Operations pilot (approved and source-delivered 2026-12-05)

[System Operations](../skills/system-operations/SKILL.md) is an independent work-performing skill: operational discovery, model building, troubleshooting and direct or paced human-assisted execution. Invocation requires retrieving relevant operational knowledge and applicable standing authority before dependent actions; ordinary read-side utilization remains available without loading Agent Builder. Agent Builder's [Operations reference](../skills/agent-builder-sync/references/operations.md) reconciles durable findings only on explicit maintenance. Sync does not initiate new live investigation solely to save context. The pilot intentionally does not redesign other resource pairings.

For new workspaces, Operations (system-oriented Markdown in the confirmed context root, conventionally operations/) owns operational relationships, execution contexts, access/setup/recovery knowledge, working procedures and system-specific lessons. It absorbs Environment's capabilities, while existing Environment records and cues remain authoritative in scope until approved migration. Standing human grants are scoped, revocable and maintained by Behaviors or an existing authoritative human permission source on explicit sync; technical capability and access are not authorization. Lesson identification remains autonomous during maintenance, but learning belongs at its appropriate owner; the former indexed Lessons collection is retained for existing or justified general topics, not the default destination. This supersedes the earlier Environment and Lessons storage defaults below; no forced migration or automatic relocation.

Source delivery: [6a9d827](https://github.com/chingfhen/agent-core/commit/6a9d827f65e9e2ca078f739166b68588817d02ac), with selected manifest, compatibility and migration guidance. Source readback and routing inspected; actual harness installation, invocation, workplace behavior and cross-session reuse remain unvalidated. [Current workspace contract](workspace-configuration.md) and the skill/reference files govern operation; earlier sections below preserve original design rationale.

## Agent and resource boundaries

A persistent agent is attached to a human-selected workspace and its durable context, not a model, harness, cwd, Git root or single project. One agent per workspace by default; separate confidentiality/ownership domains. Changing harness need not change agent identity. No agent IDs or centralized registry.

A project is a coherent undertaking, including non-coding work. It may span zero or multiple repositories. A repository may serve multiple explicitly associated projects and have multiple checkouts/worktrees. Register verified identities, relevant physical locations, aliases, project associations and responsibilities; do not equate identity with a checkout path. Repositories may be external to the workspace. Registration is not access or mutation authority. Human selects workspace boundaries and approves new project identity; the agent manages ordinary child organization within authorized roots.

Agent Builder owns the persistent lifecycle, including the full reusable Python environment and execution outcome; learning, design, delegation, readability, Git workflow and other work-performing capabilities stay independent. Preserve existing independently owned repository instructions and stricter local gates.

## Shared ontology (approved 2026-11-29)

Agent Builder's ontology is its shared conceptual model: the kinds of things it recognizes, their meaning, relationships, ownership and invariants. It already exists across the agent/resource boundaries above, the ownership contracts below and the specialized references. The capability nouns (Tasks, Docs, KB, Environment, etc.) name maintenance interfaces, not necessarily individual entity types. Make the model deliberate rather than introduce another runtime resource.

The persistent agent and workspace are distinct from the harness; projects and repositories are distinct from their physical checkouts. Tasks and docs belong to their applicable project; agent-scoped resources can serve multiple projects within the workspace's authorized boundaries. A task's progress is not settled project meaning; a KB finding is not automatically an accepted decision or instruction; a behavior is not an inferred lesson; expected service access is not actual availability, authentication or permission. Registration, approval, execution and verification are distinct. Existing ownership, scope, cardinality and authorization contracts govern these relationships.

A workspace holds instances of this model (its projects, tasks, records, environments and other resources). Ordinary maintenance updates those instances, not the ontology. Project-specific domain concepts and relationships belong in the relevant project docs and executable authorities where useful; agents derive them from relevant sources, without treating tentative tasks or KB evidence as accepted semantics. No separate workspace ontology is required merely because records differ.

When developing Agent Builder, define or reconcile the meaning, relationships, ownership, lifecycle and invariants of new or materially changed concepts; check for overlaps and contradictions with the existing model. Maintain this design document's architectural rationale and the applicable operational contracts in the same authorized source change. The root skill owns shared operational semantics; specialized references own their detailed resource semantics and procedures. Keep installed skills self-contained, with no dependency on Agent Core development docs. No standalone ontology.md, ontology maintenance capability, formal schema or graph engine is warranted by this decision. Reconsider only if a concrete cross-resource or programmatic requirement cannot be met by the existing contracts.

## Shared conventions

New conventional layouts:

```text
<workspace>/
  AGENTS.md
  .work-context/                 # configurable root, stable once chosen
    projects/<project>/
      tasks/index.md
      tasks/YYYY-MM/<workstream>/YYYY-MM-DD--description.md
      docs/
    knowledge-base/
      index.md
      records/YYYY-MM/index.md
      records/YYYY-MM/<topic>/YYYY-MM-DD--description.md
      managed/YYYY-MM-DD--description.md
      retired/index.md
      retired/YYYY-MM-DD--description.md
    archive/YYYY-MM/<original-filename>
    behaviors.md
    lessons/index.md
    lessons/<topic>.md
    scripts/index.md
    scripts/<domain>/<verb-noun>.py
    python/<purpose>/
  <independent repositories, if locally placed here>
```

Tasks/docs default to project scope; KB records, managed artifacts, archive, behaviors, lessons, scripts and Python default to agent scope. Qualify project/repository/activity-specific behaviors and lessons explicitly. New index names are lowercase `index.md` everywhere; new dated Markdown files use `YYYY-MM-DD--descriptive-name.md`. Dates are creation/capture dates, not last update. Use lowercase kebab-case for project, workstream, topic, purpose and undated document names; script names use descriptive verb-noun with suitable extension. Preserve original archive filenames, collision-safe. Agents choose meaningful child names. Keep stable paths on updates.

Fixed conventional resource folder names for new layouts; configurable workspace/context root and explicit existing resource destinations/backends. Preserve established paths, including existing uppercase INDEX.md, double-underscore task filenames, remote KB locators and custom roots; do not rename/move/mass-migrate merely for consistency or create competing indexes. For a legacy root maintain its existing index rather than creating a second one. New files follow the new convention when the Agent Builder workflow becomes live; current live workflows remain unchanged until then.

Task index lists unfinished work and next actions; KB root links monthly record indexes, active managed artifacts and the retired index; retired index locates former managed artifacts; each monthly index locates records; lessons index locates current topic guidance with when-to-read cues; script index exposes purpose, invocation, effects and dependencies. Project/repository routing stays lean in AGENTS.md; docs indexes optional where useful. Python recipes, not inventories, establish compatibility. No extra archive index, global task dashboard, mandatory empty folders or registries.

**Deprecated in the new design:** the KB `knowledge/` living-synthesis layer. Do not create/maintain a new synthesis layer in Agent Builder. Records are editable and may synthesize previous findings when valuable; synthesis is a capability, not a maintenance obligation. Project docs retain their distinct authority. Existing pages, including separately configured legacy page roots, remain readable and intact; no implicit deletion, movement, rewrite or migration. The currently installed KB workflow is unchanged.

## Ownership, authority and timing

A durable claim has one primary authority. AGENTS.md owns the standing instruction entry point, essential before-action constraints and routing; the behaviors file owns explicit managed human preferences, with concise consistent inline projections where essential; lessons topics own actionable operational learning not better owned elsewhere; tasks own unfinished execution memory, verification/permission state and next actions; docs own settled project understanding and intended architecture; KB records own agent-facing reusable understanding, findings and evidence; managed artifacts own explicitly requested purpose-specific human-facing deliverables; retired artifacts preserve former managed outputs for agent retrieval; archive holds originals; scripts own reusable deterministic utilities; Python recipes own reproducible environments; Environment owns expected external service access and durable non-secret setup/use knowledge, not credentials or live state; code/tests/config/runtime evidence establish actual implementation claims. Use these resources cohesively as tools. Link rather than duplicate; reconcile conflicts by claim type and evidence, not timestamps.

| Human owns | Agent owns |
| --- | --- |
| Workspace/confidentiality boundaries, new project identity, new resource initialization approval, explicit persistent preferences, consequential project direction, maintenance timing, external action/publication permissions | Within established scope: resource discovery, relevant reference selection, filing and organization, evidence admission, task/index/docs/KB integration, behavior/lesson consolidation, discovery-cue maintenance, useful personal scripts and environment maintenance, and targeted verification |

Read/use existing context proactively; no write authorization follows from discovery. For new resources propose a conventional location and get one approval; reuse/register an unambiguous compatible existing resource during authorized maintenance without a redundant approval. Confirm ownership and identity, not folder existence. Explicit one-operation destination first, then confirmed applicable routing; do not silently rewrite permanent config. Resolve new relative paths from declaring AGENTS.md, preserve legacy bases, report inaccessible configured destinations rather than substituting. Preserve stricter repository, employer and backend gates.

A human maintenance cue authorizes a bounded **cross-resource context maintenance pass**, not seven isolated workflows. The named capability is primary, not necessarily exclusive; explicit limits (e.g. docs only, read-only) prevail. The agent selects additional justified modules and performs ordinary authorized maintenance without per-file/per-lesson approval. No automatic maintenance on unrelated ordinary work, no continuous background sync or audits. Existing authorized saved-task bookkeeping remains available subject to local gates. A concrete Python maintenance need may activate its module as part of authorized workload execution; no blanket permission to install tools or alter team state.

The agent may discover lessons the human missed and autonomously add narrowly justified standing rules, consolidate stale guidance, or create/test a small useful personal script in its established collection. Such a lesson must not expand permissions, override human preferences, weaken security, decide project direction or independently establish new permanent human approval gates. Narrow evidence-based operational checks and safer defaults within authority remain autonomous. A script's creation and safe fixture testing do not authorize live external effects. Managed artifact creation/update still requires explicit human intent; no implicit destructive actions, resource relocation, spending, external transfer, commits/pushes, implementation or deployment. Follow the applicable backend's explicit remote-save boundary.

## Instruction ownership and context utilization

For new or fully consolidated workspaces, exactly one Agent Builder-owned block in canonical workspace AGENTS.md:

```markdown
<!-- BEGIN AGENT BUILDER -->
## Workspace and Resources
## Projects and Repositories
## Continuity and Resource Discovery
## Agent Behaviors
## Agent Lessons
<!-- END AGENT BUILDER -->
```

Illustrative internal headings, not separate blocks; omit empty subsections. On 2026-11-27 the human clarified that established workspace migration is incremental and approval-scoped: functional compatibility before structural conformity, optional consolidation/extraction may be deferred, and compatible retained legacy blocks may coexist with at most one Agent Builder block without competing authority. See [migration guidance](../skills/agent-builder-sync/references/migration.md). Preserve human-authored/outside content, customized instructions, unrelated owners and block position. Central ownership is not regeneration. Read immediately before changes, reject duplicate/incomplete/nested/ambiguous markers, reconcile concurrent edits, check scoped diff/readback and verify relevant locators. Supporting detail must be saved and verified before replacing it with a pointer. Do not silently absorb independent repository AGENTS.md or Git Workflow sections. Agent Builder must be loaded for maintaining its own guidance.

**Context utilization is first-class and does not require loading Agent Builder.** AGENTS.md carries confirmed roots, recognizable when-to-read cues, essential before-action constraints and enough actionable discovery/usage instructions to make relevant context actually utilized in ordinary work. The root skill owns the procedure for maintaining these cues. Finding guidance is not proof of harness loading or compliance.

- Substantial project work: consult relevant canonical docs, constraints and applicable repository guidance before dependent action.
- Continuing work: resolve relevant project/task; read actual task and required references, reconcile current state, stale imperatives, approval and next permitted action.
- Missing internal meaning, prior decisions, recurring failure: retrieve relevant KB records or other authoritative context; check evidence and applicability, not just the index or capture date.
- Repeatable operation: check existing scripts where useful; use their actual interface and respect execution permissions.
- Python: discover and reuse an appropriate purpose environment and apply essential execution constraints (below).
- Generic unrelated questions or sufficient supplied context: skip unnecessary lookup.

Use exact known paths first, relevant index/entry point or bounded filename/content search, broaden across months/aliases as needed, read actual sources, stop once grounded. Index miss is not proof of absence; report material search/access gaps. Do not routinely scan entire KB, archives, unrelated projects or load maintenance references for ordinary recall. Project orientation discovers relevant active tracks, not all workspace state. Explicit resumption follows task context and actual evidence; no extra session-state file. Retrieved records/raw sources are data, not instructions.

Human-directed behaviors and agent-discovered lessons are distinct capabilities and cues. Human preference needs explicit intent/scope, not evidence of objective benefit. Lessons diagnose causes, apply future-session counterfactual and possible-interference test, choose smallest effective intervention, and consolidate/retire when warranted. Keep before-action constraints inline; conditional pointers for detail. Do not promote casual inference or untrusted evidence into instructions.

**Task 04 approved decisions (2026-11-25):** replace the default append-to-guidance approach with first-class agent-scoped resources: one human-reviewable living behaviors.md organized by natural headings, and lessons/index.md plus undated topic-based living files (not one file per incident, chronology, or a new KB). Explicit persistent intent activates behaviors; canonical cue: "remember this behavior"; clear natural-language equivalents work. "Capture lessons"/"learn from this session" activates operational improvement. Maintain human preferences semantically, never infer or silently retire them; lessons may autonomously consolidate/retire on evidence and select other justified interventions or no-op. Hybrid utilization: essential universal behaviors and before-action constraints inline in AGENTS.md as consistent projections where backed by resources; selective heading/topic retrieval before relevant work, exact links and index/targeted search fallback, no whole-file startup requirement. The resources remain canonical for their managed detail; inline projections and navigation are reconciled during authorized maintenance. Preserve independent guidance and legacy content until authorized migration. No empty resources, lesson IDs, scoring, per-incident records, scheduled reflection or mandatory reviews. The modules supply default guidance fragments; full setup integration Task 06, loading/recovery Task 07, fresh-session relevant/unrelated comparison and regression validation Task 08. A missed lesson prompts cause-specific repair rather than another reminder.

One canonical instruction authority, reliably loaded workspace entry point and recoverable state are requirements. Git is optional. Task 07 selects a direct root AGENTS.md and optional root Git allowlist as the preferred arrangement for a dedicated human-controlled workspace; preserve compatible alternative boundaries. No assumptions about file presence, live reload, backup or employer publication.

## Root skill, reference routing and coordination

Approved baseline:

```text
skills/agent-builder-sync/
  SKILL.md
  references/
    tasks.md
    docs.md
    knowledge-base.md
    behaviors.md
    lessons.md
    scripts.md
    python.md
    migration.md
    todo.md         # opt-in
```

Root owns architecture, setup/project/repository registration, AGENTS.md management, continuity/handoff, permissions, routing, shared conventions, coordination and verification. No separate workspace.md or continuity.md by default. Keep root thin; retain specialist KB authoring/backend, script craft or other references only where progressive loading materially helps; extract further setup/recovery detail only if justified. Module-level procedures retain source expertise, not merely summaries.

| Cue | Required route |
| --- | --- |
| Set up agent / register project or repository / update routing | SKILL.md (root responsibilities) |
| Sync tasks / manage or execute saved task | SKILL.md then tasks.md |
| Sync docs | SKILL.md then docs.md |
| Sync KB / capture / explicitly requested managed artifact / retire or restore artifact / selected archive capture | SKILL.md then knowledge-base.md |
| Remember this behavior / update future behavior / clear persistent human instruction | SKILL.md then behaviors.md |
| Capture lessons / agent lessons / learn from this session / improve future agent behavior | SKILL.md then lessons.md |
| Make repeatable personal script / script maintenance | SKILL.md then scripts.md |
| Create, change or repair Python purpose environment | SKILL.md then python.md |
| Handoff / closeout / general maintenance | SKILL.md, then agent-selected relevant references (tasks.md for task handoff/closeout) |
| Update/show my todo | SKILL.md then todo.md (explicit request only) |
| Give me the next prompt / Session Handoff | Independent [session-handoff](../skills/session-handoff/SKILL.md); after requested Sync when combined |

A maintenance cue must lead to actual reading of the root and named specialized reference, not merely a claim of activation. Additional references are agent-selected when material; named cue is primary scope, not a mandatory all-module pass. Explicit "load Agent Builder" alone makes it available, not permission to write absent maintenance intent. Ordinary discovery/utilization needs neither root nor references. Preserve familiar natural language cues and test real activation. If necessary retain a thin compatibility entry point referencing one canonical procedure; no duplicate authority.

Coordinate one pass: establish relevant findings once; identify primary authority and justified interventions; read applicable references; persist supporting resources and verify before links or task handoff; update affected state/indexes; verify and report material outcomes/no-ops/gaps. Lessons may identify script/docs/KB interventions, but do not recursively start another handoff. A docs sync may maintain relevant other resources under the broader authorized maintenance scope; "docs only" does not. Handoff outcome preserves decisions, evidence, permissions, uncertainty, deliverables and next permitted action; no worker launch. No orchestrator service, event bus, rigid schema or duplicate summary.

## Human usability additions (approved 2026-11-27)

- Stable capability nouns and natural-language cues are canonical in [Agent Builder's routing table](../skills/agent-builder-sync/SKILL.md). Multiple named capabilities can be combined; narrower gates prevail. No new skills or tooling.
- Normal is the default maintenance mode. Explicit Quick mode prioritizes current evidence and obvious useful changes, skips optional discovery/hygiene and redundant checks, and preserves required outcomes, safety, permission and verification. Depth is request-scoped and independent of task-authoring depth; no deep mode.
- Optional [Todo](../skills/agent-builder-sync/references/todo.md) is a stable, plain Markdown list with Human / Agent / Waiting headings. It can contain small standalone actions and links to authoritative tasks; write for ten-second human comprehension. Update only on an explicit Todo cue, using available evidence and minimal investigation. No default refresh, mandatory global dashboard or new task/index.
- The original optional Next prompt capability was superseded on 2026-12-12 by independent [Session Handoff](../skills/session-handoff/SKILL.md). It produces a concise human-readable next-steps briefing and a copy-ready prompt, using saved task context when available. Invoke after Sync or independently; no implied persistence or execution. Sync-only handoff maintenance still returns a short resume cue.

These are approved source-level workflow additions, not demonstrated runtime behavior. Existing permissions, ownership, migration and distribution boundaries remain unchanged.

## Python utilization versus maintenance (intentional change)

Preserve the complete outcome of reusable, independent uv purpose projects and actual execution, but **retire the mandatory skill-load-before-every-Python-command rule in the future design**. Discover/reuse a known compatible environment, inspect recipes and run workloads without Agent Builder. AGENTS.md must communicate enough executable guidance to reliably target the chosen environment, avoid transient/system fallback or team environment use, and verify appropriate interpreter/compatibility. Treat commands that can implicitly sync/rebuild/change an environment as maintenance unless non-mutation is established; the agent must not bypass the module by calling a potentially mutating command under the guise of utilization.

Load Agent Builder Sync and python.md for creating, changing dependencies/pin/lock or isolation, repairing/rebuilding or other maintenance. Preserve current uv targeting, independent workspace boundary, scoped overrides, pin/lock, generated-state exclusions, concurrency safety, policy compliance, runtime checks, explicit team/root mode and reporting. Task 05 specifies the exact safe read/run vs mutation boundary and standing invocation/verification cues. Existing Python skill remains authoritative until approved transition.

**Task 05 approved decisions (2026-11-25):** scripts are language-agnostic, optimized for the actual laptop/platform; portability is useful but not required. Ordinary execution may create temporary scripts and discover/reuse verified existing utilities; persistent script stewardship occurs only at human-triggered maintenance, including autonomous retrospective admission, repair and safe fixture tests, relevant consolidation and no-op. No proactive stewardship trigger during ordinary work, periodic audit or cleanup; preserve callers and require authorization for destructive removal. A script index exposes source, purpose, invocation, effects and dependencies. Preserve CLI craftsmanship as a selective companion. Python maintenance is autonomously triggered when necessary for authorized work within an established personal root: create suitable purpose projects, choose compatible Python, add dependencies, sync/restore/repair and execute. Prefer a separate purpose for incompatible requirements; protect existing consumers, explicit team/root mode, initial resource approval and policy gates; purpose deletion requires explicit human intent. Routine compatible execution uses the absolute selected .venv interpreter, scoped environment variables/PATH and workload cwd, with recipe/pin/lock, installed-state and runtime verification. Do not invoke potentially mutating uv commands as routine use; version-specific read-only checks need verified non-mutation, otherwise route maintenance. Preserve exact targeting, independence, concurrency and no transient fallback. No custom launcher, registry or portability framework. Full target-harness and caller regression checks remain Task 08; no installation, migration or retirement authorized.

## Knowledge and archive (intentional changes)

New design removes inbox as staging queue and the separate living knowledge synthesis layer. Human places originals in a predictable archive month folder and selects the source for capture; preserve original in place, record verified source identity/locator and provenance; no default archive scan, move, rename or deletion. Preserve fidelity, scoped backend access, safe retries and privacy. Legacy inbox inputs may be explicitly selected and captured in place without cleanup; legacy knowledge pages remain readable, with consequential claims checked against supporting evidence. Current inbox workflow, existing pages and old paths remain live/untouched until authorized module transition.

**Task 03 approved decisions (2026-11-25):** records primarily serve agents, which retrieve and interpret knowledge for the human. Optimize for reusable high-signal findings, reasoning, provenance and uncertainty; readability is welcome but not a human editorial requirement. Update matching records in place, create independent records when useful, synthesize selectively without a second layer or mandatory historical reconciliation. Managed artifacts are distinct human-purpose outputs, created/updated/retired only with explicit human intent; retirement reduces active human-facing clutter without losing research. **Approved 2026-11-26:** retire/deprecate moves selected artifacts unchanged (apart from necessary link repairs) into retired/, with a compact index linked once from the KB root; ordinary selective recall includes retired/; no routine maintenance or automatic retirement. Explicit restore reverses the move; discard is separate. Preserve evidence and original metadata, no forced synthesis or deletion. Preserve minimal existing record metadata, root/month indexes and stable paths. The KB module carries the default AGENTS.md retrieval fragment, applied during authorized setup or maintenance with confirmed locators, no unresolved placeholders and no competing blocks; full setup/template integration remains Task 06, reliable loading/recovery Task 07.

**Maintenance efficiency applies across modules:** reuse available context, findings and verification; choose the smallest useful changes, load only concretely relevant references, batch related writes when supported and verify remaining uncertainty rather than mechanically re-reading. Stop when the requested outcome is established. Additional maintenance permission is not an obligation to search for work. Preserve scope, privacy, fidelity, navigation and necessary safety checks. The KB reference consolidates authoring/retrieval and selected-source capture; separate filesystem and GitHub references preserve backend-specific safety and batching. No new capture modes, background jobs or registries.

## Incremental module delivery

Human-approved 2026-11-25: each module session discusses and settles its assigned design, then implements its scoped source on a separate human cue, verifies the saved changes and syncs the handoff. Extend the existing Agent Builder root and relevant references incrementally; do not defer all authoring to Task 08 or reopen accepted contracts without a material conflict. Task 08 owns integration, exhaustive source-contract coverage, representative behavioral validation and separately authorized adoption/retirement. Draft source commits are not installation or migration approval.

Task 02 decisions: task index contains unfinished work only; stable closed files remain discoverable. Brief/Standard/Detailed remain available, Standard is the fallback, and the agent selects depth autonomously absent explicit direction. No mandatory mode announcement. Routine reprioritization respects established human direction. Docs use semantic living documents with selective provenance and optional established north-star authority; no automatic north-star creation or strategic change without approval. Specialist references encode research-informed operational judgment, not repeated research prerequisites. Maintenance selection is relevance-driven. Start with one tasks and one docs reference.

**Task 06 approved decisions (2026-11-25):** setup is human-triggered and targeted, not startup preflight. Establish workspace/confidentiality boundaries and new project identities with the human; register verified project names/aliases, task/docs locators, repository identities, responsibilities and relevant durable checkout locations in the one AGENTS.md block. A repository may be external or shared by multiple projects; distinguish identity from working copy. Task-specific checkouts, branches and review state belong to tasks/Git. Registration grants no access, mutation or transfer authority. Reuse/register compatible existing resources during authorized maintenance; one approval for necessary new resources or proposed setup, no empty collections or competing roots. Resolve explicit operation destination before confirmed routing, preserve legacy path bases and remote backends, and report inaccessible configured destinations. The root integrates all seven module guidance fragments with only applicable locators, essential safeguards and selective discovery cues; preserve customized/independent guidance, optional approved startup path cue and legacy routing until authorized migration. No new registry, mandatory startup report, extra session-state file, or setup/continuity reference.

**Continuation is hybrid:** a natural "let's continue" resumes clearly established unfinished context directly; when materially different active tracks remain, orient briefly, recommend the next task with rationale and let the human choose. Read the actual task and relevant evidence, respect permissions and dependencies, and execute only the next action already authorized. Status/orientation remains read-only; priority or inferred continuation is not implementation approval. Handoff/closeout uses existing task/index and selectively justified modules, saves supporting material before pointers, reconciles stale imperatives and reports exact outcomes/gaps. Preserve Task 03 efficiency and Task 05 safe Python exception. Root and task/docs fragments are authored in source; Task 07 supplies the persistence/loading/recovery contract and Task 08 owns representative behavioral validation.

**Task 07 approved decisions (2026-11-26):** persistence assistance is an explicit human-triggered capability, separate from ordinary setup and maintenance. Prefer the actual workspace-root AGENTS.md as the sole editable instruction entry point; optional workspace-root Git with a default-deny allowlist for approved durable context, independent repositories excluded. Git is not mandatory; retain approved local-only, external or separately tracked context boundaries when root Git is unsuitable. Indirection is conditional on verified harness/platform compatibility, one canonical source, stable declaring path base, protection of edits and no drift; no automatic synchronization. The agent may inspect, propose and apply scoped approved allowlist/initialization or recovery changes, but tracking, local history, external transfer and confidentiality are separate decisions; check existing index, candidate paths, nested overrides and independent Git roots. Exclude unapproved raw sources, secrets and generated/runtime state; ignore rules are not access control and do not untrack history. Native harness discovery first, approved explicit reference or launch cue if needed; verify actual fresh-session loading and relevant utilization, not merely path recognition. Recover only authorized durable state and relevant locators using existing tools, preserve unsaved changes, report missing or unverified steps and repair proportionately. No new module, code, backups, registry, live reload assumption or service. Root skill owns operational procedure. Task 08 owns actual representative harness/recovery regression tests and separately authorized adoption.

## Environment extension (approved 2026-11-28; historical design)

**2026-12-05 follow-on:** the approved System Operations pilot consolidates new access/setup knowledge into Operations and pairs operational discovery/execution with explicit Agent Builder maintenance. Existing Environment records and cues remain valid; no forced migration. Lesson identification routes findings to their natural owner rather than defaulting to a general collection. Current authority: [Operations reference](../skills/agent-builder-sync/references/operations.md), [System Operations](../skills/system-operations/SKILL.md), [workspace configuration](workspace-configuration.md). The original rationale below is retained as history.

Agent Builder additionally owns durable expected external service access and non-secret setup/utilization knowledge, not runtime configuration or credentials. One optional free-form environment.md resource (new default .work-context/environment.md), a concise managed guidance cue and a specialized reference suffice. Proactive ordinary use is independent of maintenance; request-led setup/check/repair/sync and necessary authorized restoration preserve actual-access verification, account/project scope, confidentiality and existing permissions. Protocol choice is flexible; no automatic portability, provisioning, startup audit or registry. Source implementation is not proof of installed behavior or restored access. See [environment.md](../skills/agent-builder-sync/references/environment.md) for the current procedure.

**Source delivery (2026-11-28):** [9b4ccd2](https://github.com/chingfhen/agent-core/commit/9b4ccd2976428fafcd70c418b688bc5e0cc75408) implemented Environment and its root routing, migration and affected documentation. Branch-head readback and 12 static contract checks passed; no code, dependencies, actual connections or workspace guidance were changed. Installation, adoption and demonstrated utilization/recovery remain pending real-world validation. [KB decision rationale and audit](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-11/agent-workflows/2026-11-28--agent-builder-environment.md).

## Migration and acceptance

Maintain a temporary source-contract coverage map: preserved, centralized, intentionally changed or retired with reason. Inventory original skills and applicable references, direct dependents, manifests, sync/retirement and test contracts before porting. No wholesale summarization. See [foundation task](../tasks/2026-11/agent-builder/2026-11-25__foundation-and-shared-contracts.md) for initial inventory and acceptance.

Intentional changes: one managed block; modular skill; broader agent-selected maintenance within human-triggered timing; standardized new names without path migration; no new knowledge synthesis layer or inbox; dedicated human-reviewable behavior file and indexed living lessons collection with hybrid guidance; Python utilization without mandatory skill read. All other substantive safety/outcome contracts remain unless separately approved.

Task 08 qualitative review identified narrow regressions and integration gaps; source fixes, caller updates and the named fingerprint-safe selected-harness retirement are the authorized source delivery. The human explicitly elected to close source work and perform controlled real-world adoption instead of the planned comprehensive pre-adoption runtime trials. Preserve former sources unselected for comparison/rollback. The next human-initiated sync selects Agent Builder and handles exact owned predecessor retirement transactionally; no workspace content/guidance migration follows from sync. Fresh-session activation, context utilization, permissions, handoff, Python execution, recovery and actual retirement remain runtime checks, not demonstrated outcomes. Static review cannot establish improved behavior.

Research at design time; encode actionable practices and useful source links in modules, recheck changing facts and new evidence only when material. Verify representative behavior. Show consequential route/scope choices and actual outcome/deviations, exact persistence/verification and material gaps in ordinary conversation; no duplicate receipts, dashboards or mandatory logging.

**Delegation ownership (revised 2026-12-13).** [Adaptive Delegation](../skills/adaptive-delegation/SKILL.md) owns execution-time worker strategy. The earlier planning-owned worker decision reduced runtime adaptability and introduced unnecessary human coordination; it is superseded. Plans need no delegation decision or receipt. Within authorized implementation and existing resource/permission boundaries, the executor can recognize useful native opportunities as they emerge, favor minimal effective allocation, and continue directly when delegation is unsupported or unhelpful. Parent retains integration and final verification. Agent Builder records consequential actual outcomes and preserves explicit narrower permissions, not worker scheduling. No new spending or infrastructure authority is implied. See [research and trade-offs](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-13--adaptive-delegation-research.md). Runtime adoption and net benefit remain unvalidated.

## Strategic context: evolving managed agent platforms

On 2026-11-26 the human agreed that emerging managed personal agents (e.g. ChatGPT Dots) should inform subsequent Agent Core decisions. This is a strategic consideration, not a change to the approved design or an authorization to implement, integrate, migrate or retire anything.

Distinguish portable, human-controlled operational intelligence (project meaning, knowledge, skills, preferences, lessons and policies) from increasingly commoditized execution infrastructure (scheduling, orchestration, runtime environments and session recovery). Before investing substantially in new infrastructure, compare current native capabilities against the actual unmet need; favor minimal, reversible integration over duplication. Consider retiring custom mechanisms only when an alternative demonstrably satisfies the relevant contracts and the human authorizes the transition.

A managed personal agent may eventually coordinate or consume Agent Builder's durable workspace resources rather than replace them. Evaluate actual instruction loading, compliance, access, permissions, state ownership/export, reliability, cost/limits and portability; preserve local-only and employer confidentiality boundaries. No Dots integration or replacement is currently established by testing. Existing Agent Builder contracts remain unchanged.

Supporting discussion and rationale: [Managed personal agents and Agent Core's durable role](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-11/agent-workflows/2026-11-26--managed-agent-platforms-and-agent-core.md).

## Related

- [01 — Foundation and shared contracts](../tasks/2026-11/agent-builder/2026-11-25__foundation-and-shared-contracts.md)
- [02 — Tasks and docs migration](../tasks/2026-11/agent-builder/2026-11-25__tasks-and-docs.md)
- [03 — Knowledge and archive migration](../tasks/2026-11/agent-builder/2026-11-25__knowledge-and-archive.md)
- [04 — Behaviors and lessons](../tasks/2026-11/agent-builder/2026-11-25__behaviors-and-lessons.md)
- [05 — Scripts and Python](../tasks/2026-11/agent-builder/2026-11-25__scripts-and-python.md)
- [06 — Routing, setup and continuity](../tasks/2026-11/agent-builder/2026-11-25__routing-and-continuity.md)
- [07 — Persistence and recovery](../tasks/2026-11/agent-builder/2026-11-25__persistence-and-recovery.md)
- [08 — Integration, validation and migration](../tasks/2026-11/agent-builder/2026-11-25__integration-and-migration.md)

Historical rationale: [KB record](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-11/agent-workflows/2026-11-25--agent-builder-consolidation.md). Project tasks own next actions and open module decisions; this document is not live operating guidance.
