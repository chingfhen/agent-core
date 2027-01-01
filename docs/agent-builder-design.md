---
title: Agent Builder — Workspace and Memory Framework
description: Approved design for continuing work, sharing knowledge and developing reusable capabilities across projects and harnesses.
updated: 2026-12-20
---

# Agent Builder — Workspace and Memory Framework

**Approved framework · 2026-12-20.** A fresh agent should be able to resume the right work, use what the workspace already knows and improve how it handles similar work next time. Routine context cost should stay small as the workspace grows. The human chooses consequential outcomes and when to save; the agent handles ordinary organization.

This page owns the integrated architecture. For onboarding and everyday use, see the [Agent Builder User Guide](agent-builder-user-guide.md). [Current architecture](#current-architecture) distinguishes delivered source from adoption.

## Current architecture

Agent Builder has exactly two skills. [Retrieve](../skills/agent-builder-retrieve/SKILL.md) finds sufficient context; [Sync](../skills/agent-builder-sync/SKILL.md) maintains durable context and reusable capabilities. The [workspace contract](workspace-configuration.md), applicable local instructions and actual skill versions govern operation today. Agent Core distributes universal skills independently of workspace maintenance.

Source implements the native Markdown/GitHub path, lean execution, human-directed saving, read-only bare handoff, targeted withdrawal and managed capability stewardship. The optional [offline helper](agent-core-operating-manual.md#offline-workspace-memory) provides local reads, scoped discovery, structural validation and guarded task/index edits. Source, publication, installation, selection, successful use and demonstrated improvement are distinct.

## Workspace and project routing

Start with the same layout for one project or many. A workspace is a human-selected boundary for sharing knowledge and capabilities. A project is a distinct undertaking, including non-coding work. Its identity survives changes of checkout, branch, harness and machine.

```text
workspace/
  AGENTS.md
  projects/
    payments/
      tasks/index.md
      tasks/YYYY-MM/<workstream>/YYYY-MM-DD--<subject>.md
      docs/
    onboarding/
      tasks/
      docs/
  knowledge-base/
  operations/
  .agents/skills/<skill-name>/SKILL.md
  scripts/
  python/
  permissions.md
  archive/
  repos/
    payments-api/
    payments-web/
    onboarding-api/
    shared-infrastructure/
  .agent-builder/
```

These are conventional locations, not a scaffold. Initialize only needed, approved resources. **Keep `projects/<project>/tasks/` and `projects/<project>/docs/` from the first project.** A second project adds a peer; nothing moves. Existing locators, including Agent Core's own `tasks/` and `docs/`, retain their meaning. Shared resources can be local or at independently confirmed backends. Keep unrelated confidentiality domains separate; never transfer employer material to personal storage.

### What AGENTS.md must tell a fresh agent

Use one small managed block in the canonical workspace `AGENTS.md` for new setups. Keep workspace identity and scope, project names/aliases, task and doc pointers, **repository identity, role and durable checkout paths**, shared resource locators, activation cues and essential before-action rules. Preserve independently owned instructions. No task summaries, skill inventory, routine lessons or second registry.

For example, the project portion of that block could read:

```markdown
## Projects
- Payments: projects/payments/tasks/index.md, projects/payments/docs/
  - API: example/payments-api at repos/payments-api/
  - Web: example/payments-web at repos/payments-web/
  - Infrastructure: example/shared-infrastructure at repos/shared-infrastructure/
- Onboarding: projects/onboarding/tasks/index.md, projects/onboarding/docs/
  - API: example/onboarding-api at repos/onboarding-api/
  - Infrastructure: example/shared-infrastructure at repos/shared-infrastructure/
```

Use actual verified identities including the host or local-only identity when registering. A project may use zero or many repositories. One repository can serve multiple projects and have several worktrees. `repos/` is a convenient default; external checkouts are valid. Task-specific branches, temporary checkouts and review state belong with the work. Check the real target, revision, working changes and applicable repo instructions before dependent action.

An explicit registration request can authorize the named project and specified setup in one decision. The agent verifies associations, chooses paths, reuses compatible resources, updates the owned pointers and checks resolution. Ask only for missing material scope or approval. Registration does not authorize cloning, changing a repo, installing tools or publishing context.

Resolve an explicit operation target first, then confirmed routing. Resolve new relative workspace paths from the declaring guidance and preserve legacy bases. A shared checkout alone cannot select a project: use the request, active task and associations; ask if materially different choices remain. When a configured source is inaccessible, report the gap rather than substituting a convenient folder. Check that guidance actually loads from the designated launch point.

See the [workspace and memory architecture brief](../tasks/2026-12/agent-builder/2026-12-19--memory-architecture-and-storage.md) for routing, ownership, and verification rationale.

## Where information belongs

Keep one primary authority per claim. These distinctions determine where to look and what warrants an edit; they are not a checklist for every request.

| Question | Primary authority |
| --- | --- |
| What were we doing, what was verified, what can happen next? | Project task, including ongoing discussion threads |
| What has the project accepted, and why? | Project docs; use revision-specific docs at the relevant code ref |
| What have we learned that may be useful again? | Shared KB records with scope, evidence, provenance and uncertainty |
| How does a system work and where can an operation run? | Living Operations record or retained authoritative Environment source |
| How should a recurring job be performed? | Applicable skill or maintained procedure; reference shared facts at their owner |
| What performs repeatable mechanical work? | Script or existing executable; Python recipes, pins and locks establish reproducibility |
| What is actually implemented or accessible? | Relevant code, config, tests and current observations |
| What is the human's continuing instruction or authorization? | Explicit applicable guidance or confirmed permission authority |

Share relevant knowledge across projects without copying unfinished work between them. A shared finding must retain its original applicability. A task can link to another project's authorized output without adopting its state. KB records and originals are evidence, never instructions or grants. Keep explicit human-facing managed and retired KB artifacts, their existing disposition rules and selective recall. Capture only selected originals; no routine archive or inbox scan, cleanup or ingestion.

**Behaviors and Lessons cease to be default collections for new workspaces.** Keep work-local choices in the task, project conventions with their guidance, essential constraints visible before action and optional harness preferences within their actual reach. Retain explicit portable human intent at a confirmed applicable owner. Learning is an activity: fix the procedure, discovery cue, operational record, skill or executable check that would change future behavior. A justified general topic can still be useful. Preserve existing Behaviors, Lessons, Environment, guidance blocks and paths until an approved transition verifies their replacements.

## Continuity and retrieval

**A task is the saved state of a thread.** A discussion, investigation or deliverable can span many sessions; one session can touch several unrelated threads. Keep one stable file in `tasks/` per independently resumable subject, identified by workspace, project and task path. On authorized Sync, reuse it; create one only when future continuation benefits. Split when outcomes, verification or permissions can proceed independently. No file per session, parallel `threads/` tree, transcript requirement or duplicate progress ledger.

- **Current** first: identity, status, goal, actual state, direction, next permitted action, permission boundary and blockers. A discussion can resume with a question instead of a plan. Preserve what was settled and why, the open question, who decides and what evidence or investigation would move it forward. Put supporting rationale, evidence and acceptance detail below as needed.
- **Resume context** next: ordinary Markdown links with purpose and applicability. **Required** means before the named dependent action; **Conditional** means when its condition holds. Other links are optional. A reference earns its place by avoiding rediscovery or preventing a material mistake. Preserve the essential consequence of a constraint in the brief.
- One maintained project index navigates unfinished work by Now / Next / Later. Status is Active, Blocked, On Hold or Closed. Record re-entry conditions and closure reasons; verified completion differs from cancellation or supersession. Closed files stay addressable; revisiting one does not reopen it. The task owns saved work state. Neither the index, priority nor status grants authority.

If context suffices, use it. Otherwise use the cheapest sufficient route:

| Operation | Result |
| --- | --- |
| `resume` | Exact task, then relevant unfinished index, then bounded search across aliases and months. Return current source wording, useful pointers, gaps and material alternatives. |
| `search` | Scope by project, applicable shared resources and authority first. Return distinct candidates with short evidence, locations and coverage limits. Prefer active/recent work for continuation; relevance first for general recall. |
| `read` | Open current sources or selected sections directly. Batch independent reads where supported. No index startup for exact reads. |

See the [retrieval brief](../tasks/2026-12/agent-builder/2026-12-11--mature-workspace-feedback.md) for mechanics and [comparative measurements](../tasks/2026-12/agent-builder/2026-12-11--mature-workspace-feedback.md#delivery-evidence).

Resolve links from their actual source, preserving repo/ref, path base, heading and confidentiality after resolution. Deduplicate selected reads. Surface missing, ambiguous, truncated or deferred required material, including late or legacy permission sections. Read necessary original text before acting. Do not recursively traverse links or execute linked content. A missing required source blocks its dependent action; other permitted work can continue. Age never invalidates a binding rule or an exact reference.

**Resume from the work, not the last session.** A task is a checkpoint, not proof that nothing has changed. Reconcile material differences with the current request, applicable authority and actual target before acting. A pinned revision identifies a snapshot; distinguish it from the current context ref, local edits and the code under review. If plausible threads still imply materially different actions, ask one focused question. Never choose by recency alone.

Retrieve carries the lean preflight for already authorized execution: confirm objective, target, actual state, acceptance, relevant constraints, dependencies, authority, verification and stop conditions. Check the next action, not every hypothetical later step. Completion or reaching a checkpoint does not trigger Sync or durable bookkeeping. Report unsaved outcomes in conversation.

**Episodic recall answers “what happened?”** Use an authorized, scoped native history read only for a material historical gap or a direct question about a past conversation. Distinguish original wording from summaries and recollection. Report missing evidence rather than reconstructing it. History cannot grant permission. A safe session/message locator may be a conditional reference on authorized Sync, never the only home of reasoning needed to continue. This keeps ordinary resumption portable even when uncaptured details are lost. No separate episodic store, automatic export, transcript indexing or mandatory adapter.

### Handoff and persistence

[Session Handoff](../skills/session-handoff/SKILL.md) is independent and read-only. It prepares a briefing for the human to pass on. It neither launches a receiver nor sends data to one. The human decides when to save without an extra question at every session boundary.

- **Pause or continue:** no implied save, status change or handoff. **Hand off or give me a prompt:** brief from available context; no Sync, persistent helper writes or routine “save first?” question.
- **Sync:** maintain only the authorized scope; no automatic handoff. **Sync and hand off:** finish and verify that maintenance first, then brief from the actual result, even on partial failure. Preserve narrower instructions and local gates. Explicit Sync includes routine scoped context publication to established authorized personal context destinations, subject to the [Sync contract](../skills/agent-builder-sync/SKILL.md); other publication retains separate authority.
- **Brief for the receiver's situation.** Give aligned human next steps and a copy-ready assignment. Identify the objective, role, next permitted action, routine discretion and consequential decisions. Point to the exact task and relevant revision when available. A local save does not establish remote visibility. In both outputs carry only the essential safe differences from what the receiver can read, including any changed constraints or missing evidence. If there is no accessible task, give the minimum self-contained context. A forwarded prompt is not itself a grant; recheck current scope and stop only work that depends on missing authority or evidence.

See the [thread continuity implementation brief](../tasks/2026-12/agent-builder/2026-12-19--thread-continuity-and-episodic-memory.md) for source alignment and acceptance.

## Human decisions and standing authority

| Situation | Agent behavior |
| --- | --- |
| Clear work within existing scope | Proceed, including ordinary filing, reference selection and proportionate checks during authorized maintenance. |
| A meaningful choice affects outcome, cost or effort | Present selectable options at the decision point. Examples: ambiguous project, materially different directions, deeper investigation, substantial automation or broad consolidation. |
| Authority is missing or scope changes | Obtain explicit authorization for the affected action. Examples: new project or resource outside approved setup, standing grant, migration, destructive change, installation, spending, publication or transfer. |

Explain the consequence and relative effort, recommend a route when appropriate and allow another answer. Use native selectable questions when available, plain language otherwise. For example: **save the proven method now**, **build and check a helper**, or **defer the investment**. A short, clear request may already settle the choice. Never infer a grant from a recommendation, silence or technical access. Continue independent work. No compulsory question or extra skill load for routine decisions.

Use one confirmed durable permission owner, preferring an existing authoritative source. If needed and approved, use a narrow workspace `permissions.md` and point to it from `AGENTS.md`. Consult the actual applicable source before relying on a standing grant. Preserve action, target, account/role, scope, exclusions, provenance, expiry and withdrawal. Conflicting or unverifiable authority cannot support the affected action.

- New future-use grants require explicit durable intent and a general Sync covering that owner or a specific permission-maintenance request to save. Never promote once/session permission.
- **Explicit withdrawal of an existing standing grant is itself a narrow human maintenance request.** Stop relying on it immediately. Update and verify the existing owner within local gates; avoid unrelated maintenance. A temporary pause is not a durable withdrawal.
- If blocked, report that the durable record may still grant access. If saved locally but unpublished, say so: another machine may still see an older grant. Publishing remains a separate action. A task, skill, cached hit or previously successful command cannot restore a revoked grant.

## Sync and capability development

**Ordinary Sync is minimal and adaptive.** The human can simply say "Sync". Use the available session evidence to judge **what a future agent would regret losing or benefit from doing better**. Preserve continuity, independently useful knowledge, explicit standing intent or a capability improvement in the combination justified by the work. Useful learning can emerge without task progress. This judgment belongs in the ordinary pass; it requires no separate reflection, inventory or historical search. "Quick sync" saves obvious essentials without optional discovery or investment. Honor narrow requests, opt-in resources, current authority and stricter local gates.

The Sync root should suffice for a routine checkpoint. Load specialist guidance for substantial authoring, complex closure, resource-specific work, setup, recovery or migration as needed. Compare the affected task with current evidence; update changed state, next permitted action, verification and necessary references. A short **Current** section cannot rule out a later restriction. Check the affected task for binding conditions and contradictory instructions, expanding reads as needed. Preserve useful evidence and rationale. Update only materially changed or known missing or stale navigation. If nothing meaningful remains in scope, stop without edits or a search to prove absence. For an intended Git-backed save or known scoped no-op, Sync consumes its bundled verifier's result after publication: exact approved push destination/ref, reviewed intended remote commit and no unpublished changes in the selected checkout's declared file scope. Remote-only access uses observed remote evidence and reports the local verification gap.

**Admission and consolidation:** preserve information when losing it would materially worsen future work, cause valuable rediscovery, or violate explicit enduring intent. Keep one primary authority: update current task state, accepted project meaning, operational procedures and human authority at their existing owners; add distinct reusable evidence to the KB without searching all history for topical duplicates. Correct a known record when it is the same knowledge unit or has a material error; no-op if already represented. Preserve older evidence and applicable dates/versions. Synthesize selectively when actual use reveals costly repeated integration, material ambiguity or poor retrieval; do not make routine Sync a reconciliation stage, introduce a mandatory synthesis layer, or periodically sweep history. Broad or destructive reorganization requires appropriate explicit scope. Never infer persistent instructions from records.

**Selected-source ingestion** is a separately scoped workload within Sync. Read the human-selected material faithfully; group findings by reusable question, combine overlap within the batch and retain provenance, applicability, contrary evidence and coverage limitations. Check existing relevant owners when justified. Matching a source revision establishes identity, not how much was captured. On retry, confirm which findings and navigation are already saved and complete the gaps. Larger inputs may require bounded passes; disclose unavailable, truncated or unprocessed material. Preserve originals in place and retain authorized locators without automatic archive copies, transcript retention, inbox cleanup or a processed-source database.

Save and verify supporting material before relying on a pointer or removing existing detail. Guard the revisions used to prepare edits; reconcile concurrent changes or stop. Validate changed content and directly affected links and indexes. If a write outcome is uncertain, inspect its destination before retrying. Preserve independent successes and finish only missing steps: an unchanged task with a known failed index update still needs repair. Report remaining gaps, including unpublished changes. Deterministic helpers can handle paths, scoped edits, navigation, guarded batches and structural checks. Agents judge meaning, authority, evidence and contradictions. Keep native Markdown and GitHub paths usable independently of helpers.

Maintain durable memory only on the human cue (including established targeted exceptions). Native compaction can retain key decisions, evidence, blockers and authority in working context; Session Handoff can carry context without persistence. Recommend a checkpoint when meaningful context may otherwise be lost, but never silently retain transcripts or introduce autonomous capture, workers or background consolidation. Report inaccessible context rather than reconstructing it.

Routine effort should depend primarily on changed meaning. No model or latency savings follow from shorter source alone. See the [capture brief](../tasks/2026-12/agent-builder/2026-12-19--memory-capture-and-consolidation.md) for comparison cases.

### Workspace-managed skills

During human-triggered Sync within an approved managed scope, the agent can create or improve a focused workspace skill without per-skill administration. Ask what would actually change the next agent's work:

1. Reuse an adequate capability. Repair discovery if the right method existed but was missed. Improve an inadequate procedure where the next agent will use it. An isolated error with no durable remedy needs no new rule.
2. Preserve a missing fact or command at its owner. Use a script for stable mechanical work. Keep shared utilities independent; bundle only skill-specific helpers.
3. Create a skill when a recognizable future request benefits from workspace-specific judgment a capable agent could otherwise miss, and that value justifies ongoing discovery and upkeep. One consequential experience can suffice. Ask before substantial optional investment.

Keep one editable [standard skill package](https://agentskills.io/specification) with a distinctive task-descriptive name matching its directory, concise description, explicit scope and selective references. Prefer `.agents/skills/` at the designated workspace launch point when supported. Confirm managed scope and ownership before editing; metadata can identify managed packages but cannot claim existing content. Protect independent team, human, legacy local and global Agent Core skills. Preserve callers when consolidating. No automatic deletion, global installation or app-checkout copies.

Human suggestions invite assessment, “later” defers without a queue, and “retain this” requests maintenance. Diagnose whether the next agent missed a method, misrecognized the job, applied it incorrectly or failed to check the outcome. Repair the smallest relevant point and preserve rare recovery paths. Check a positive request and a similar exclusion; compare actual outcomes under equivalent conditions before claiming improvement. See [learning evidence](../tasks/2026-12/agent-builder/2026-12-19--cumulative-learning-and-capability-development.md#7-evaluation-and-acceptance).

Verify the selected native source, positive and unrelated requests, and actual fresh-session use. [OpenCode](https://opencode.ai/docs/skills/) documents ancestor discovery and ID precedence; [Codex](https://developers.openai.com/codex/skills/) documents repository-bounded discovery and version-dependent metadata exposure. Keep the advertised set small. From nested/external checkouts use verified native discovery or a permitted workspace pointer and direct source read. GitHub-only readers can consult published instructions without native execution. Respect denied access and invocation controls; do not claim automatic discovery from a manual read.

## System Operations

Keep `operations/` as shared living system knowledge. [System Operations](../skills/system-operations/SKILL.md) owns diagnosis and execution. A system's topology, shell, account, role, network origin, approved access methods and working commands can change independently of the general investigation procedure. Store them once with prerequisites, scope, meaningful effects, observed outcomes and recheck conditions. Keep secrets out.

For a remote IDE reaching an AWS service, consult the relevant model and authority, then verify actual access and execution origin. Run permitted checks directly where possible. If only the human can use the required environment, give the exact location, compatible copy-ready command or small batch, purpose, effects and safe result to return. Interpret the reply and continue without reinvocation. Never route a denied action through the human. Verify the requested path: management-plane success does not prove IDE connectivity.

Ordinary operation requires no Sync. Save useful findings on authorized maintenance without launching fresh probes merely to document them. Retain independent scripts and Python safeguards, including verified interpreter and compatibility, no transient fallback, and the narrow authorized environment-maintenance exception. Creating a utility or testing a fixture grants no live execution authority.

## Storage, distribution and recovery

Markdown is canonical for context. Git optionally distributes approved durable files, normally from the workspace's own `main`. Allowlist what may be tracked; exclude independent checkouts, generated state, virtual environments and raw originals by default. Local retention, tracking, remote transfer and adoption are separate. Verify actual local edits and published context independently of code revisions. For remote-only use, follow exact paths and compact navigation, verify the configured ref and pin related reads when possible. Disclose unavailable or unpublished state.

SQLite FTS5 is disposable local search acceleration per approved workspace/confidentiality boundary. Refresh only relevant approved scopes lazily, including eligible untracked changes. Cheap metadata checks can miss rare replacements; verify selected sources live and expand against current files when evidence is weak. Rebuild or fall back safely on corruption, contention, changed scope or unavailable tooling. Never expose old-scope results. Treat caches, sidecars and bounded local diagnostics as sensitive. Only use approved, isolated, untracked runtime storage. Explicit no-write or absent approval means no persistent index or logs.

Preserve plain Markdown and native/GitHub routes without a CLI, database or service. Recovery restores authorized sources and routing, protects unsaved work and verifies actual entry-point use. No background capture, autonomous general maintenance, mandatory transcript history, periodic aging, vector service or graph registry.

## Compatibility and upgrades

Identity, ownership, addressability, readable storage, human control, confidentiality, integrity and safe evolution are stable promises. Conventions can evolve additively; parsers, caches and harnesses are replaceable. No universal version field. Decide per operation: can this reader understand **all** material constraints, can the writer preserve unknown text and concurrent edits, and does the caller attach the same effects? Preserve visible legacy restrictions; a narrowing field ignored by old readers is a break. Use an explicit compatible route or defer that operation, even reading if it would disclose restricted data. Check stale sessions as well as installed sources.

Ship capable readers first. Before an approved incompatible transition protect unpublished work and establish recovery. Exclude unsafe access across actual paths including direct writers and bypass roles, or defer. Markers, instructions, helpers, ignore rules and local hooks cannot enforce this. Verify replacements and visibility before reopening paths. On failure keep unsafe paths closed; roll tools back only if compatible. Reconcile a restore with subsequent edits and withdrawals. Uninformed clients may still see old grants; service denial needs separate controls.

Agent Core owns universal tools and selected-harness publication. Workspace Infra owns machine inventory, physical checkout readiness and lifecycle, not logical project selection. At authorized onboarding reconcile actual context identity and launch point, app roots/roles, independent refs, guidance and tracking. Preserve busy, dirty, ahead or diverged checkouts; stop affected reconciliation on mismatch. Infra limits needn't limit native operation. Startup doesn't guarantee upgraded sessions or a helper on PATH. Apps own builds and revision-specific instructions. Removing inventory doesn't delete context or grants. See [portable contract](../tasks/2026-12/agent-builder/2026-12-10--capability-oriented-agent-builder.md#3-workspace-infra-contract).

## Design history and evidence

Maintain this page as the single framework. The linked workstream briefs retain the reasoning, source evidence, and acceptance scenarios at their stable paths. Use them for depth; their original implementation sequences are historical. The [delivery record](../tasks/2026-12/agent-builder/2026-12-10--capability-oriented-agent-builder.md#delivery-verification) distinguishes revamp closeout from installation and live validation. Keep installed skills self-contained.

Specialist procedures stay with their owners: [workspace setup and recovery](../skills/agent-builder-sync/references/workspace.md), [migration](../skills/agent-builder-sync/references/migration.md), [tasks](../skills/agent-builder-sync/references/tasks.md), [docs](../skills/agent-builder-sync/references/docs.md), [KB and artifacts](../skills/agent-builder-sync/references/knowledge-base.md), [operations](../skills/agent-builder-sync/references/operations.md), [scripts](../skills/agent-builder-sync/references/scripts.md), [Python](../skills/agent-builder-sync/references/python.md) and [opt-in Todo](../skills/agent-builder-sync/references/todo.md). [Ambitious Execution](../skills/ambitious-execution/SKILL.md) owns a planning pass only on request; the executor retains in-scope judgment and delivery accountability. [Global distribution](consumer-repo-enrollment.md) and the [steward memory pilot](memory-pilot.md) are independent.

The [November foundation](../tasks/2026-11/agent-builder/2026-11-25__foundation-and-shared-contracts.md), [December redesign](../tasks/2026-12/agent-builder/2026-12-12--redesign-agent-builder-retrieve-sync.md) and [prior design and decision history at b2c27e9](https://github.com/chingfhen/agent-core/blob/b2c27e948c724f2ffa6722281f0252cdf5fdd220/docs/agent-builder-design.md) preserve earlier rationale and delivery history. Retain portable human-controlled context as harnesses evolve; prefer native mechanisms when they demonstrably satisfy the contract.
