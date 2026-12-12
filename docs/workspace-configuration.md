---
title: Workspace Configuration
description: Current persistent-workspace routing, continuity, maintenance and migration contract.
updated: 2026-12-12
---

# Workspace Configuration

## Read First

- [Agent Builder Sync](../skills/agent-builder-sync/SKILL.md) is the standalone canonical workspace maintenance skill; the former agent-builder skill is archived. [Agent Builder Retrieve](../skills/agent-builder-retrieve/SKILL.md) is the independent read-side skill. Its [approved design](agent-builder-design.md) preserves the rationale; individual references own detailed procedures. Source integration and manifest selection are complete; actual harness behavior and workspace adoption are not established by publication.
- Agent Builder owns persistent workspace context. Ask to set up or refresh the agent, register a project, sync tasks/docs/KB, capture lessons, maintain scripts, a Python environment or Operations (including legacy Environment access), or hand off/close out work. It loads the relevant reference for maintenance; ordinary discovery and compatible Python utilization need no maintenance skill. Human controls timing and scope; narrower permissions prevail. It uses one managed AGENT BUILDER block for newly configured workspaces, with confirmed locators and selective utilization cues. Existing resource locations, legacy owner blocks and custom instructions remain valid until explicitly migrated; sync does not modify workspace guidance, Git configuration, or resources. Preserve employer confidentiality and do not transfer work material to personal storage.
- Previous independent resource skills remain unselected historical comparison/rollback source. Retired names are historical references; use current Retrieve/Sync routing. Reconcile obsolete live cues during authorized migration, preserving established paths and gates. Existing workspaces are not automatically migrated.
- Git Workflow and Learning Notebook retain their own independent instruction ownership, caller-specific gates and procedures.

## Skill-Owned Guidance

### Guidance admission

One canonical editable workspace AGENTS.md, with one Agent Builder-managed block when adopted. Confirm workspace scope with the human; do not infer it from cwd, Git root, repository or harness. Keep essential before-action constraints, resource locators, concise activation cues and essential universal behavior projections. Routine lessons and detailed retrieval/maintenance procedures live outside AGENTS.md. Read relevant docs, actual tasks/evidence, KB records and relevant active/retired artifacts, applicable behaviors/lessons existing scripts and relevant external access knowledge proactively when useful; no maintenance activation is required for recall or compatible routine Python use. A found path is not proof of actual harness loading. Read-only discovery grants no write or execution authority.

### Interactive capture and deferred offline memory maintenance

Human-triggered maintenance selects the smallest useful changes from the current working set and directly affected authorities. Task references are selectively retained, not all matching sources; KB is append-biased, and historical records need no routine reconciliation. Normal is default; explicit Quick mode focuses on current evidence and essential checks, without weakening permissions or required outcomes. The root skill owns the canonical capability nouns. Todo is an explicit opt-in maintenance capability. Session Handoff independently owns the human-facing next steps and next-agent prompt. Capture reusable agent-facing records with provenance and uncertainty; retain selected originals, no automatic inbox cleanup or new synthesis layer. Legacy knowledge pages remain readable, with consequential claims checked against evidence. Managed artifact creation/update/retirement/restoration requires explicit intent. Retirement moves selected artifacts to searchable retired/; the root links its index and lists active managed artifacts only. No routine retired-artifact updates. Offline reflection/dreaming remains deferred; no background sync or worker launch is implied. The [memory pilot](memory-pilot.md) is independent.

### Ownership and maintenance

One primary authority per claim. Tasks own unfinished work; docs own settled project meaning; records own reusable findings; behaviors own explicit persistent instructions and standing authorizations; lessons are identified during maintenance and routed to the appropriate owner (existing fallback topics remain usable); scripts own reusable deterministic utilities; Python recipes/pins/locks own purpose environments; Operations owns living system models, execution contexts, procedures and non-secret access/setup knowledge, with retained legacy Environment records authoritative in scope; code/config/tests and observed evidence own actual implementation claims. Independently owned repository guidance stays independent. Docs may maintain explicitly assigned guidance, subject to other owners and local restrictions.

Preserve custom wording, position and outside text. Read before mutation; refuse ambiguous/duplicate/incomplete/nested markers or unsafe paths; reconcile concurrent changes and verify scoped diffs. Existing separate owner blocks remain authoritative until explicitly approved migration. For established agents, [migration.md](../skills/agent-builder-sync/references/migration.md) guides a concise assessment and approved incremental changes. Repair functional incompatibilities first; optional block consolidation or behavior/lesson extraction may be deferred indefinitely. Compatible unselected legacy blocks may coexist with at most one Agent Builder block, without competing authority. Translate only confirmed path bases, preserve custom restrictions and remove superseded duplicate routing for selected sections together, without moving contents. Supporting persistence precedes pointers. Report partial failures, don't weaken gates.

### Resource resolution and first use

Prefer an explicit operation destination, then confirmed routing. Discover a verified compatible existing resource using bounded metadata/content; reuse without changing configuration during read-only work. Register unambiguous existing resources during authorized maintenance; obtain approval for new resource initialization and new project identity. Report inaccessible configured resources rather than inventing alternatives. New relative paths resolve from the declaring AGENTS.md; preserve legacy bases, remote locators and backends.

New preferred layout: dedicated context workspace independent of managed codebases. When authorized, its root is the context Git repository; AGENTS.md and approved root-level resources are tracked, repos/ (default, not mandatory) and all managed checkouts are excluded. External registered repositories are supported. One workspace per unrelated product by default; folder isolation is not a security sandbox. Employer-approved storage only. Existing .work-context/ and legacy layouts remain valid pending scoped migration. Context ref is independent of application branches; verify publication, freshness and concurrent changes separately.

