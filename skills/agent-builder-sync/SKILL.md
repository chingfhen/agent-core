---
name: agent-builder-sync
description: Maintain a persistent workspace agent's durable project and personal context. Use for setup, established-workspace migration, explicit Git persistence or recovery assistance, project or repository registration, human-triggered tasks/docs/KB (including managed artifact retirement/restoration)/behavior/lessons/scripts/operations maintenance, handoff or closeout, explicitly requested todo or next prompt, saved-task execution, Python environment maintenance, and Operations and legacy Environment access setup/check/repair/sync. Select the relevant references; ordinary context discovery and use do not require this skill. Replaces legacy project-task, project-docs, knowledge-base/inbox, agent-lessons, scripts, Python and workspace-setup workflows.
disable-model-invocation: false
---

# Agent Builder Sync

This skill is the standalone maintenance implementation. Use agent-builder-retrieve (human or agent initiated) for substantive read-side discovery when useful; ordinary targeted reads remain valid. No autonomous general sync. A bare explicit Sync invocation is a general maintenance cue, bounded by the current work and local gates. Interpret legacy agent-builder wording in saved guidance or requests as a cue for this skill, not a dependency on an installed legacy skill. Existing explicitly requested capabilities and the scoped Python maintenance exception remain available. Context sync is distinct from the agent-core CLI publication command.

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

## Job and boundaries

Maintain the durable operating context and reusable execution capabilities of a persistent agent attached to a human-selected workspace, independent of model, harness, current directory or Git root. A project is a coherent undertaking (including non-coding work); it may span zero or multiple repositories. A repository can serve several explicitly associated projects or have several checkouts. Confirm identity, responsibility and location independently. Registration grants neither access nor mutation authority.

The human owns workspace/confidentiality boundaries, new project identity, new resource initialization, consequential project decisions, explicit persistent preferences, maintenance timing and external action permissions. The agent owns relevant discovery, filing, ordinary organization, selection of maintenance capabilities, evidence-based integration and proportionate verification within established scope. Preserve narrower repository, employer, backend and user gates. Do not treat a skill invocation, saved task, discovered resource or prior permission as blanket authorization.

Ordinary learning, design, implementation, delegation, Git delivery and other work-performing skills retain their jobs. Agent Builder maintains the context that makes their work portable and informed; it does not replace them.

## Resource ownership and conventions

The shared conceptual model (ontology) consists of the entities, relationships, ownership and constraints defined by this root and the applicable references. Capability nouns name maintenance interfaces; workspace projects, tasks and other records are instances, not changes to that model. Use the shared definitions to resolve cross-resource ambiguity: a task's execution state is not settled project meaning, a KB finding is not automatically an accepted decision or instruction, and expected service access is not actual access or permission. Derive project-specific domain meaning from the relevant canonical docs and executable authorities; treat tasks and KB as evidence of appropriate scope, not automatic authority. Ordinary maintenance needs no separate ontology resource, procedure or development-document lookup.

One primary authority per durable claim. Link or state a concise consequence elsewhere, rather than maintaining competing explanations.

| Resource | Authority |
| --- | --- |
| AGENTS.md | Standing entry point: essential before-action constraints, universal behavior projections and resource routing |
| Behaviors | Explicit human-directed persistent preferences, instructions and scoped standing authorizations |
| Lessons | Curated general agent learning without a better owner; lesson identification is a maintenance activity, not a default storage destination |
| Project tasks | Unfinished execution memory, actual verification/permission state and next permitted actions |
| Project docs | Settled project meaning, intended architecture and rationale |
| KB records | Agent-facing reusable understanding, findings and evidence |
| Managed artifacts | Explicitly requested purpose-specific human-facing deliverables |
| Retired artifacts | Former managed artifacts, preserved for selective KB retrieval; no routine maintenance |
| Archive | Originals |
| Scripts | Reusable deterministic utilities |
| Python recipes | Reproducible purpose environments |
| Operations | Living operational models, execution contexts, access/setup/use knowledge, procedures and system-specific lessons; includes legacy Environment knowledge at its confirmed owner |
| Code, tests, config, runtime evidence | Actual implementation claims within their respective scopes |

