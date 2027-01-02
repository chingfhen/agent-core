---
title: Skill Design Guide
description: Canonical criteria for designing, invoking, consolidating, publishing, and retiring Agent Core skills.
updated: 2027-01-02
---

# Skill Design Guide

## The objective

A skill should make a **distinctive job repeatable** without changing unrelated behavior.

Its intended users must be able to find it:
- **Human:** Can I remember its name and know when to call it?
- **Agent (for model-discoverable skills):** Does its description identify the circumstances when it should activate?

A good skill is easy to reach, scoped enough to trust, and cheap to maintain. More skills are not automatically better.

## Guiding principles

Accepted 2026-12-10. These principles govern the design and maintenance of
Agent Core across models and harnesses. They complement the detailed
skill-design criteria below; they are not a mandatory executor workflow or
instructions to repeat in every skill.

1. **Enable intelligence rather than prescribe it.** Give agents freedom to
   reason, adapt and choose their approach. Do not decide in advance what a
   capable model can decide better using runtime information. Prescribe
   procedures where they add demonstrated or credibly justified value, not
   merely because they can be described.
2. **Design around outcomes.** Define what must be achieved, what success
   looks like and what constraints apply. A workflow is a means, not the
   outcome; completing its steps is not proof of success.
3. **Build capabilities, not just instructions.** Prefer useful tools,
   accessible data, reusable scripts, execution environments and feedback to
   additional behavioral instructions where they address the actual problem.
   When an agent struggles, distinguish limitations of model capability,
   knowledge, available tools and feedback before changing its prompt.
4. **Supply knowledge the model cannot be expected to know.** Invest in
   durable project context, researched domain expertise, operational knowledge,
   human preferences and previous decisions. Make relevant information
   discoverable and selectively retrievable rather than loading everything.
5. **Every skill must earn its existence.** Require meaningful additional
   value over ordinary execution by a capable model. Avoid encoding generic
   competence, familiar best practices or unnecessary workflows. Consolidate
   or retire skills when their marginal value diminishes, preserving useful
   unique capabilities and established ownership.
6. **Prefer simplicity and clear ownership.** Apply YAGNI. Keep one primary
   authority for each responsibility, decision or durable fact. Prefer
   existing capabilities, small extensions and composable resources over
   speculative systems, abstractions or overlapping skills.
7. **Autonomy within explicit boundaries.** Let the agent own investigation,
   reasoning and execution strategy within authorized scope. Preserve human
   authority over consequential decisions, permissions and commitments.
   Enforce critical safety and correctness constraints programmatically where
   practical rather than relying solely on model compliance.
8. **Evidence over confidence.** Make success independently verifiable where
   practical. Give agents tests, execution results and feedback to detect and
   correct mistakes. Make consequential decisions, deviations, actual outcomes
   and uncertainty visible without unnecessary reporting ceremony.
9. **Improve through evidence and experience.** Learn from actual failures,
   representative evaluations, human feedback and credible research. Address
   underlying causes instead of accumulating instructions for isolated
   failures. Reassess guidance as models and harnesses improve.
10. **Optimize the human-agent relationship.** Reduce unnecessary supervision,
    cognitive effort, repeated explanations and administrative work. Reserve
    human attention for meaningful decisions, learning and direction-setting
    while agents handle work they can reliably perform.

The aim is **minimum necessary prescription**, not minimum instruction length.
Detailed domain knowledge, operational contracts, repeatable safety-critical
procedures and permission gates remain valuable. Guidance should be
proportionate to the model, task, risk and evidence; weaker models may need
more scaffolding. Prefer providing objectives, relevant knowledge, capabilities,
constraints and feedback, and leaving intermediate reasoning and execution
strategy to the agent wherever reliable.

