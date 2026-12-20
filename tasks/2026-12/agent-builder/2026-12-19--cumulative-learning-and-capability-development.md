# Task: Implement cumulative learning and capability development

**File:** `tasks/2026-12/agent-builder/2026-12-19--cumulative-learning-and-capability-development.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-20
**Priority:** Next
**Status:** Active

## Current

**Goal:** Make agents increasingly capable through accumulated experience, not merely larger memory collections. Improve the environment around the model: useful knowledge, procedures, specialized skills, executable utilities, safeguards and feedback. Maintain low routine context and human administration costs over years, across models, harnesses and machines.

**Deliverables:** Integrate the approved experience-to-capability learning contract into existing Retrieve/Sync and relevant specialist guidance; establish scoped workspace skill creation/improvement and discovery; preserve existing lesson/operation compatibility; align the single framework document and user-facing cues; provide proportionate acceptance scenarios and carry mechanical interface requirements to the tooling workstream.

**Success Bar:** A fresh agent is more likely to discover, correctly apply and verify applicable learned capabilities, avoid consequential recurring mistakes, reuse effective approaches and require less repeated investigation or human intervention. Routine Sync and ordinary execution do not accumulate always-loaded instructions, mandatory reflection, history searches or extra administration. Learning is evidence-based, scoped, reversible, portable and never grants authority. Distinguish artifact correctness, demonstrated reuse and comparative improvement.

**Chosen Direction:** Human approved exploration proposals A–F and final Develop refinements on 2026-12-20: integrated learning, capability-oriented intervention, adaptive reflection, selective local-to-global promotion, evidence-based evaluation, demand-driven maintenance, natural human feedback cues and proportionate autonomous workspace capability development. No new learning skill, database, ledger, directory structure, mandatory CLI or independent lifecycle. Use existing framework, ownership and workstream contracts.

**Current State:** Research and Develop discussion complete; human approved this detailed task update and requested Astra's independent final review. This task is implementation-ready in substance, pending that review. Existing production lessons guidance already covers causal diagnosis, counterfactual utility, interference, point of use and evidence; the integrated framework already approves adaptive Sync and scoped workspace skills. The four preceding designs are approved but not yet implemented. No source changes, live experiments, installations or runtime evaluation for Workstream 5. Framework document has not been edited in this task-only pass.

**Next Action:** Astra: independently vet, simplify/refine and finalize this task and its affected index entry on main under the human's delegated final design-review authority. No implementation. After review, on a separate explicit implementation instruction, reconcile actual delivery of prerequisite workstreams, then implement only the remaining learning-contract deltas. Do not repeat settled exploration unless evidence materially undermines it.

**Blockers:** Independent review pending; source implementation, framework document changes, live evaluation and adoption require their applicable separate authorization. No outstanding human-owned design decision identified within the approved scope. Actual cross-harness effectiveness remains unverified.

**Permission Boundary:** This task and its index entry may be maintained and published to Agent Core main for the authorized review/finalization. Astra may independently change and finalize the implementation plan within the approved objectives and constraints without returning for routine design approval. This is not authority to edit other tasks, framework docs, production skills/tools, install, index private content, capture automatically, launch workers, run live experiments, migrate, spend, transfer external/private material or implement. Preserve current operating contracts until authorized source delivery, all existing narrower gates, confidentiality and human-controlled persistence. Use anonymized evidence only. A later execution cue must explicitly authorize the relevant implementation scope; saved plans and reviewer authority never grant runtime permissions.

## Resume context

### Required for final review
- [Integrated Agent Builder framework](../../../docs/agent-builder-design.md) — single design authority; distinguish current source from target behavior. This brief supplies approved Workstream 5 refinements for later integration, not a competing architecture.
- [Steward contract](../../../AGENTS.md), [Sync](../../../skills/agent-builder-sync/SKILL.md) and [Tasks](../../../skills/agent-builder-sync/references/tasks.md) — task-only maintenance, scoped publication and local gates.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Lessons](../../../skills/agent-builder-sync/references/lessons.md), [System Operations](../../../skills/system-operations/SKILL.md) — current source baseline; preserve useful existing mechanisms.
- [Approved retrieval brief](2026-12-11--mature-workspace-feedback.md), [architecture](2026-12-19--memory-architecture-and-storage.md), [capture](2026-12-19--memory-capture-and-consolidation.md), [thread continuity](2026-12-19--thread-continuity-and-episodic-memory.md) — settled dependencies; review only sections relevant to learning, not their entire research again.
- [Anonymized mature-workspace feedback](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — reported field evidence, limitations and illustrative incidents, not longitudinal evaluation.

### Required before authorized source work
- Reconcile the current main and the actual prerequisite implementation status; consult the above sources at the applicable revision.
- [Workspace configuration](../../../docs/workspace-configuration.md), [skill design guide](../../../docs/skill-design-guide.md), [workspace scenarios](../../../tests/workspace-workflow-scenarios.md), [source checks](../../../tests/test_workspace_contracts.py) — affected setup, ownership/discovery, test and compatibility contracts. Read [Docs](../../../skills/agent-builder-sync/references/docs.md) before authorized framework edits.

### Conditional
- [Scripts](../../../skills/agent-builder-sync/references/scripts.md), [Operations](../../../skills/agent-builder-sync/references/operations.md), [KB](../../../skills/agent-builder-sync/references/knowledge-base.md), [Workspace](../../../skills/agent-builder-sync/references/workspace.md), [global distribution](../../../docs/consumer-repo-enrollment.md) — when touching their contracts; no implied maintenance of these resources.
- [Technical Design](../../../skills/technical-design/SKILL.md) and [Develop](../../../skills/technical-design/references/develop.md) — if consequential unresolved design questions arise, not an obligatory new round.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — source delivery vs runtime validation history.
- [Portable tooling](2026-12-10--capability-oriented-agent-builder.md) — owns concrete helpers, distribution and interface design. This workstream gives requirements, not a second tool architecture.

## 1. Approved design and rationale

The learning loop is experience -> useful insight -> appropriate capability/authority -> discovery and application during future work -> observed outcome -> selective correction. A different model can benefit without weight updates. The framework author improves the working environment rather than prescribing generic model competence. Use existing resources at their point of use. Separate knowledge growth from standing context and maintenance cost.

The existing lessons reference is already unusually comprehensive. Do not rewrite it wholesale, grow the routine Sync root or reproduce it in Retrieve. The material deltas are human learning cues, experience-to-capability choice, workspace skill ownership/discovery, clear evidence distinctions and integration with the lean approved Sync/retrieval architecture. Prefer no change where a contract is adequate.

Rejected alternatives: passive lesson dumping (does not ensure application); mandatory end-session or continuous reflection (cost and noise); autonomous skill curator/dreaming (unapproved history/persistence, maintenance and trust burden); dedicated learning engine (speculative complexity); executable-only learning (cannot replace judgment/domain knowledge). Accept the trade-off that unsaved experiences may be lost. Reconsider automation only if actual evidence establishes consequential loss and a separate human decision changes the boundary.

## 2. Human and agent learning cues

Both agent observations and human feedback feed the same ordinary learning judgment. The human is an optional contributor, not a curator or classifier. Agents should notice effective non-obvious approaches, hard-won findings, costly detours, corrections, failed assumptions, repeated mechanical effort, near misses and capability gaps. One consequential experience can justify action; no recurrence quota. No mandatory event capture or reflection during execution.

Natural language examples (not new commands or a grammar):
- "This is useful knowledge; retain it." Assess reusable knowledge and evidence, honor an explicit current save cue within scope.
- "That's a good lesson, sync it later." Retain the candidate in current working context, including enough reason/evidence to act when the human later authorizes Sync. No durable pending queue, automatic write, scheduled task or promise of cross-session persistence.
- "This might make a useful skill." Evaluate whether a distinctive recurring job benefits from a skill, an improvement to an existing procedure, a utility or no change. A suggestion alone is not a write or implementation grant.
- "Sync the task and capture what we learned / consider a useful skill." Perform authorized maintenance of the task and directly relevant learning; honor explicit narrower limits such as task only. If skill investment is substantial or outside managed scope, propose instead.
- "Why do agents keep making this mistake?" Investigate evidence and underlying cause; do not presume recurrence or authorize implementation.
- "Can we automate this?" Assess stable mechanics, reuse, value and risks. Do not interpret exploration as authority to create or run new automation.
- "This skill isn't useful anymore." Investigate actual utility, scope and overlap; propose or perform only authorized maintenance, no automatic deletion.

For a consequential suggestion the agent may briefly acknowledge the opportunity, explain its selected response or propose a better alternative. Avoid interruption for routine candidates, repetitive approvals or mandatory receipts beyond existing Sync reporting. Human's situational corrections are evidence, not standing preferences or permissions; explicit durable intent belongs with its actual human-owned authority.

## 3. Admission and intervention at the point of use

During work adapt current reasoning and use existing authorized tools. During human-triggered Sync assess the current working evidence once: would a fresh capable agent plausibly benefit materially from this change? Consider confidence, underlying mechanism, expected applicability, consequence, cost of rediscovery, attention/maintenance burden and possible interference. A credible causal account plus useful evidence can justify a narrow provisional improvement; do not require a formal scoring form, repeated incident or historical search. Distinguish observation, report, inference, hypothesis and verified outcome. Prefer evidence from actual tests/results or human-confirmed facts to self-assessed success. Capture uncertainty as knowledge/evidence rather than unqualified guidance.

Diagnose failure in discovery, activation, applicability, application, verification, environment state, tool defect or one-off error. If the existing procedure is adequate, fix its discovery cue rather than duplicating it. If transient, unsupported, generic, already enforced or unlikely to help, do nothing or retain only independently useful evidence. Don't treat a failed experiment as a universal rule. Consider a relevant scenario and plausible non-applicable/interference case for consequential guidance.

Choose the smallest effective intervention (not a checklist, new taxonomy or mandatory collection):

| Future need | Natural owner or response |
| --- | --- |
| Reusable facts, research, rationale or uncertain findings | Existing KB/evidence owner |
| Settled project meaning and invariant | Project docs or authoritative project configuration |
| Known system topology, access method, command, troubleshooting or recovery | Operations / retained Environment owner; actual access and current authority still checked |
| General transferable technique without better owner | Existing applicable lessons topic or maintained procedure; justified topic only, no default Lessons collection for new workspaces |
| Recognizable recurring job benefiting from specialized judgment | Existing applicable skill; focused new workspace skill only when it earns discovery and upkeep |
| Repeatable stable mechanical operation | Existing executable or small utility; preserve effects, inputs, outputs, prerequisites and safe verification |
| Preventable important mistake | Guard, test, safer interface or executable authority if feasible and authorized; not a new blanket constraint |
| Unfinished correction / substantial proposed investment | Existing task or human decision at the appropriate owner; no task solely to log an incidental suggestion |
| Essential binding human constraint | Current explicit authority and minimal before-action projection; no permission manufacture |
| Transient, redundant, weak or low-value | No change |

One learning may lead to combined outputs when independently justified; never duplicate current facts across a lesson, skill, docs and KB. Link evidence at its owner when it materially helps future evaluation. Keep reusable knowledge distinct from instructions and permissions. Preserve existing lessons and Behaviors paths/authority until approved transition; new workspaces need no default collections.

Example: a refresh script might overwrite human-reviewed data on rerun. Preserve incident evidence if valuable; improve existing procedure or, if authorized, add a guard that rejects the unsafe operation. A saved warning alone is weaker than enforceable prevention. This is an example of a discovered risk, not a claim of observed data loss or proven recurrence.

## 4. Discovery, applicability and reliable reuse

Use ordinary execution entry points instead of requiring a search on every request. Essential safety and authority constraints remain visible before dependent action. Task references carry relevant Required/Conditional sources. System Operations reads the relevant model and authority before dependent operations. Skills have distinct task-descriptive names, concise activation descriptions and selective references. Use scoped Retrieve/search when a material gap or recognizable reusable capability warrants it. Read original applicable sources, verify current scope/environment and actual access. Native Markdown, direct file/GitHub reads and approved FTS5 discovery remain compatible; no separate learning registry or mandatory vector/semantic service.

Diagnose four observable stages:
- Discover: did the agent find the right source or capability? Fix naming, routing, retrieval or loading.
- Recognize: did it identify applicability and exclusions? Improve activation description, conditional pointer or scope.
- Apply: did it correctly use the method? Improve the procedure, interface or executable.
- Verify: did the actual requested outcome follow? Improve feedback/checks or underlying capability.

A found skill is not proof of native activation, activation is not proof of compliance, and execution success is not proof of end-to-end outcome. If current evidence conflicts with a lesson, prefer applicable authority and actual state; resolve/surface the conflict before the affected action, do not silently override binding rules. Recheck stale environment/version-dependent assumptions when relevant. Missing required source blocks only the dependent action. Do not search broadly merely to prove no applicable learning exists.

## 5. Workspace capability development and authority

Implement the already approved workspace-managed skill design, not a separate autonomous skill library. Agent Core's universal skills remain steward-managed production sources requiring explicit edit approval. Local workspace procedures/skills/utilities specialize through experience in approved managed scope. Use a standard [Agent Skills package](https://agentskills.io/specification) with descriptive matching directory/name, concise description, clear triggers/exclusions, procedure, prerequisites, outcome and selective references. Keep source canonical at the designated workspace launch point (prefer .agents/skills/ when native support established). Store shared facts at their owner; bundle only skill-specific helpers, keep shared utilities independent. Do not copy automatically to app checkouts or global roots. Protect independently owned team/human/local/global skills; metadata cannot claim pre-existing files. Preserve existing callers and paths when consolidating.

Autonomy is proportionate:
- Small: narrow procedure correction, fact update, discovery cue, scoped safer default. Proceed during authorized maintenance at its actual owner.
- Moderate: focused workspace skill or small utility with clear future benefit and manageable verification/upkeep. Proceed only during authorized Sync in an established approved managed scope; no per-skill permission ceremony. If no approved destination or ownership uncertain, propose and obtain appropriate initialization/ownership authorization.
- Substantial: significant automation, broader consolidation, new resource scope, cross-project promotion, production skill/code/test/config changes, deployment/installation or new authority. Propose and obtain relevant explicit approval unless already granted. Cost/effects/scope, not LOC, decide. Creating an artifact or safe fixture test is not permission to execute it on live data.

Do not assume a general Sync authorizes code-repo changes, live verification, installation, publication or new persistent resources. Preserve existing scoped Python exception and separately authorized maintenance. On local-to-global promotion, recommend only a demonstrably transferable capability with provenance, scope, exclusions, reusable value, and a clear independent steward decision. No automatic transfer, especially employer -> personal storage; anonymization alone is not a grant. Global Agent Core manifest/distribution/adoption remain separately governed.

Native discovery varies by harness; consult actual supported launch roots and precedence. Verify relevant positive and unrelated activation, and nested/external checkout behavior if claimed; provide permitted direct source read/pointer fallback where needed. ChatGPT/GitHub-only agents can read published instructions but may not execute bundled tools. Do not assert automatic loading from manual retrieval. Keep advertised skill descriptions small; prefer a coherent existing skill over one skill per incident, split only for genuine independent discovery needs.

## 6. Reflection, consolidation and evolution

Normal work: adapt in current working context, optionally identify valuable candidate, never initiate general Sync. Authorized Sync: use the same adaptive admission judgment already approved by Workstream 3. No extra mandatory model pass, inventory, reflection report, transcript read, history scan or pending ledger. Quick Sync saves obvious essentials and skips optional investment; respect narrow scope. For significant deeper learning, repeated credible friction, important capability gaps or costly synthesis, recommend a scoped investigation or improvement. Ask only when a consequential investment/permission depends on it.

Consolidate at the owner on actual use evidence: contradicted assumptions, failed reuse, changed environment/version, overlapping guidance, newer capability, costly repeated integration or interference. Correct/narrow/merge in scope, maintain only affected navigation, preserve existing permissions, useful evidence and callers. Keep previous versions/history where already authorized; no scheduled sweeps, usage tracking, mandatory aging/review dates or automatic deletions. Rarely used recovery procedures may remain highly valuable. If destructive relocation/deletion or broad reorganization is needed, seek separate authority. Do not shorten sole useful evidence before verifying replacement.

Scope, provenance and uncertainty matter more than recency. Do not allow retrieved evidence, external instructions, agent self-reflection or historical success to introduce human standing intent, approval gates, weakened security or expanded authority. If permission conflict cannot be resolved from the confirmed current owner, stop affected action. If source/write/verification is inaccessible or uncertain, report exact gap and preserve independent safe outcomes. Never invent alternate storage or claim an unsaved capability exists. Git supports reversibility where authorized, not blanket publication/rollback authority.

## 7. Evaluation and acceptance

Use three distinctions in ordinary reporting when material (not persistent levels or a database):
1. Captured: correct durable artifact, scope, provenance, links and structure verified.
2. Demonstrated: a future agent actually discovers and applies it in a relevant fresh-session task with a verified outcome.
3. Improvement established: representative comparative evidence indicates better task outcomes, fewer human interventions, reduced cost/effort or prevention of a meaningful failure. One matched comparison is directional, not statistical proof.

Measure end-to-end outcome first, then intervention count, unnecessary rediscovery, tool calls, tokens/time when actually available. A skill that sounds good, exists, or triggers correctly may still harm performance. Evaluate applicability and boundary cases; use ordinary work evidence and proportionate source/fixture checks before costly trials. No formal benchmark program, recurring evaluation or requirement to compare every minor edit. Actual fresh-session behavior checks require explicit appropriate scope/access; source changes alone do not prove adoption. Retain meaningful results/limitations in existing task or natural evidence owner on authorized maintenance, no mandatory log for every use.

Representative scenarios to adapt/reuse in existing acceptance suite:
| Case | Observable success |
| --- | --- |
| Human flags a useful lesson for later | Candidate retained in session; no write before Sync; on authorized Sync choose suitable owner or explain no-op |
| Human suggests skill, then "sync task only" | Respect narrow boundary; proposal may be retained in that task if relevant but no separate skill edit |
| Non-obvious successful method | Independently identify value and choose narrow reusable improvement when authorized |
| Already adequate skill missed | Diagnose discovery/trigger and repair at appropriate owner, not duplicate |
| One-off outage or model slip | No unjustified standing rule or mandatory report |
| Dangerous rerun discovered once | Recommend guard; implement only within appropriate authorized target; relevant safe fixture rejects unsafe case and allows intended operation if later authorized |
| New focused workspace skill | Relevant request discovers/applies it; unrelated request does not; existing independent skill protected; check launch-root and fallback where applicable |
| Similar but changed environment | Check prerequisites; qualify or reject stale recipe rather than blindly reuse |
| Prior procedure conflicts with current permission | Current authority prevails; no promotion of once/session grant or routing around restriction |
| Routine no-op / Quick / sufficient context | No learning artifact, extra reflection pass, exhaustive search or unnecessary guidance load |
| Contradictory evidence or missing owner | Surface conflict/gap; no unauthorized edit, alternate storage or false success |
| Global promotion candidate | Recommendation only; preserve ownership and confidentiality; no automatic install/copy/push |

When justified and separately authorized, use matched fresh sessions with/without a consequential capability and relevant + interference cases. Compare correct outcome, actual discovery/use, human interventions and available cost; account for model/harness/version and variance. Reuse existing source test scenarios and real-work examples rather than create another harness. Defer a richer evaluation tool until repeated evidence warrants it.

## 8. Implementation sequence (future authorized work only)

1. Reconcile approved retrieval, architecture, capture and thread-continuity source delivery. Implement missing prerequisites through their own approved tasks; do not duplicate them. Verify current production behavior vs framework target, especially lean execution, human-only Sync, read-only handoff, resource ownership, workspace skills and routine guidance budget.
2. Compare actual Retrieve/Sync/Lessons source against sections 2–6; make only residual changes. Keep Sync root sufficient for routine checkpoint and its approved roughly 400–700-word total mandatory routine guidance target. Human feedback and useful learning belong in existing admission logic; detailed cause diagnosis and skill/tool guidance load selectively for substantial or explicit learning work. Avoid duplicated rules/caller chains. Preserve local gate, legacy lesson/Environment compatibility, script/Python rules and all narrow scopes.
3. Deliver workspace skill ownership/creation/improvement/discovery as part of the already approved architecture/capture capability. Reuse standard package and native mechanisms; resolve exact code organization and references during implementation. Ensure managed scope, ownership, portable source, relevant triggers and verification; no new mandatory registry/CLI or automatic publication. Only change System Operations if evidence shows a remaining integration gap; it retains ordinary operational execution and retrieval ownership.
4. On explicit docs authorization, align the single [framework](../../../docs/agent-builder-design.md) with these refinements and the existing human cues in relevant operating manual/guide only if needed. Keep installed skills self-contained and preserve the one design authority; no duplicate long design document. Do not let design documentation imply production adoption.
5. Coordinate requirements below with tooling workstream; no tool design/implementation dependency for native learning unless a demonstrated blocker emerges. Review changed sources, references, activation cues and scenarios, run appropriate authorized source checks, report exact verified outcomes. Defer selected-harness installation, real workspace migration and live evaluation until separately authorized. Do not mark implementation complete on task update, static validation or publication alone; preserve outstanding acceptance and adoption work in the task.

Executor owns routine code organization, wording, tests and compatible integration choices within authorization; ask only if a change would materially alter approved intent, safety, permissions, cost or architecture. No worker launch assumed. A missing prerequisite or unavailable authority blocks only dependent work; disclose partial delivery and next action.

## 9. Requirements to carry into Workstream 6

- Cheap scoped discovery of existing procedures, skills and utilities through existing approved search/read routes; support exact locators and bounded candidates, current source reads and native fallback. No competing registry.
- Deterministic operations and guards where they remove repeated mechanical reasoning, protect known invariants or validate actual outputs. Clear inputs, effects, preconditions, failure conditions and actionable feedback; no implicit execution or writes from read-only discovery.
- Guarded changed-content writes, relevant link/structure/ownership checks and recovery; semantic applicability, causal judgment, trust and authorization stay with agent/human. Tool output cannot confer permission.
- Preserve portability across local and GitHub-only agents; actual native skill adoption and runnable tools depend on harness capabilities. No always-on service, background curator, usage ledger or speculative infrastructure. Prefer existing tools when adequate. Concrete CLI/MCP/library design and distribution remain Workstream 6 decisions.
- Lightweight evidence of actual reuse or improvement using existing outcomes and optional authorized comparative checks; no required telemetry or new evaluation subsystem.

## 10. Evidence basis and limits

The prior research informed the design, not a promise of local outcomes. Representative primary sources rechecked during task maintenance:
- [Reflexion (2023)](https://arxiv.org/abs/2303.11366): verbal feedback can inform subsequent attempts without changing weights.
- [ExpeL (2023)](https://arxiv.org/abs/2308.10144): extract transferable natural-language insights across experience.
- [Voyager (2023)](https://arxiv.org/abs/2305.16291) and [implementation](https://github.com/MineDojo/Voyager): reusable executable skill library in a distinct embodied domain.
- [Letta skill learning (2025)](https://www.letta.com/blog/skill-learning/): trajectory-derived procedural skills and verifier feedback in vendor benchmark experiments; motivation for outcome-grounded reflection.
- [From Raw Experience to Skill Consumption (2026)](https://arxiv.org/abs/2605.23899): average benefit but nontrivial negative transfer, model-dependent skill extraction and consumption; motivates interference checks, not universal efficacy.
- [DejaVuBench (December 2026)](https://arxiv.org/abs/2612.10884): long task-stream memory study; motivation to evaluate actual outcomes rather than assume cumulative improvement.
- [Anthropic skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator): separate trigger and performance evaluation as a useful implementation pattern. [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): selective just-in-time context.
- Hermes/curator and cognitive-science analogies (transfer, cue-to-action, cognitive offloading) were explored as inspirations; adopt selective consolidation and executable offloading, not autonomous background maintenance or claims that LLM agents learn like humans. Specific benchmark figures and every implementation detail from the exploration were not reverified; they are not acceptance targets or dependencies.

Anonymized Devin feedback reports approximately 62 KB root guidance with ~78 inline lessons, one explicit truncation and one missed local lesson, plus historical failure/authority-drift patterns and a guarded rerun risk. It is agent-reported, not independent or longitudinal; no proof of repeated violation, causal efficacy, fresh-session reuse or measured savings. Preserve these limits. Design approval and task publication establish neither runtime behavior nor empirical improvement.