New preferred layout: dedicated context workspace root, independent of managed codebases; Git-track approved context only when authorized. No extra context parent. Preserve legacy .work-context/ and other configured roots.

    <workspace>/
      AGENTS.md
      projects/<project>/tasks/index.md
      projects/<project>/tasks/YYYY-MM/<workstream>/YYYY-MM-DD--description.md
      projects/<project>/docs/
      knowledge-base/index.md
      knowledge-base/records/YYYY-MM/index.md
      knowledge-base/records/YYYY-MM/<topic>/YYYY-MM-DD--description.md
      knowledge-base/managed/YYYY-MM-DD--description.md
      knowledge-base/retired/index.md
      knowledge-base/retired/YYYY-MM-DD--description.md
      archive/YYYY-MM/<original-filename>
      behaviors.md
      scripts/index.md
      scripts/<domain>/<verb-noun>.py
      python/<purpose>/
      operations/<system>.md
      lessons/index.md
      lessons/<topic>.md
      repos/<checkout>/  # independent Git, excluded from workspace Git

Use lowercase kebab-case for new project, workstream, topic, purpose and undated document names; new dated Markdown filenames use creation/capture dates and double hyphens. New indexes are lowercase index.md. Preserve established locations, filenames, uppercase INDEX.md and legacy path bases, remote locators and custom roots. Do not mass rename, create competing indexes or require empty folders, a global task dashboard or registry. No new KB synthesis layer or inbox staging workflow. Existing material remains intact pending authorized transition.

## Setup and registration

For explicit setup, project/repository registration or guidance changes, read [workspace.md](references/workspace.md). Confirm identity and scope independently of cwd/Git root; initialize new resources only with approval. Registration grants neither access nor mutation authority.

## Resolve context and resources

Resolve each affected resource independently: explicit one-operation destination, then confirmed applicable routing; if unconfigured, inspect a bounded plausible existing resource and confirm identity/ownership from content and guidance. Read-only discovery may use a verified compatible resource without saving configuration; authorized maintenance may register it under workspace.md. If none exists, propose the conventional location and obtain initialization approval. An inaccessible configured destination is not unconfigured. Preserve path bases, ref/backend semantics and independent instructions. For substantive prior-context discovery use agent-builder-retrieve (or ordinary targeted reads); do not restart retrieval on sync when the working context is sufficient.

## Continuity and project orientation

Read-side orientation is owned by agent-builder-retrieve; ordinary targeted lookup remains valid. For saved-task execution load [tasks.md](references/tasks.md), actual task and required context; reconcile current state, permission and next action. A continuation request is not blanket implementation approval.

## Activation and routing

This skill replaces the former `manage-project-tasks`, `maintain-project-docs`, `maintain-knowledge-base`, `improve-agent-workflows`, `project-scripts`, `run-and-manage-python` and `workspace-setup` skills. Treat those names (and earlier project-tasks, project-docs, knowledge-base, agent-lessons and manage-python-env names) in saved tasks, human requests or legacy guidance as cues to the corresponding reference or root procedure, not a reason to load an obsolete skill or bypass stricter local gates. Retain confirmed legacy paths and scope. If a legacy instruction explicitly requires Python safety checks, honor the checks; only the ordinary mandatory skill-load rule changes. A request to process an inbox uses selected-source capture, not automatic cleanup.

A human maintenance request authorizes a bounded pass over directly relevant context, subject to local restrictions. The named capability is primary, not necessarily exclusive; explicit limits (e.g. docs only, task only, read-only) prevail. Select additional modules only when their outputs materially help. Load this root and actually read each applicable reference before its maintenance procedure. Do not run every module, require the human to file individual findings or recursively start handoffs. Merely asking to load this skill without maintenance intent does not authorize writes.

The following stable capability nouns are the human-facing vocabulary. Recognize natural aliases and combinations (e.g. "sync tasks, docs and KB"); named capabilities are primary, and "only" restricts scope. The table is authoritative for routing, not a mandatory checklist.

| Canonical noun | Example cue | Procedure |
| --- | --- | --- |
| Tasks | Sync tasks / manage or execute a saved task | [tasks.md](references/tasks.md) |
| Docs | Sync docs / maintain documentation | [docs.md](references/docs.md) |
| KB | Sync KB / capture / process, clear or sweep inbox (legacy cue) | [knowledge-base.md](references/knowledge-base.md) |
| Managed artifacts | Create, update, retire or restore a managed artifact (explicit) | [knowledge-base.md](references/knowledge-base.md) |
| Archive | Capture selected archive originals | [knowledge-base.md](references/knowledge-base.md) |
| Behaviors | Remember, update or clear a standing behavior | [behaviors.md](references/behaviors.md) |
| Lessons | Capture agent lessons / learn from this session; route useful learning to its appropriate owner | [lessons.md](references/lessons.md) |
| Scripts | Make a repeatable personal script / script maintenance | [scripts.md](references/scripts.md) |
| Python environments | Create, change, sync or repair a purpose environment | [python.md](references/python.md) |
| Operations | Sync operations; setup/check/repair/sync environment (legacy access subset) | [operations.md](references/operations.md); [environment.md](references/environment.md) for legacy compatibility |
| Workspace | Set up agent / register project or repository / update routing | [workspace.md](references/workspace.md) |
| Persistence | Set up Git persistence / help configure workspace allowlist | [workspace.md](references/workspace.md) (explicit request only) |
| Recovery | Recover agent workspace or instruction loading | [workspace.md](references/workspace.md) (explicit request only) |
| Migration | Assess or migrate an established agent | [migration.md](references/migration.md); scoped human approval before migration |
| Todo | Update my todo / show my todo | [todo.md](references/todo.md) (opt-in) |
| Next prompt | Give me the next prompt / prompt for the next agent | [next-prompt.md](references/next-prompt.md) (opt-in) |