Default proposals only:

```text
<workspace>/
  AGENTS.md
  projects/<project>/tasks/index.md
  projects/<project>/tasks/YYYY-MM/<workstream>/YYYY-MM-DD--description.md
  projects/<project>/docs/
  knowledge-base/index.md
  knowledge-base/records/YYYY-MM/index.md
  knowledge-base/managed/
  knowledge-base/retired/index.md
  archive/YYYY-MM/
  behaviors.md
  operations/<system>.md
  scripts/index.md
  python/<purpose>/
  lessons/index.md
  repos/<checkout>/  # independent Git, excluded from workspace Git
```

No empty collections or competing indexes required. Established uppercase INDEX.md, dated names, archive/knowledge-base and learning-notebook locations remain valid. Register repositories by verified identity and checkout separately; multiple repositories or no repository per project are valid. Registration grants no mutation or transfer authority.

## Task Continuity and Deliverables

Use [tasks.md](../skills/agent-builder-sync/references/tasks.md) for task maintenance and saved-task execution, not reading. One stable file per independently continuable outcome. The unfinished-work index preserves priority, state and next action/re-entry; closed files stay discoverable. Select Brief/Standard/Detailed as useful. Keep evidence, deliverables, approval and actual verification distinct; priority and a saved plan grant no implementation permission.

### Resume context

Use known task or index then bounded search across dates and aliases; read the actual task and required sources, verify consequential live state and reconcile stale instructions. Recommend next task when several meaningful tracks exist. Preserve goal, constraints, rationale, evidence, blockers and next permitted action. An inaccessible required source is a readiness gap; status orientation stays read-only.

## Coordinated Handoff and Closeout

Explicit pause/handoff/closeout authorizes bounded relevant maintenance, not launching workers, implementation, publication or migration. Load tasks.md and only justified additional references. Preserve supporting material before pointers, reconcile actual task and index, keep required incomplete work pending unless explicitly waived, and provide a short resume cue. Narrower "task only" and repository rules prevail. Routine checkpoints do not trigger a whole-context review.

## Optional human-facing aids

[Todo](../skills/agent-builder-sync/references/todo.md) maintains a confirmed stable Markdown list with Human / Agent / Waiting headings only on a Todo request. Tasks remain authoritative for detailed execution and permissions; small standalone actions need no task. Do not create or refresh a list automatically or require a new workspace guidance block.

[Session Handoff](../skills/session-handoff/SKILL.md) produces both human-readable next steps and a copy-ready continuation prompt on request, after any requested maintenance. It is read-only and works with or without Agent Builder; Sync-only maintenance retains its short resume cue.

## Operational Lessons

Use [behaviors.md](../skills/agent-builder-sync/references/behaviors.md) for explicitly requested persistent preferences and [lessons.md](../skills/agent-builder-sync/references/lessons.md) for evidence-based operational learning. Admit useful behavior-changing knowledge, choose the smallest intervention, check applicability/interference and preserve no-change outcomes. Do not invent human-owned permissions or strategic choices. Essential universal rules appear in guidance as concise consistent projections; conditional detail stays in its authority. Scripts have a separate human-triggered stewardship boundary.

[System Operations](../skills/system-operations/SKILL.md) owns operational discovery, evidence-driven investigation and execution; on invocation it must consult relevant operational knowledge and applicable standing authorizations. [Operations](../skills/agent-builder-sync/references/operations.md) owns durable reconciliation via explicit Agent Builder sync, not new live investigations. New default is `operations/` with system-oriented Markdown; established [Environment](../skills/agent-builder-sync/references/environment.md) records/cues remain usable until approved migration. Setup/check/repair/sync environment remain supported. Known access is not proof of current capability or permission. General agent learning may use compartmentalized lessons/; other learning goes to its natural owner, not AGENTS.md. No automatic writes, credentials, forced migration, startup audit or provisioning framework.

## Optional Setup and Invocation

Setup and registration are explicit requests, not per-session preflight. Select actual harness and verify guidance loading on fresh entry points. Routine compatible Python execution follows confirmed guidance and exact selected interpreter; load [python.md](../skills/agent-builder-sync/references/python.md) when maintenance, missing guidance or incompatibility requires it. Protect independent team environments, verify runtime, and never silently fall back.

Git persistence and recovery are optional explicit requests. Default-deny allowlist assistance must review actual candidate/index paths, nested repositories, overrides, secrets and generated state; ignore rules are not security controls. Local storage, history and remote transfer are separate decisions. Prefer the real workspace-root AGENTS.md as sole editable authority. Indirection requires proven compatibility and approval. Preserve employer boundaries; sync must not configure workspace Git, backup, global guidance or credentials. Verify actual fresh-session loading and recovery before making strong claims.

## Planned Agent Builder consolidation

Historical design is now delivered at source scope; see [Task 08](../tasks/2026-11/agent-builder/2026-11-25__integration-and-migration.md). The human elected controlled personal use instead of extensive synthetic validation. Runtime validation remains unperformed. Use the [operating manual](agent-core-operating-manual.md#set-up-or-refresh-a-workspace) for adoption and conflict handling; do not claim all harnesses verified.

## Related

- [Operating manual](agent-core-operating-manual.md)
- [Skill design guide](skill-design-guide.md)
- [Distribution and migration](consumer-repo-enrollment.md)
- [Approved design](agent-builder-design.md)
