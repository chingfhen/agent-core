# Task: Introduce System Operations and cumulative operational knowledge

**File:** `tasks/2026-12/system-operations/2026-12-05--introduce-system-operations.md`
**Created:** 2026-12-05
**Last Updated:** 2026-12-05
**Priority:** Next
**Status:** Active

**Goal:** Enable agents to discover, understand, navigate, operate and troubleshoot unfamiliar or restricted technical systems across execution environments, with autonomous execution wherever authorized, low-friction human-assisted execution otherwise, and cumulative operational understanding across sessions.

**Deliverables:** A research-informed independent `system-operations` skill; an Agent Builder Operations persistence reference and integrated explicit-sync routing; consolidation of Environment capabilities for new workspaces with backward-compatible migration guidance; destination-first lesson maintenance; scoped standing authorization handling; consistent catalogue/manifest/documentation and proportionate verification.

**Success Bar:** A fresh agent retrieves the relevant operational model and applicable standing authorizations, uses the correct available environment and shell, independently executes authorized actions rather than making the human run them, guides necessary human execution in paced copy-ready steps, interprets results and builds a coherent model of the system. Explicit Agent Builder sync reconciles durable discoveries and approved standing permissions so later agents can reuse them. Existing workspaces remain usable without mandatory migration.

**Chosen Direction:** Accepted by the human in the 2026-12-05 design discussion. Independent work-performing skill paired with an Agent Builder maintenance reference. Markdown Operations resource, explicit sync, narrow contextual activation, Environment consolidation for new setups, legacy compatibility, and destination-first lesson routing. Implementation details are delegated within these boundaries.