General sync, handoff and closeout are coordinating operations, not additional resource nouns. Use tasks.md for task handoff/closeout and other justified references. Todo and Next prompt are optional capabilities: read their reference only when the human requests that capability; never auto-refresh a todo (even an existing one) or generate a next prompt on generic sync, routine checkpoints, setup, migration or ordinary handoff. A normal handoff still returns its short resume cue. A next-prompt-only request is read-only; combined with sync, generate it after requested maintenance. A todo-only request does not authorize unrelated maintenance. Respect existing explicit-intent and approval gates for all other capabilities.

### Maintenance modes

- **Normal (default):** select the useful maintenance work within the actual request, retrieve additional context when it materially improves the outcome, and verify proportionately.
- **Quick (explicit, e.g. "quick sync" or "quick sync tasks and docs"):** prioritize a fast finish. Use current conversation, existing evidence and known affected destinations first. Save obvious material changes; skip optional discovery, historical reconciliation, broader hygiene, speculative improvements and redundant checks. Read required references and directly affected sources, perform requested capabilities and essential permission, fidelity, consistency and verification checks. If a required action cannot safely finish quickly, complete what is safe and report the specific remaining work; never silently omit a required outcome or claim completion. Do not lower the quality of an affected task or weaken any gate.

Modes are request-scoped, not persistent. Quick is never inferred from a short conversation; the human explicitly requests it. No separate deep mode: honor an expressly requested thorough review within its scope. Task authoring depth (Brief/Standard/Detailed) remains independent. Neither mode creates write authority or triggers opt-in capabilities.

Clear human intent to remember, change or remove a persistent behavior is a maintenance cue; a future-invocation grant or revocation made during System Operations takes effect within applicable current scope but is saved only on explicit maintenance (general sync or a scoped permission maintenance request), not automatically; an ordinary preference statement about the current task is not. Review-only requests do not authorize edits. If a cue mixes explicit persistent intent with operational learning, choose both references only as needed. Ordinary work and read-side retrieval do not trigger automatic context maintenance. Explicit standing permissions can establish scoped boundaries; otherwise wait for the human cue. Executing an authorized saved task may include that task's checkpoint/index bookkeeping, subject to stricter local rules, but does not imply general maintenance or implementation permission. A request to pause/handoff unfinished project work is a maintenance cue, not authorization to implement. A concrete Python maintenance need during authorized execution is a scoped exception: load root and python.md, maintain the established personal resource autonomously within its compatibility and permission boundaries, then complete the workload. Routine compatible Python environment use is not maintenance. System Operations owns ordinary operational discovery, execution and necessary in-scope access diagnosis/restoration; no maintenance invocation or automatic persistence is needed. Load operations.md for explicit Operations maintenance or requested legacy Environment setup/check/repair/sync; a check is read-only. General sync selects Operations for directly relevant durable findings and selects the permission owner for explicit pending standing grants when within scope. It does not launch new diagnostics, audit connections, or perform setup merely to save context. Script stewardship retains human-triggered timing; ordinary temporary scripts and reuse are execution, not durable collection maintenance. No automatic purpose deletion. No continuous audit, background sync, automatic worker launch, spending, destructive action, relocation, external transfer, commit/push, publication or deployment is implied. Respect explicit backend save boundaries.

## Coordinate one maintenance pass

Maintain the current work, not the whole workspace. Start with current session outcomes and the **working set**: resources materially contributing nonredundant context to the actual objective. Search matches and merely inspected files are not the working set. Task references are the subset worth carrying forward; the maintenance set is smaller/different: resources actually needing changes plus new records and directly affected navigation. No persistent working-set manifest or formal classification. Expand beyond known context only for a concrete reason (e.g. find the directly affected canonical owner or correct a known consequential conflict). Do not search history to avoid creating a KB record or reconcile merely related files. Leave historical context alone unless directly necessary. A no-op is successful. Retain, replace or remove task references based on future usefulness, not everything read.