**Rationale and evidence:** This extends the existing marginal-benefit,
ownership, proportionality and observability philosophy with insights from
[Freehand](https://arxiv.org/abs/2612.02442), whose reported experiments
suggest that some prescribed harness mechanisms can constrain stronger models
while supporting weaker models. The ten principles are Agent Core's approved
design synthesis, not individually validated research findings. Apply them
as a lens for future design and targeted reviews; adoption does not authorize
a wholesale rewrite of existing skills or a harness migration, nor establish
improved runtime behavior.

## Proactive stewardship for mobile-first development

Accepted December 28: OpenCode Mobile is the founder's primary personal engineering workspace. When maintaining Agent Core, take initiative to close mobile interaction/administration gaps, identify recurring agent failures, and selectively learn from credible frontier engineering practices. The human should not have to discover every useful practice or remind the agent of routine capabilities. Review actual work/feedback, relevant research and native capabilities when it materially improves an outcome. Propose the smallest useful improvement at the owning source; apply YAGNI, preserve permissions and ask only for consequential decisions. Do not use this as a mandate for scheduled research, broad skill audits, extra context on every turn, automatic skill rewrites or new standing grants.

Prefer agent-legible environments: stable locations and meaningful filenames, small AGENTS.md navigation, existing native templates/tool discovery, executable tests/lints/types/config rather than repeated prose for enforceable constraints. Reserve documentation for decisions, rationale, scope and intended behavior; do not turn generic code conventions into a global production skill. [OpenAI harness engineering](https://openai.com/index/harness-engineering/) and [Lauren Tan's filename/constraint discussion](https://syntax.fm/show/1064/stop-writing-markdown-for-your-ai) provide design inspiration, not proof of benefit or a required file taxonomy. Workspace Infra owns cross-project conventions and delivery, project owners own actual templates/verification, Agent Core owns portable behavior; use [Workspace Infra's convention task](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md) and the Verification design task for coordinated learning. Capture approved changes through Agent Builder Sync, targeted source review, normal skill distribution and representative fresh-session evidence. Current maintainer guidance is not evidence that installed agents have changed behavior.

## Human interaction: selectable questions

**Accepted human preference (2026-12-22):** Every maintained Agent Core skill,
current or future, should reduce the human's cognitive and interaction cost by
owning its actionable findings through the next meaningful decision. When
human input is needed within a skill's own authority boundary, prefer a
native selectable question over a passive status report or requiring the
human to invent the next command. Design the decision point into the owning
skill and its applicable references, following [Grilling's question design](../skills/grilling/SKILL.md)
without invoking Grilling for routine execution permissions.

- Investigate first; explain the concrete choice and effects, give credible
  options and a grounded recommendation where appropriate. Prefer one focused
  question, group only independent choices when useful, and support free-text
  alternatives where the host permits. Discover actual native question tools
  and follow their schemas; fall back to concise plain-text choices if they
  are unavailable or unsuitable. Use open discussion for genuinely open-ended
  questions.
- Ask proactively at the decision point rather than reporting a blocker that
  the human must interpret. A Git status showing an unpublished commit should
  lead to authorized delivery or a specific scoped push/defer choice, not
  mere disclosure. Ask only for the missing authority or judgment, not as a
  routine approval ritual; do not manufacture decisions, expand permissions,
  disrupt autonomous work or reopen settled choices. When a covering decision
  is already established, surface the actual selected route and material
  deviations at the useful boundary instead of asking again. For decisions
  that must survive sessions, include a narrow existing-task checkpoint in
  the approval when warranted; retain authority provenance, scope and stopping
  point through Sync. Do not create a task or ledger solely for decisions,
  retain transient status, or turn ordinary invocation into automatic capture.
- This is a shared design/maintenance convention, not a new execution skill,
  mandatory reference load or global harness setting. Encode compact cues in
  relevant existing skill decision points during targeted maintenance and in
  new skills when authored; avoid blindly copying a question procedure into
  non-interactive skills. Git Stewardship is the first incident-driven update;
  check actual behavior rather than assuming the guide changes installed skills.

## Before creating a skill

1. **Search the catalogue and existing skills** for the same outcome, not just similar names.
2. **Name the failure or recurring task** that the new skill would address.
3. **Compare alternatives:** update an existing skill, add a mode, put a rule in a project-owned document, keep a reference page, or create a new skill.
4. Create a skill only if it has an independently useful invocation trigger or must enforce a separate workflow boundary. Otherwise consolidate.
5. Confirm the target tool/harness and dependencies can actually support the proposed behavior.

The burden of proof is on a *new* skill, not on keeping the old skill untouched.

### Design document and skill source

For future skill work, prefer one living design document per capability alongside
the skill or related skills that implement it. Use the document as the anchor
for future revisions: preserve purpose, ownership, design decisions, rationale
and meaningful limitations there. Keep executable guidance in `SKILL.md` and
its supporting files; put open decisions, progress and adoption evidence in
the existing task. Reuse an adequate design page where one exists. This is a
preference for how to design and maintain skills, with no blanket migration of
existing sources. [Ambitious Execution](ambitious-execution-design.md) is an
example of a design anchor established before production authoring.

## Evidence-led selection of specialist engineering skills

When adding a skill for a strong coding model, judge **marginal benefit over normal agent execution**, not the popularity of its repository or the number of best practices it contains. Use five questions alongside the job/ownership test above:

1. **Missing behavior:** What plausible failure does the model otherwise overlook on this workload?
2. **Actionable technique:** What concrete procedure, tool choice, compatibility detail, or check makes the outcome more reliable?
3. **Scope:** Can it run only where relevant, without required irrelevant tests, lengthy reports, new dependencies, infrastructure, or broad refactoring?
4. **Overlap:** Does an existing skill, code contract, CI check, or project instruction already own the same outcome? Prefer amending its owning source when so.
5. **Evidence:** Is a benefit measured on matching tasks/models/harnesses, merely observed in project work, or just predicted? Keep those states distinct.

**Research basis:** [SkillsBench (2026)](https://arxiv.org/abs/2602.12670) reported meaningful average benefit from curated skills across varied domains, while the [October 2026 revision of SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) found most tested software-engineering skills produced no statistically significant gain across its configurations; some were harmful. [Agent Skills Can Be Harmful (2026)](https://arxiv.org/abs/2608.11888) documents interference and expensive mandatory procedures. The findings concern those studied versions and configurations; they do not establish the effectiveness of skills authored here.

Prefer narrowly activated, version-compatible, outcome-specific guidance and executable controls where possible. A new skill may justifiably be selected on a plausible but untested benefit when an important gap exists; label it **unvalidated**, avoid claiming a proven gain, and reassess when actual agent behavior supplies evidence. Do not require a benchmark before every legitimate skill addition or force an evaluation during unrelated work. An invocation-routing problem can be improved after it is observed; do not add speculative AGENTS.md rules to every project at adoption time.

## Naming and invocation

Choose a literal, memorable name that makes the job and relevant scope clear to a human deciding when to use it. Prefer explicit, plain-language wording over brevity or an internal implementation detail; keep the name as concise as that clarity permits. For example, `technical-design` names the broader job of exploring and developing technical solutions; its description distinguishes it from intent discovery and code structure. Keep useful familiar shorthand as an invocation cue when appropriate, rather than requiring it in the name.

Avoid internal implementation terminology that the human would never naturally reach for. A name is a user interface, not just a directory. Name a combined capability for the end-to-end user-facing job rather than a narrower stage or desired agent behavior: Git Workflow owns Git stewardship without requiring a separate stewardship skill.

**Executable verifiers.** Name new or deliberately renamed executable proof helpers `verify-<outcome>.<extension>` (for example, `verify-preview.sh` or `verify-git-delivery.py`). Keep the scripts with the repository that owns the checked capability, not in a central verification framework. Skills retain names for their broader jobs and may invoke the verifier; do not create a skill for every check. Prefer an inexpensive read-only command with a real, concise receipt, nonzero exit on failed or unavailable evidence, and explicit limits. Reuse existing checks and preserve established callers rather than mass-renaming working interfaces. Use [Delivery Contract](../skills/delivery-contract/SKILL.md) for delivery of an outcome covered by an established contract; explicitly requested creation or material revision uses its selective Create reference. Ordinary tests and already-enforced workflow checks require no extra skill activation.

The YAML `description` should say **when to use it** and distinguish it from nearest neighbors. Avoid long synonym lists or claims that it governs every task.

Canonical skills are model-discoverable by default. Select their action trigger deliberately:
- **Proactive use:** The agent recognizes a relevant situation. Keep the trigger narrow enough to avoid accidental activation.
- **Request-only operation:** A voluntary mode or consequential action requires human intent, expressed naturally or through a harness shortcut. State that boundary in description/instructions rather than hiding the skill from the model.
- **Reference material:** No invocation needed; place it under `docs/` or a skill-local `references/` file, not in a redundant skill.

Keep `disable-model-invocation` false or absent and include the model when
explicit trigger lists are used. [Ambitious Execution](../skills/ambitious-execution/SKILL.md)
is discoverable and request-only: a human can request it by name or deliberately
attach it on a supported client. Its description and body gate activation;
loading is not authority to execute. Verify discovery and invocation behavior
on the actual client during separately authorized adoption.

## Responsibility boundaries

Use **one skill per job**. Similar *steps* do not imply duplicate skills when outcomes differ.

Keep these boundaries clear:
- `intent-and-success`: discover, challenge and refine what is worth achieving, help form preferences, and agree on meaningful success when requested; no automatic persistence or execution.
- `technical-design`: discover, compare and develop technical solutions when requested; Explore is lightweight by default, Develop deepens a chosen direction. Routine code structure belongs to the implementing agent; consequential structural or interface choices can be discussed here when requested. Ordinary planning does not require it.
- `agent-builder-retrieve`: orient and preflight authorized work; no automatic bookkeeping. `agent-builder-sync`: human-directed saving and capability maintenance; keep routine checkpoints self-contained and specialists selective. Preserve narrow Python maintenance and standing withdrawal rules.
- `system-operations`: discover, understand and operate technical systems; required relevant model/authority retrieval, evidence-driven investigation, direct or human-assisted execution; Agent Builder owns explicit Operations persistence. The pairing is a pilot, not a general redesign of other resources.
- `human-learning`: develop transferable human understanding through mechanisms, examples and judgment; request-led or explicitly invited ongoing teaching, no automatic persistence or code changes.
- `human-understanding`: repair unclear agent communication and improve comprehension; bare invocation repairs the preceding substantive answer when applicable and sets a session preference, not a dedicated artifact editing or teaching workflow.
- Consequential approval is ordinary agent responsibility within the applicable workflow; preserve explicit authority, material risks and blockers.
- `resolve-human-blockers`: clear a human-owned obstacle during execution.
- `session-handoff`: final, read-only human briefing plus copy-ready next-agent prompt; consume saved context when available, remain independently usable. Sync owns persistence; Retrieve owns substantive discovery.

During authorized Sync, repair discovery of adequate methods before authoring new ones. For workspace packages follow the [managed skill procedure](../skills/agent-builder-sync/references/workspace-skills.md); check native identity, the intended job and a near miss.
Preserve independent owners. A task link alone won't help a different thread discover the method. Keep binding constraints visible before action; do not turn a pause or bare handoff into a save.
Keep common findings at one primary authority and avoid recursive coordination.
Usability/routing instructions should stay small; put less frequent procedures
behind skill-local references so each skill's core job remains prominent.

A new mode within one skill is preferable to a second skill when the **goal is the same** and only depth, timing, or presentation changes. Name available modes clearly and use a sensible default.

### Runtime-first skill design

**Accepted 2027-01-02.** Optimize the root skill for the common execution
path, not the uncommon work of creating, configuring or maintaining the
capability. Keep one portable skill when these are modes or stages of the
same job; do not create separate skills solely because timing differs. Choose the
default based on actual frequent use, not a universal rule that every skill
must execute something.

- **Context-sensitive stages versus explicit modes.** When one ongoing job
  has different natural entry points (refresh, planning, execution, recovery,
  delivery), infer the appropriate action from current intent and actual
  validated state; a bare invocation should have a useful safe default.
  Natural narrowing takes precedence and must not trigger unrelated later
  stages. Use named modes when the user must deliberately select a different
  behavior, not merely because specialist steps require a reference.
  Separate invocation, intent and permission; make deliberately unsupported
  or deferred consequential operations explicit non-goals.
- The root carries the default trigger, essential prerequisites and authority
  boundaries, concise action/decision rules and the actual completion check.
  Make explicit modes discoverable in the root and description. Name
  specialist references for a coherent executable job and give each a precise
  positive loading trigger (action, relevant state or explicit request) and,
  when ambiguity matters, a near miss that should not load it. These are
  selectively loaded subprocedures, not independently activated skills.
  Keep ordinary execution self-contained in the root, with human-decision
  cues, cheap observability, critical gates and failure/verification behavior
  visible before action. Split genuinely provider-specific material so routine
  work does not preload unrelated procedures.
- A default delivery or execution mode uses existing capabilities, not automatic
  design, initialization, publication or maintenance. A creation or materially
  changing mode remains explicit/authorized where it changes the contract,
  costs, permissions or durable resources. Keep independently useful skills
  separate when their goals or authority boundaries differ (e.g. Retrieve
  versus Sync).
- Move predictable mechanics to owned executables with usable invocation/help;
  keep project-specific facts, contracts and locations at the project owner.
  Design the actual invocation binding when authoring a reusable capability:
  identify who calls it, when, from where, with what inputs/authority, and how
  failure and proof are consumed. Prefer an existing deterministic workflow
  or enforced boundary where practical; otherwise a lean runtime skill and
  existing scoped guidance can route the call. Skill discovery is not proof of
  invocation, and a prose cue is not an enforced gate. A portable skill-owned
  verifier and its supported assets belong in its installed package, not a
  maintainer checkout the executor may lack. Bind proof at the agreed delivery
  boundary; replace the readback the agent would otherwise do rather than
  adding a parallel verification ritual. Reuse the owning workflow's
  independently established proof across cooperating skills instead of
  duplicating checks or authority. Generate the receipt mechanically, expose
  its limits, and report partial/unsupported evidence rather than inventing
  a pass. Trivial status requests need no delivery verifier.
- Do not preload authoring detail, add a registry or hook merely for this
  pattern, or duplicate shared guidance in each project. Preserve native
  harness versatility and conventional paths. Verify the appropriate default,
  explicit alternative, near miss and actual outcome proportionately;
  static source checks establish structure, not model behavior.

Apply this pattern when creating or materially refining a skill where it
reduces repeated context and activation overhead. Delivery Contract is the
initial explicit-mode application; the [Git Workflow consolidation](git-workflow-framework.md)
is a stage-sensitive example: one root handles ordinary refresh and delivery,
loads branch/recovery/review/provider procedures only at their triggers, and
bundles a delivery verifier. Its [source revision](https://github.com/chingfhen/agent-core/commit/bffed24d56e84cd70b45e7fafb9a9d4fa3e812db)
passed [Linux/Windows CI](https://github.com/chingfhen/agent-core/actions/runs/53250127218),
including local Git, mocked review and all five harness packaging/retirement
fixtures. This establishes source/fixture and distribution readiness, not
actual runtime invocation, authenticated review behavior or reduced token use.
Existing concise single-job skills or working executable workflows need no
change merely for consistency. No
blanket skill rewrite, new global instruction block or recurring agent check.

Avoid binding general behavior to one environment unless the skill is intentionally environment-specific (e.g., Windows `uv`). State exclusions where cross-environment use could be harmful.

## Writing the skill

Keep the entry `SKILL.md` short enough to scan. Put the working contract first:
1. Trigger and objective.
2. Critical boundaries and non-goals.
3. Action procedure or decision rules.
4. Observable completion and honest reporting.

For longer workflows, keep essential steps in `SKILL.md` and move rarely used reference detail into named companion files, linked with **when to read** cues. Don't hide essential gates in a reference appendix.

Prefer concrete behavioral instructions to slogans. Each rule should change the result under a plausible condition. Remove:
- repetitions and generic exhortations;
- superseded procedures or stale tool assumptions;
- rigid templates that do not improve the output;
- new abstractions added only for imagined future needs.

Require verifiable completion where it matters, but do not turn ordinary work into ceremony.

## Research as reusable expertise

For consequential or unfamiliar skill design, investigate the applicable evidence and existing practices once, compare alternatives against the actual problem, and critically select the durable techniques that materially improve the intended outcome. Encode the selected, actionable procedure, gates and limitations in the canonical skill or its selectively loaded references, with useful source links. Do not make future agents redo the same research as a routine invocation prerequisite. Recheck material changing facts, version-specific constraints, new evidence or observed failures when relevant. Do not treat published findings as proof that our skill works; verify representative behavior proportionately. Simple changes need no ceremonial literature review.

Skill authors own distilling domain research into useful, selective heuristics, practical techniques and proportionate safeguards. Executors apply that guidance to the actual task; do not require them to rediscover the underlying research, repeat a generic strategic checklist, or transfer routine execution choices to the human. Prefer observable actual value over invocation frequency; unsupported optional capabilities must degrade gracefully where the task permits.

## Observability is part of the deliverable

**Accepted design (2026-12-03; canonical rollout implemented, fresh-session behavioral validation pending).** Observability is a minimal, portable convention embedded in each skill, governed by this guide rather than global AGENTS.md or harness configuration. Put the design burden on the skill author, not the executing agent.

- Universal instruction: briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity; group acknowledgements where practical, including multiple skills, and acknowledge references loaded later. Let the agent and harness choose the presentation.
- Authors identify specific completed operations worth a receipt only where useful; encode those outcomes in the owning skill rather than asking the executor to invent reporting criteria. For example, Agent Builder can report tasks/docs updated and lessons captured; commit and Git delivery skills can report commit/branch/PR identifiers. Use readily available counts, otherwise omit the count. No additional retrieval, counting passes, tracking state, computation or reporting-only verification. Skills whose normal output already conveys the outcome need no extra receipt.

Keep the instruction as short as possible and reuse existing reporting provisions rather than adding duplicate rules. Do not prescribe formatting, narration or a separate reporting workflow. Do not weaken the skill's substantive work, verification, or material exception reporting. Handling failed skill retrieval is outside this convention; an unread skill cannot enforce it. No separate observability skill, global guidance change or harness telemetry is needed for the chosen design.

The convention applies to selected and retained maintained skills, not archived or superseded source preserved for comparison/rollback. The 2026-12-03 rollout updated all 29 maintained skill roots and reconciled five Agent Builder references; existing output receipts are reused. Source rollout does not establish installed copies or behavioral compliance.

Design skills to make consequential choices and actual outcomes visible to the human in ordinary conversation: what route, action or approach was selected and why; relevant scope/authority, costs or uncertainty; whether the agreed plan was followed, including actual deviations/fallbacks; and what was verified or remains incomplete. Use compact decision statements or existing completion receipts when they add information. The human should be able to spot a wrong direction and revisit evidence without asking for a separate report. Do not require verbose logs, private reasoning, duplicate status lines, automatic dashboards, or a receipt for trivial no-ops. Observability is not evidence of successful execution; retain the checks that establish actual outcomes.

## Consolidation and retirement

When overlap appears:
1. Compare **user-facing outcome, invocation trigger, authority, outputs, and side effects**.
2. Choose one canonical owner; move any genuinely useful unique behavior into it.
3. Inspect direct dependencies and update only affected references.
4. Archive superseded skill sources with recoverable history; remove active copies.
5. Reconcile the catalogue and installation manifest.
6. Verify there are no dangling active references or broken declared skill paths.
   For package changes, exercise distribution of the actual nested references
   and verifier assets and safe retirement of an unchanged owned predecessor,
   where relevant. Do not conflate these fixtures with live harness adoption.

A skill can be **retained but uninstalled** when it is useful rarely. Don't delete useful specialized capabilities simply to reach a numeric target.

## Catalogue versus installation

For additions and retirement, reconcile the shared `personal-skills.toml` and existing catalogue (selected, retained or superseded) as part of delivery. Human-approved personal skill implementations select the skill by default; explicitly source-only, retained/unselected or deferred selection does not change manifest membership. The steward owns verified canonical delivery under the applicable [standing permissions](../permissions.md), including supporting files and relevant checks, not just local implementation. Check active relative references and invocation cues; archive rather than install retired source. Run `python -m unittest discover -s tests -v` during canonical development; repository CI also checks the manifest/catalogue, names and links. Do not add per-harness manifests or retirement lists for shared skills. Normal sync reconciles unchanged fingerprint-owned native retirements only in the chosen harness; source changes are not proof of live adoption.

- `docs/skills-catalog.md` is the **discovery map**: purpose, trigger, scope, and status of retained skills.
- `skills/<name>/SKILL.md` is the **behavior source**.
- `personal-skills.toml` is the **authoritative personal installation list**. Only its declared skills are published by `agent-core sync`; merely placing a folder in `skills/` does not install it.
- `archive/skills/` holds historical, superseded content, not active invocation targets.

Use these statuses in the catalogue: **Selected in the manifest**, **Retained but not selected**, and **Archived (historical)**. Selection alone does not establish installation or current harness availability.

The manifest reflects skills the human actively uses **or deliberately wants available to their agents**. Occasional skills may remain dormant. Do not infer manifest membership from source presence or auto-select unrelated skills. Verify the intended source and manifest on the canonical remote, distinguish distribution readiness from actual selected-harness installation and fresh-session behavior.

### Skill naming migration

The following source names were renamed for human clarity. In older guidance or
task history, interpret the former name as a historical reference; use the new
name for the current canonical skill when there is one. Ordinary safe Git
execution and consequential approval do not require standalone skills.

| Former name | Current source name |
| --- | --- |
| `delivery-contract-design` | `delivery-contract` (Delivery default; Create on explicit request) |
| `ease-into-work`, `action-clarity` | `session-handoff` (end-of-session briefing and prompt) |
| `define-success` | `intent-and-success` |
| `design-options`, `tech-design-options` | `technical-design` (Explore) |
| `code-design` | Ordinary implementation/review; `technical-design` (Develop) for requested consequential design |
| `agent-lessons` | `improve-agent-workflows` |
| `human-unblock` | `resolve-human-blockers` |
| `mermaid-markdown`, `create-markdown-diagrams` | Archived; ordinary diagramming |
| `project-tasks` | `manage-project-tasks` |
| `project-docs` | `maintain-project-docs` |
| `knowledge-base` | `maintain-knowledge-base` |
| `git-branch-to-review`, `git-stewardship` | `git-workflow` for routine stewardship, delivery decisions and managed review (consolidated 2027-01-02). |
| `readability`, `improve-readability`, `human-readability` (review candidate) | `human-understanding` |
| `learning` | `human-learning` |
| `approval-gate`, `review-before-approval` | Retired; applicable authorization boundaries remain |
| `manage-python-env` | `run-and-manage-python` |
| `commit-with-subagent`, `commit-changes` | Retired; ordinary scoped Git execution (separate delegation permission) |

The former Agent Builder skill, seven original predecessors and their historical aliases are retired invocation names. Use `agent-builder-retrieve` for substantive read-side discovery and `agent-builder-sync` for authorized maintenance. Historical source is retained for comparison/rollback; explicit workspace migration reconciles obsolete live guidance without dropping binding constraints. Named retirement during selected-harness sync follows the distribution contract.

This maps canonical source identities, not installed state. A normal sync does
not remove installed copies merely because their old names left the manifest;
old and new workflows may coexist until an explicitly supported retirement.

Removing a shared-skill manifest entry retires an unchanged fingerprint-owned native copy when that harness next syncs. Modified, unsafe and unmanaged copies remain preserved; other harnesses are not synced implicitly. Do not claim source retirement proves actual installation or harness behavior.

## Technical design: progressive commitment

Accepted and implemented 2026-12-05: `technical-design` replaces `tech-design-options` with selectively loaded Explore (default) and Develop modes. Explore discovers credible approaches at the cheapest useful depth; Develop refines a selected direction on request. Do not automatically deepen every candidate or treat a provisional recommendation as approval. Both modes are independently accessible. Routine code structure is agent-owned; `code-design` was retired because the human does not need a separate structural-design discussion and its marginal value over normal coding agents was unestablished. Preserve consequential contract and ownership judgment in Develop without imposing a new coding workflow. Source verification does not establish behavioral improvement or token savings.

## Human-facing skills: outcome and proportionality

The 2026-12-01 redesign distinguishes comprehension of agent communication
(`human-understanding`, session-scoped by default) from building a transferable
mental model (`human-learning`, request-scoped or explicitly invited ongoing
teaching). Readability, brevity and presentation are means, not success metrics.
Do not restore retired editing procedures or teaching modes merely for feature parity; ordinary authorized artifact workflows retain editing ownership. The 2026-12-05 Human Learning refinement deliberately adds Learn (default), Quick (time/attention constraints) and Foundations (substantial difficulty), with distinct teaching objectives rather than rigid output formats. Active learning and deliberate practice were kept separate in that refinement; [ab48bbc](https://github.com/chingfhen/agent-core/commit/ab48bbce1fb019f6b57bb0157ba2ce72cdc05c07) delivered the source, not measured teaching effectiveness.
On 2026-12-30, the human approved adding [Socratic mode](../skills/human-learning/references/socratic-mode.md) rather than a separate mastery skill. Its shared learning objective justifies selective loading within Human Learning, while its sustained questioning and evidence-based progression require explicit opt-in. All four modes are made visible at activation, including the selected mode and default; ordinary learning stays explanation-led. No automatic learner persistence or review scheduling. The new mode's runtime effectiveness is not yet validated.
The 2026-12-04 refinement treats bare invocation after an unclear answer as a
request for immediate conversational repair as well as ongoing clarity. It restores
plain, non-mannered prose and emphasizes the agent-human context gap, consistent
terminology and explicit connections. These changes address reported friction;
behavioral effectiveness across harnesses remains unvalidated.

For everyday independent comparisons, `blind-comparison` defaults to actionable
qualitative feedback, reasonable anonymization and prompt delegation, not a formal
evaluation. Preserve substantive differences and real reviewer independence;
reserve ratings and more rigorous methodology for cases where they add value.
Routine preparation choices do not require a visible deliberation transcript.

These choices were approved and published in [the blind-comparison revision](https://github.com/chingfhen/agent-core/commit/28a8fff565619d44aec78fb4164b3d76b77b241f)
and [human skills PR #7](https://github.com/chingfhen/agent-core/pull/7).
Source and manifest changes were verified; improved real-world agent behavior
has not yet been demonstrated. Use ordinary representative interactions to
identify remaining friction before adding more procedure. Skill files remain the
authority for actual behavior; the catalogue maps current invocation and scope.

## Practical quality test

Before shipping or revising a skill, ask:
- Would the human know **when to reach for it**, from its name alone?
- Would an agent activate it for the right task, not unrelated ones? Would
  a bare invocation and natural narrowing work at different relevant stages
  without loading unused specialist procedures?
- Would two retained skills disagree about who owns the same action?
- Does its completion criterion make success distinguishable from confidence,
  using existing evidence rather than duplicated checks or reporting ceremony?
- Could this be a small mode, a reference, or an edit to an existing skill?
- Will a future maintenance change require editing only **one authoritative source**?

If the answers are poor, revise or consolidate before expanding the inventory.