**Current State:** Canonical implementation published on main in [6a9d827](https://github.com/chingfhen/agent-core/commit/6a9d827f65e9e2ca078f739166b68588817d02ac) (14 files). Changed-file scope, committed content, registration, and integration references inspected; branch-head readback verified. Design-basis links are included in the new skill/reference; no independent literature audit, executable harness test or real-workplace pilot was demonstrated in this session. Existing workspace records and installed copies have not been migrated or synced.

**Next Action:** On a human-started pilot, sync the selected harness, start a fresh session, and assess a representative authorized operational task using the acceptance conditions below. Verify relevant context retrieval, command compatibility, direct execution versus human-assisted pacing, explicit sync, and reuse in a later session. Review any material gaps before proposing targeted changes. Do not repeat source implementation.

**Blockers:** None at canonical source scope. Remaining behavioral validation requires the human's selected harness and an authorized workspace/use case. No live checks, installation or workspace migration authorized by this closeout.

## Permission boundary

- Human approved the design, the new skill name/scope, explicit persistence, the Agent Builder pairing and refinements, destination-first lesson handling, and migration guidance without forced migration. Preserve those choices; do not reopen them absent material conflicting evidence.
- The human explicitly authorized canonical implementation on main after saving the task; source delivery is complete. The subsequent docs/tasks sync authorizes only those maintenance changes. Further production edits, installation, live workplace diagnostics, workspace changes/migration, tool configuration, spending and external execution retain their applicable authorization gates. Do not assume a task's existence is permission.
- Main-agent implementation is preferred: the skill, resource ownership, compatibility and sync routing are tightly coupled; a split implementation would create reconciliation overhead. No delegated workers or independent external execution authorized by this task.
- Keep the canonical skill and examples provider-neutral. No employer-specific internal endpoints, topology, credentials, raw logs, policies or workplace records may be copied to a personal repository. Use fictional examples and authorized local context. No workplace access is granted by skill invocation.

## Why this exists

The human can implement applications but loses substantial time operating them in complex enterprise platforms. Provisioning, network access, identity, execution and application behavior often span different accounts, environments, teams and interfaces. Neither the agent nor the human reliably knows the complete operational relationships. An agent may have a terminal but not the network location or tools necessary for a diagnostic; the human may have another approved terminal, but needs an exact command and context.

Observed human-reported failure patterns:

- Agents sometimes ask the human to execute commands they could execute themselves; fresh sessions repeat questions about permissions already granted.
- Commands are incomplete, use placeholders when actual values are discoverable, target the wrong execution environment, or use unsupported shells (e.g. PowerShell for a workstation where it is not available).
- The human repeatedly has to ask for a copy-ready command, where to run it, and what output to return.
- Diagnostics yield isolated findings, but future agents do not reliably retrieve or integrate them into a usable system model.
- Generic explanations of networking and infrastructure help but do not substitute for an agent taking responsibility for real operational investigation.
- The existing Lessons collection can grow very large when learning is routed there indiscriminately.

The objective is cumulative operational understanding, not another generic AWS, CLI, networking, teaching or debugging checklist. Sometimes nothing is broken: the human may simply need to discover where and how to perform an operation.

## Accepted architecture and scope

### 1. Separate execution from persistence

`system-operations` owns operational discovery, investigation, modelling, execution, human-assisted execution and interpretation. Agent Builder owns reconciling and persisting the resulting durable knowledge when explicitly requested.

The work-performing skill does not require loading Agent Builder for ordinary execution or context reads. Its own invocation requires retrieval of relevant Operations context and applicable standing permissions before dependent action; ordinary agents may consult the same resource without loading either maintenance or work-performing skill. A concise AGENTS.md locator/cue supports discovery; detailed execution instructions belong in the skill itself.

No automatic persistent writes during ordinary System Operations execution. General Agent Builder sync selects Operations when there is relevant operational knowledge to preserve; explicit Operations sync is also supported. Agent Builder does not launch a new operational investigation simply to perform sync. It may inspect relevant sources/available evidence to reconcile the record. Until sync, discoveries and newly approved standing permissions remain session-local. Preserve existing maintenance authorization boundaries.

Pilot this pairing only for System Operations. A wider redesign of KB, Docs, Tasks and their retrieval/maintenance relationships is deliberately deferred.

### 2. Activation and lifecycle

Use the singular canonical name `system-operations`. Natural activation includes requests to test/reach an endpoint, investigate a technical failure, obtain an operational CLI command, determine where/how to execute it, navigate an unfamiliar system, or show the current operational model. Explicit invocation establishes the working relationship across the relevant task and natural follow-ups (including returned output). No repeated invocation needed.

Narrow contextual activation is appropriate when the request clearly requires operational discovery, system navigation, command construction or cross-environment investigation; do not load for every coding task, trivial syntax lookup or conceptual lesson. Human Learning retains teaching ownership; ordinary engineering skills retain their jobs. If the human explicitly wants only a command or explanation, respect that scope rather than executing it.

### 3. Build a working operational model

The central deliverable is an evolving, task-relevant understanding of the system, not merely a list of probes or a solved symptom. Establish relevant relationships and uncertainties using saved context, available tools, configuration, authoritative docs, human-provided results and actual evidence. Selective retrieval is mandatory on invocation; avoid full inventories or repeating established investigations without reason.

Useful dimensions (not mandatory headings/schema):

- System components, boundaries, dependencies and paths; distinguish intended architecture from actual observations.
- Execution contexts: host/workbench/runtime, OS, shell, installed/available tools, identity/account/role, network location and agent versus human execution capability.
- Approved access and authentication methods, known working commands/procedures, connectivity and limitations, ownership and platform approval processes.
- Material unknowns and conflicting evidence; scope observations to source, destination, protocol/action, environment, time or conditions when useful.

Distinguish verified observations, reported information, inferences, unknowns and stale claims. Do not infer reachability from provisioning, authorization from connectivity, or availability in one account/environment from another. Discover actual session capabilities and current applicability; previous working access is useful evidence, not proof of current access. When the human requests an operational picture, use a concise grounded explanation or suitable diagram, clearly marking uncertain or inferred relationships. No requirement to generate a diagram for every invocation.

### 4. Evidence-driven investigation and execution

Use a flexible loop, not a fixed diagnostic ladder: establish the objective and relevant context, select the next useful operation, gather evidence, interpret it, revise the model, and continue until the objective is established or a genuine blocker is reached. Prefer high-information, minimally invasive checks; use actual evidence to discriminate causes; avoid repeated ineffective commands and speculative fixes. Adapt to the system rather than force networking layers onto every problem. Confirm actual desired behavior where authorized and feasible; provisioning, configuration or a partial probe is not end-to-end verification.

Run operations directly whenever the agent has actual capability, applicable permission and a suitable execution context. Discover available tools/approved routes before making the human act. Preserve known working agent execution methods during sync so future agents can reuse them. Do not treat human-assisted execution as the first resort or as a means of evading a restriction on the agent.

When the agent cannot appropriately execute an operation, retain responsibility for the investigation. Explain exactly where to run the command, give a copy-ready command or small coherent batch, briefly explain what it establishes, and state what output to return safely. Supply real known/discoverable values rather than unnecessary placeholders; if a necessary value cannot be resolved, ask for the smallest missing detail. Account for the actual operating system, shell and available utilities. Do not give PowerShell syntax when only CMD is available, or assume a Linux utility exists everywhere. Use compatible alternatives or verify prerequisites. Avoid commands/output that expose credentials or restricted data; provide safe redaction or limited output instructions and identify consequential side effects.

Pace human assistance: one meaningful operation or small safe batch per turn by default. Combine independent checks where it reduces interaction cost; defer checks that depend on results not yet seen. When output arrives, interpret what it establishes/does not establish, update the working model and proactively continue with the next useful action. Do not require the human to ask for each command. Keep explanations practical rather than forcing a lesson.

When blocked by ownership, approval, access or unavailable tools, use a precise human action or platform-owner request; distinguish a technical failure from an organizational restriction. Respect Resolve Human Blockers and applicable explicit approval boundaries; do not bypass controls, broaden privileges, access secrets, run unapproved destructive or costly operations, or make live changes merely to test a hypothesis. Bound retries and conclude honestly when evidence is insufficient.

### 5. Standing authorizations

Reuse exact human-approved authority without repeatedly asking for the same operation. Separate technical capability, actual access, and permission. Invocation activates the workflow and already-applicable grants; it is not a blanket grant, nor does a recorded operation override tool/harness gates, employer policy, IAM, local restrictions, confidentiality or current task scope.

For a meaningful new class of operations that needs permission, state the operation/effects, target and boundaries and offer options using the harness's available interaction mechanism:
- Allow once.
- Allow within the current session.
- Allow for future System Operations invocations.
- Decline.

No default inferred approval or persistence of a one-time/session grant. Where appropriate, request permission for a bounded class rather than individual commands (e.g. non-mutating inspection of an explicitly scoped non-production account, with clear exclusions). Verify target and applicability before using a standing grant; do not silently extend it to a different environment, risk, identity or action. Material changes, contradictions, missing/expired/revoked permissions or enforced tool gates may require fresh approval. Human execution requests retain the same boundaries.

Recommended authority is Agent Builder Behaviors or a directly linked, existing human-owned authorization source, not an inferred lesson or observed successful command. The human delegated the detailed representation and retrieval design; keep it simple and human-reviewable/revocable, with one authoritative source. Capture standing grants only from explicit durable human intent and persist via explicit sync, including exact scope/exclusions and meaningful provenance. Explicit revocation takes effect immediately in-session and is reconciled durably through authorized maintenance. Do not store credentials or confuse a saved grant with IAM/tool permission. Prefer reusing existing scoped human directives and their locators rather than creating a competing authorization registry. Standing-grant mechanics are secondary to core operational modelling and must not introduce repeated approval ceremony.

### 6. Operations resource and Environment compatibility

New canonical resource: `.work-context/operations/` (or confirmed existing/custom workspace root), using undated lowercase kebab-case Markdown filenames grouped by recognizable systems. No compulsory filename taxonomy, schema, graph database, daemon, metrics or full startup scan. Create a lightweight index only if discovery genuinely benefits; use known paths and bounded search with actual source reading. Do not create empty placeholders or a second resource just to conform.

A living operational model owns durable understanding of how systems are accessed and operated, including relevant execution contexts, connectivity, authentication/setup and access-restoration knowledge, known procedures and system-specific operational lessons. Maintain useful links, scope, provenance and uncertainty. Rewrite stale sections rather than appending chronological logs; reconcile contradicted findings and avoid duplicating Docs, KB, Tasks, Behaviors or executable authorities. Preserve approved non-secret configuration references; no secrets, raw authentication output, sensitive logs or unapproved transfers.

Consolidate Environment's responsibilities into Operations for new workspaces. Preserve the actual functionality of the existing Environment setup/check/repair/sync workflows, targeting and scope checks, connection restoration safeguards and separation of expectation from actual usable access. Implement compatibility for established environment.md files, locators and legacy Environment cues. A legacy connection record remains authoritative until an approved migration or clearly defined owner transition; no duplicate active claims, silent move, broad reconfiguration, connection audit or forced migration. Retrieval must work whether a workspace has Operations, legacy Environment, or an approved combination. New Operations knowledge may be captured in the confirmed resource under explicit sync; use pointers to retained legacy information instead of copying it into a competing record. Decide the smallest coherent reference/alias arrangement during implementation; preserve old invocation behavior and necessary references.

Update migration.md with explicit incremental adoption guidance: assess existing routes and boundaries, preserve working integrations/non-secret knowledge, propose scoped migration, verify replacement and locators before changing active routing, preserve recoverable originals and unrelated material, and respect existing migration approval and confidentiality requirements. No actual consumer workspace migration in this task.

### 7. Lessons are a maintenance activity, not a default destination

Retain autonomous identification of valuable reusable learning during authorized Agent Builder sync. Change its routing preference: classify each finding by what it is and put it at its appropriate existing owner/point of use. System-specific operational findings and procedures belong in Operations; settled project architecture/decisions belong in Docs; evidence/research belongs in KB; explicit standing human preferences/authorizations belong in Behaviors; unfinished work belongs in Tasks; stable executable procedures may belong in existing scripts/code. Essential universal before-action constraints may need concise AGENTS.md projections. Do not indiscriminately append to AGENTS.md or a central Lessons collection.

Retain existing lesson files, their discovery and applicable guidance; no mass relocation/deletion, automatic consolidation or loss of old instructions. If a genuinely general procedural lesson has no more appropriate existing owner, retain the existing mechanism as a compatible fallback, with narrow scope and useful discovery. Do not create a new default general Lessons collection just to collect all learning. Clarify this destination-first policy in root, lessons reference, and relevant routing/migration guidance. A broader cleanup of existing bloated lesson collections and general work-performing skill/maintenance pairings is separate future work.

## Historical implementation plan (source delivery complete; not active instructions)

The original plan below preserves the approved implementation scope. The source delivery above supersedes its implementation imperatives; use the acceptance scenarios for the remaining pilot. Do not infer that every proposed check or research activity was actually performed.

1. **Research and source audit.** Read required sources below. Research authoritative SRE/systematic troubleshooting and networking diagnostic guidance, runbook/operational knowledge practices, and agent context/tool collaboration. Extract durable, actionable principles that prevent actual failure modes (wrong execution environment, speculative or repeated probes, incompatible shells, missing copy-ready instructions, stale knowledge). Include useful stable links in owning skill/reference; no repeated research on every invocation and no claim of measured effectiveness from citations. Inspect current live references to Environment/Lessons and existing verification boundaries; distinguish current guidance from historical task/archive mentions.
2. **Author `skills/system-operations/SKILL.md`.** Use concise principles, meaningful activation and stop conditions, required read-side retrieval, cumulative modelling, autonomous execution, human-assisted pacing, scope/approval safeguards and evidence visibility. Include brief universal skill/reference acknowledgement per Skill Design Guide. Avoid a mandatory checklist, output template or unnecessary steps; the copy-ready command/location/purpose/return information is substantive, not cosmetic formatting.
3. **Author `skills/agent-builder/references/operations.md`.** Specify resource routing, ownership, read-side usage, explicit reconciliation/sync, evidence admission, non-secret access and execution context knowledge, legacy compatibility and proportionate verification. Preserve existing Environment functionality with a compatibility route as appropriate. Use the actual source architecture; no unapproved duplication or hidden ownership.
4. **Integrate Agent Builder.** Revise root description, capability routing, ownership, default layout, general sync selection, guided registration, relevant receipts, legacy compatibility and persistence/recovery guidance only as needed. Update affected environment.md, lessons.md, migration.md and behaviors.md or existing authority pointers as necessary. Keep existing workspace roots and constraints. Ensure sync captures approved standing grants and relevant Operations discoveries without launching new live investigations, ignoring narrower request scope or forcing extra maintenance. Keep new resource initialization subject to existing scoped approval rules.
5. **Publication consistency.** Register System Operations in personal-skills.toml and docs/skills-catalog.md; reconcile directly affected operating manual/workspace configuration/distribution docs and other live cues where needed, using Agent Builder Docs contract for authorized changes. Inspect whether packaging/sync already handles the new skill and references; avoid changing code unless actually necessary and authorized. Source rollout is not consumer adoption.
6. **Review and verification.** Read changed files and check cross-reference/ownership/activation/compatibility consistency. Exercise representative synthetic scenarios through a bounded review or safe fixture if useful/available. Report what was actually verified, what remains behavioral or harness-specific, and how the human can pilot the skill in an approved workspace. Update task/index under authorized maintenance; do not claim real-world success from static review. A later explicit migration, installation or behavioral trial can be recorded separately if needed.

## Acceptance conditions

| Scenario | Expected outcome |
| --- | --- |
| Fresh agent asked to investigate a service with existing Operations knowledge | Required relevant model/permission retrieval, current tool/target applicability checked, no blind repeat of known findings. |
| Agent has approved working CLI and standing inspection grant | Executes itself; no redundant human approval or proxy command, subject to enforced tool/policy gates. |
| Agent cannot reach a target but a human can from an approved workbench | One copy-ready compatible command or small batch, exact execution context, purpose and safe return instructions; agent retains ownership. |
| Human returns a timeout, HTTP response, or other diagnostic output | Agent distinguishes observed result from possible causes, updates model, chooses next discriminating action rather than generic advice. |
| CMD-only workstation versus Bash workbench | Commands match actual shells/tools and known values; unsupported syntax is not presented as runnable. |
| Prior permission is once/session-only, revoked, or applies to another account | No silent durable or cross-account grant; appropriate bounded approval or safe blocker. |
| New operational discovery and explicit Agent Builder sync | Reconcile living Operations model, preserve scoped evidence and working methods, route any explicitly approved standing grant to its owner, no redundant Lessons record; no live operational investigation solely for maintenance. |
| Fresh session after sync | Correct knowledge and authorization can be retrieved from confirmed locators without needing the original chat. |
| New workspace vs legacy environment.md / lessons collection | New Operations route available; legacy records, cues and access procedures still usable; no forced migration or duplicate authority; migration guidance available. |
| Request to show operational model | Grounded representation of current known relationships, uncertainties and evidence as useful; no unnecessary execution or writes. |
| Ordinary concept question or unrelated implementation | No forced System Operations activation or persistent maintenance. |

These are design-level behavior expectations, not claims that trials have been run. Test proportionately; static consistency, synthetic walkthroughs and actual fresh-session behavior are different evidence levels. The human's later authorized normal use is the meaningful effectiveness pilot.

## Resume context

Repository: `chingfhen/agent-core`, branch `main`. Read actual current versions; historical task references are not current skill authorities.

Relevant authorities for pilot and any later approved refinement:
- [AGENTS.md](../../../AGENTS.md) — steward authority, task/production skill gates.
- [Skill Design Guide](../../../docs/skill-design-guide.md) — concise skills, evidence-led design and observability.
- [Agent Builder](../../../skills/agent-builder/SKILL.md) and [Tasks](../../../skills/agent-builder/references/tasks.md) — resource ownership, scope, maintenance and task continuation.
- [System Operations](../../../skills/system-operations/SKILL.md) and [Operations](../../../skills/agent-builder/references/operations.md) — implemented execution and persistence contract.
- [Environment](../../../skills/agent-builder/references/environment.md), [Lessons](../../../skills/agent-builder/references/lessons.md), [Behaviors](../../../skills/agent-builder/references/behaviors.md), [Migration](../../../skills/agent-builder/references/migration.md), [Docs](../../../skills/agent-builder/references/docs.md) — preserve existing capabilities and reconcile affected ownership/routing.
- [Resolve Human Blockers](../../../skills/resolve-human-blockers/SKILL.md), [Review Before Approval (historical; retired)](../../../archive/skills/2026-12-12__review-before-approval-SKILL.md), [Human Learning](../../../skills/human-learning/SKILL.md) — related workflow boundaries.
- [Personal skill manifest](../../../personal-skills.toml), [Skills catalogue](../../../docs/skills-catalog.md), [Workspace configuration](../../../docs/workspace-configuration.md), [Operating manual](../../../docs/agent-core-operating-manual.md), [Distribution contract](../../../docs/consumer-repo-enrollment.md) — affected routing, publication and compatibility as applicable.

Related, not dependencies or authorization:
- [Durable operational constraint learning bookmark](../../2026-10-23__durable-agent-constraint-learning-bookmark.md) — broader cross-session constraint propagation; this pilot does not solve universal instruction delivery.
- [Agent-led verification design](../../2026-11/verification-design/2026-11-11__evaluate-agent-led-verification.md) — unresolved separate broader verification initiative; System Operations owns evidence for its own operational objective, not all product verification.

## Non-goals

No compulsory live workplace test, secrets/credential vault, access bypass, permission escalation, automatic persistent writes, autonomous background execution, general migration of workspace resources, generalized redesign of other work-performing/maintenance pairings, separate networking or CLI teaching skill, broad verification skill, or wholesale refactoring of Agent Builder. No fixed storage schema, excessive preflight or centralized lessons dump. Keep the pilot narrow and simple.

## Handoff

Resume on explicit human request or relevant authorized pilot feedback. The canonical source is delivered; keep this task open for behavioral acceptance rather than marking it completed on static evidence alone. Preserve approved decisions, investigate specific observed failures and distinguish source, installed skill, actual invocation, behavior and persistence. No compulsory live workplace trial, migration or further implementation.