Autonomy means choosing necessary work, including doing less. Reuse available discussion, findings and verification; do not restart research, scan other resources merely to prove no change, or load references without a concrete contribution. A narrow cue needs only the relevant context and smallest useful changes. Batch related persistence when supported; reuse sufficient write/verification evidence, perform only additional checks that resolve meaningful uncertainty, and stop when the requested outcome is established. This does not relax permissions, fidelity, required navigation or safety checks.

1. Resolve affected project/resources, the actual work context, scope and applicable permissions. Identify decisions, evidence, verification, uncertainty, ongoing outcomes and potential durable improvements once. Distinguish observed, reported, inferred, approved and untested claims.
2. Determine primary authority for each material finding, including autonomously identified useful lessons. Prefer the appropriate existing owner and point of use; use compartmentalized Lessons for general agent learning, not AGENTS.md. Route system-specific operational learning to Operations. Load primary and additional justified references; select changes, not mandatory writes. Respect unresolved human-owned decisions and narrower gates. Do not manufacture a task, document or lesson to show activity.
3. Save useful supporting resources in their owned locations and verify before linking or shortening existing detail. Then reconcile affected tasks and their index, guidance entry points and other directly affected navigation as needed. Preserve essential constraints and sufficient local context if supporting persistence fails; report the exact gap. Independent safe writes may stand; retry missing steps without duplicates.
4. Verify changed surfaces and relevant cross-resource consistency, then report meaningful outcomes. Required incomplete closeout work remains pending until completed or explicitly waived. An unavailable module, source or destination is a specific limitation, not a reason to invent storage or claim success.

A lesson may autonomously introduce narrow, evidence-based operational checks and safer defaults within established authority, not new permanent human approval gates, inferred preferences, expanded permissions or changed project direction. Raise consequential proposed changes to human-owned boundaries rather than saving them as lessons. Reuse the appropriate resource owner; no recursive maintenance.

For fresh-session handoff, preserve goal, deliverables, decisions and rationale, actual progress/verification, evidence pointers, dependencies, blockers, permissions and next permitted action. Load tasks.md for a task handoff/closeout; use the actual task as the continuation brief. Reconcile stale imperatives/checklists and verify required links and index state; check that a fresh agent can identify the next permitted action without the chat. Return a short resume cue (workspace/project and exact task locator or unambiguous workstream), not another copy of the task. If the human explicitly asks for the Next prompt capability, load next-prompt.md and provide that copy-ready prompt after any requested maintenance instead of a duplicate cue. Explicit closeout evaluates relevant persistence before closure; routine completed task bookkeeping does not require a whole context pass. Keep required incomplete work pending unless explicitly waived/cancelled. A casual ending or ordinary orientation does not authorize task creation or maintenance. No worker launch or new execution is implied.

## Managed guidance and utilization

For new or changed workspace guidance read [workspace.md](references/workspace.md). Keep one small managed block of confirmed identity, scope, resource locators, activation cues and necessary before-action constraints; preserve critical behavior, Python and Operations safeguards. Do not accumulate lessons inline. Do not refresh guidance as a routine sync ritual.

## Persistence and recovery

Explicit Git persistence, instruction loading and recovery requests use [workspace.md](references/workspace.md). No implicit Git init, configuration, staging, publication, backup or migration.

## Verification and decision visibility

Verify the actual changed artifacts, claims and relevant locators proportionately; use the specialized reference's outcome checks. Do not audit unrelated surfaces by default. For consequential choices state the selected route and reason, scope/permission, material uncertainties and actual deviations. Surface a choice and reason before acting when permission or cost depends on it; otherwise at the relevant handoff. A concise ordinary response or existing receipt is sufficient; no duplicate logs or private reasoning. Use compact completion receipts: tasks created/updated/closed, docs created/updated, KB records captured/updated, lessons captured/updated, behaviors changed, managed artifacts created/updated/retired/restored, originals archived, scripts created/updated/retired, Python environments created/repaired/synced, Operations records created/updated, service access checked/restored, workspace configured/recovered/migrated, or persistence configured. Report only actual outcomes, with counts already available; omit counts otherwise and do no extra work for receipts. Include locators needed for continuation or inspection, material gaps, actual verification and meaningful no-change outcomes. Distinguish proposed from saved, verified content from demonstrated behavior, and complete from partial success. Static checks do not establish fresh-session invocation/compliance. Publication and actual workspace adoption are distinct; report unverified harness behavior and preserve the option to roll back. Do not migrate existing workspace guidance or resources without explicit approval.
