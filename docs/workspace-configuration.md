---
title: Workspace Configuration
description: Current persistent-workspace routing, continuity, maintenance and migration contract.
updated: 2026-12-31
---

# Workspace Configuration

## Read First

- For project onboarding and everyday requests, start with the [Agent Builder User Guide](agent-builder-user-guide.md).

- [Agent Builder Sync](../skills/agent-builder-sync/SKILL.md) is the standalone canonical workspace maintenance skill; the former agent-builder skill is archived. [Agent Builder Retrieve](../skills/agent-builder-retrieve/SKILL.md) is the independent read-side skill. Its [approved design](agent-builder-design.md) preserves the rationale; individual references own detailed procedures. Source integration and manifest selection are complete; actual harness behavior and workspace adoption are not established by publication.
- Use the [framework](agent-builder-design.md) for routing and authority. Preserve one managed AGENT BUILDER block for new setups, existing owner blocks and independent restrictions. No employer-to-personal transfer. CLI skill publication does not maintain workspace context.
- Previous independent resource skills remain unselected historical comparison/rollback source. Retired names are historical references; use current Retrieve/Sync routing. Reconcile obsolete live cues during authorized migration, preserving established paths and gates. Existing workspaces are not automatically migrated.
- Git Workflow and Learning Notebook retain their own independent instruction ownership, caller-specific gates and procedures.

## Skill-Owned Guidance

### Guidance admission

One canonical editable workspace AGENTS.md, with one Agent Builder-managed block when adopted. Confirm workspace scope with the human; do not infer it from cwd, Git root, repository or harness. Keep essential before-action constraints, resource locators, concise activation cues and essential universal behavior projections. Routine lessons and detailed retrieval/maintenance procedures live outside AGENTS.md. Read relevant docs, actual tasks/evidence, KB records and relevant active/retired artifacts, applicable behaviors/lessons existing scripts and relevant external access knowledge proactively when useful; no maintenance activation is required for recall or compatible routine Python use. A found path is not proof of actual harness loading. Read-only discovery grants no write or execution authority.

### Interactive capture and deferred offline memory maintenance

Human-triggered maintenance selects the smallest useful changes from the current working set and directly affected authorities. Task references are selectively retained, not all matching sources; KB is append-biased, and historical records need no routine reconciliation. Normal is default; explicit Quick mode focuses on current evidence and essential checks, without weakening permissions or required outcomes. The root skill owns the canonical capability nouns. Todo is an explicit opt-in maintenance capability. Session Handoff independently owns the human-facing next steps and next-agent prompt. Capture reusable agent-facing records with provenance and uncertainty; retain selected originals, no automatic inbox cleanup or new synthesis layer. Legacy knowledge pages remain readable, with consequential claims checked against evidence. Managed artifact creation/update/retirement/restoration requires explicit intent. Retirement moves selected artifacts to searchable retired/; the root links its index and lists active managed artifacts only. No routine retired-artifact updates. Offline reflection/dreaming remains deferred; no background sync or worker launch is implied. The [memory pilot](memory-pilot.md) is independent.

### Ownership and maintenance

One primary authority per claim. Tasks own saved state, docs accepted project meaning, KB records reusable evidence, Operations living systems and verified procedures, scripts deterministic utilities, Python recipes reproducibility. Actual code, tests and observations establish implementation. Respect independent owners. Keep explicit human intent at its applicable authority; prefer existing grant sources. Explicit withdrawal stops use immediately and requests narrow owner correction and verification within gates. Disclose blocked or unpublished risk. Neither cached results nor backups reinstate permission. Preserve established Behaviors, Lessons and Environment owners.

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
  permissions.md  # only if needed and approved
  operations/<system>.md
  scripts/index.md
  python/<purpose>/
  .agents/skills/<name>/SKILL.md  # approved managed packages only
  repos/<checkout>/  # independent Git, excluded from workspace Git
```

Use projects/<project>/ from the first project. Add peers, not a relocation. No empty collections or competing indexes required. Preserve uppercase INDEX.md, legacy paths, independent skills and existing archive/knowledge-base and notebook locations. Record verified aliases, repository identity, role and durable checkout paths in routing; zero, many or shared repos are valid. Resolve shared checkouts by subject, not cwd. Registration grants no mutation or transfer authority.

## Optional portable global context

Agent Core owns the compact [portable workflow contribution](../global-context.md). It contains no environment-specific paths or personal knowledge. Workspace Infra adopts it from verified canonical main on Sprites 2; standalone native skills-only sync remains unchanged. Preserve project instructions and user-owned settings; verify real fresh-session behavior separately.

## Task Continuity and Deliverables

Retrieve owns next-action preflight; execution and completion do not save. On human-requested Sync the root covers routine checkpoints. Use [tasks.md](../skills/agent-builder-sync/references/tasks.md) for creation, substantial authoring and lifecycle. One stable file per independently resumable thread, including discussions. Keep Current and action-specific Required/Conditional Resume context first. The unfinished index preserves priority, state and next action/re-entry; closed files stay discoverable. Select Brief/Standard/Detailed as useful. Neither a plan nor priority grants authority.

### Resume context

Use known task or index then bounded search across dates and aliases; read the actual task and required sources, verify consequential live state and reconcile stale instructions. Recommend next task when several meaningful tracks exist. Preserve goal, constraints, rationale, evidence, blockers and next permitted action. An inaccessible required source is a readiness gap; status orientation stays read-only.

## Coordinated Handoff and Closeout

Pause alone stops. Bare handoff briefs read-only, without persistent helper state. Explicit Sync plus handoff saves within scope, verifies actual results and then briefs once with essential inaccessible differences. Explicit closeout preserves unfinished obligations; close Completed only with required verification. “Task only” includes necessary navigation, subject to local gates. No implicit execution, delegation or migration. Explicit Sync includes routine scoped context publication only to established authorized personal context destinations; see the [Sync contract](../skills/agent-builder-sync/SKILL.md) for authority and verification.

## Optional human-facing aids

[Todo](../skills/agent-builder-sync/references/todo.md) maintains a confirmed stable Markdown list with Human / Agent / Waiting headings only on a Todo request. Tasks remain authoritative for detailed execution and permissions; small standalone actions need no task. Do not create or refresh a list automatically or require a new workspace guidance block.

[Session Handoff](../skills/session-handoff/SKILL.md) produces both human-readable next steps and a copy-ready continuation prompt on request, after any requested maintenance. It is read-only and works with or without Agent Builder; Sync-only maintenance retains its short resume cue.

## Operational Lessons

Use [behaviors.md](../skills/agent-builder-sync/references/behaviors.md) for explicitly requested persistent preferences and [lessons.md](../skills/agent-builder-sync/references/lessons.md) for evidence-based operational learning. Admit useful behavior-changing knowledge, choose the smallest intervention, check applicability/interference and preserve no-change outcomes. Do not invent human-owned permissions or strategic choices. Essential universal rules appear in guidance as concise consistent projections; conditional detail stays in its authority. Scripts have a separate human-triggered stewardship boundary.

[System Operations](../skills/system-operations/SKILL.md) owns operational discovery, evidence-driven investigation and execution; on invocation it must consult relevant operational knowledge and applicable standing authorizations. [Operations](../skills/agent-builder-sync/references/operations.md) owns durable reconciliation via explicit Agent Builder sync, not new live investigations. New default is `operations/` with system-oriented Markdown; established [Environment](../skills/agent-builder-sync/references/environment.md) records/cues remain usable until approved migration. Setup/check/repair/sync environment remain supported. Known access is not proof of current capability or permission. General agent learning may use compartmentalized lessons/; other learning goes to its natural owner, not AGENTS.md. No automatic writes, credentials, forced migration, startup audit or provisioning framework.

## Optional Setup and Invocation

Setup and registration are explicit requests, not per-session preflight. Select actual harness and verify guidance loading on fresh entry points. Routine compatible Python execution follows confirmed guidance and exact selected interpreter; load [python.md](../skills/agent-builder-sync/references/python.md) when maintenance, missing guidance or incompatibility requires it. Protect independent team environments, verify runtime, and never silently fall back.

Git persistence and recovery are optional explicit requests. Default-deny allowlist assistance must review actual candidate/index paths, nested repositories, overrides, secrets and generated state; ignore rules are not security controls. Local storage, history and remote transfer are separate decisions. Prefer the real workspace-root AGENTS.md as sole editable authority. Indirection requires proven compatibility and approval. Preserve employer boundaries; sync must not configure workspace Git, backup, global guidance or credentials. Verify actual fresh-session loading and recovery before making strong claims.

## Adoption and recovery

Check reader comprehension, writer fidelity and caller effects independently on the affected path. Follow the [compatibility contract](agent-builder-design.md#compatibility-and-upgrades) and [operating manual](agent-core-operating-manual.md#set-up-or-refresh-a-workspace). Existing workspaces need no conversion for compatible use. Protect unpublished edits, credentials and current restrictions during recovery.

## Related

- [Operating manual](agent-core-operating-manual.md)
- [Skill design guide](skill-design-guide.md)
- [Distribution and migration](consumer-repo-enrollment.md)
- [Approved design](agent-builder-design.md)
