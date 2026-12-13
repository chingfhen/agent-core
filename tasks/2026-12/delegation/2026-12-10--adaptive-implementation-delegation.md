# Task: Introduce Adaptive Delegation

**File:** `tasks/2026-12/delegation/2026-12-10--adaptive-implementation-delegation.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-13
**Priority:** Next
**Status:** Active

**Goal:** Improve implementation productivity through intelligent, resource-conscious native subagent use, without human orchestration, unnecessary interruptions, or disproportionate quota consumption. Completing the user's actual task remains primary.

**Deliverables:** Rebranded `adaptive-delegation` skill and selective supporting guidance; reconciled Agent Builder execution/task contract, catalogue, manifest and safe retirement of the old skill; accepted design rationale in Agent Core docs and reusable research findings in the personal KB; proportionate source verification and a plan for ordinary-use observation after harness adoption.

**Success Bar:** An executing agent proactively recognizes material opportunities and delegates only when the expected incremental benefit warrants the cost. It uses minimal effective workers, adapts to actual implementation state, continues directly when unsupported or unhelpful, retains parent accountability, and exposes actual delegation with a consistent lightweight cue. Planning remains free of compulsory delegation decisions. No new orchestration infrastructure, unapproved costs, overlapping writers, approval ceremony or unnecessary reporting. Source delivery is distinguishable from installed adoption and observed effectiveness.

**Chosen Direction:** Human approved adaptive execution-owned delegation and the name `adaptive-delegation` on 2026-12-13. Conservative one-worker default with justified expansion; research-informed heuristics authored into the skill; native cross-harness capabilities only; two layers of observability. Preserve scope, resource and permission boundaries. Detailed implementation plan below.

**Current State:** Design discussed and approved in principle; current production `delegate-implementation` and Agent Builder tasks reference still enforce planning-owned worker decisions. Human reports rarely seeing OpenCode subagents used and difficulty integrating the former skill; causal explanation is unverified. No source redesign, worker trial, live harness change or KB/docs capture performed in this session.

**Next Action:** On explicit implementation authorization, inspect current source and retirement support, implement the scoped plan below, verify and report. Do not reopen approved design absent material contradictory evidence. Research capture and docs maintenance are planned for the authorized implementation/closeout, not this task-only sync.

**Blockers:** Production skill edits and related publication require explicit implementation approval under steward rules. Safe installed-copy retirement must be established before claiming a clean rename/adoption; live harness capabilities and value remain unverified.

## 1. Accepted intent and rationale

The November 18 and November 24 designs addressed observed underutilization by introducing worker approval and eventually shifting the entire strategy to planning. This made opportunities deliberately visible but restricted adaptation: the planner has less implementation evidence, and executors are forbidden to exploit unplanned opportunities. The user now wants autonomy analogous to Grilling and YAGNI: the capability should create value without requiring the human to remember it, choose workers or supervise ordinary allocation decisions.

- Delegation frequency is not success; appropriate utilization and net productivity are. Neither passivity nor aggressive usage is desirable.
- The main **executing** agent owns delegation decisions, not the agent collaborating with the human on intent/design/plans. Do not routinely raise delegation in planning conversations or encode a worker plan as a prerequisite to implementation. Explicit human constraints remain binding.
- Proactive activation during real implementation (including natural proceed/implement/execute cues in context); these are examples, not required keywords. No automatic activation during planning, routine maintenance, or merely because a task exists. Implementation-first, with supporting investigation, debugging, testing or review when directly useful to implementation; do not turn it into a universal research coordinator.
- The skill author owns research distillation, useful heuristics and guardrails. The executor applies these to live evidence rather than performing fresh delegation research. This division is a design philosophy; do not burden the production skill with an explanation of the author role.
- Human retains authority over consequential resource, scope and security boundaries; execution strategy within ordinary authorized work is agent-owned. Remove per-task worker design and per-worker conversational approval as general prerequisites, not independent permissions or explicitly narrower historical approvals.
- The user's ChatGPT Plus quota and other constrained model allowances matter. More tokens may be justified by worthwhile quality, speed or context isolation, but invisible sustained consumption without commensurate benefit is a failure.

## 2. Proposed production contract (implementation guidance)

Keep the root concise, self-sufficient for ordinary execution, and use a supporting reference only for unusually complex decomposition, coordination or model selection. Final wording, precise structure and necessary source edits are executor-owned within this approved direction.

### Opportunity heuristics

Translate research into concrete, selective rules of thumb. Do not mandate a checklist, dedicated planning pass, worker count or research query. Favor delegation where there is a credible material advantage over competent direct execution:

- Independent bounded implementation with stable interfaces and an inspectable/testable output; parallelism only when work can proceed independently.
- Context isolation for substantial supporting investigation, with a condensed useful result instead of dumping lengthy intermediate context into the parent.
- Independent tests/review of consequential changes or separable debugging hypotheses where extra perspective is valuable and the parent can evaluate results.
- Specialization or a sufficiently capable cheaper/lower-effort model where actually available; same-model delegation can be useful for isolation or concurrency, not inherently cheaper.

Prefer direct execution for routine/small edits, unclear intent or unsettled interfaces, strongly sequential or tightly coupled changes, high coordination or briefing overhead, and work easier to complete than hand off. Retain shared security/consistency invariants and integration under one accountable parent. Large tasks alone do not justify a swarm. Reassess as execution reveals new opportunities; no need to stop for replanning an ordinary in-scope strategy.

### Resource restraint and autonomy

- Ordinary single-agent execution is the baseline. Prefer the smallest effective allocation, initially one worker, expand only when additional independently valuable work justifies it. This is a conservative default, not a hard cap or a requirement to spawn one.
- Compare expected end-to-end benefit against setup, worker inference/tools, duplicated context, coordination, verification, retries and quota consumption. No fake cost estimates or compulsory budget arithmetic; use actual resource/usage information when readily exposed. With uncertain quota/model cost be more restrained, not categorically inactive.
- Avoid duplicating worker assignments in the parent; independent verification is not redundant implementation. Use minimal sufficient context and bounded outputs, stop when useful work is done. No speculative workers, recursive delegation by default, automatic retry cascades or parallel workers doing substantially the same task without a distinct justification.
- Prefer proportionate models/effort when selection is supported; don't invent or claim settings, savings or quotas. Never silently introduce new paid providers, purchases, higher-cost upgrades or expand approved spending to enable delegation. Honor configured budget/attempt limits and narrower human instructions.
- Proposed permission interpretation: ordinary in-scope worker allocation may use native configured capabilities under the same authorized task, existing resource allowance and permissions once this contract is explicitly adopted. It is not a blanket spending grant, new credential authority, or authority to expand scope/branch/worktree/publication/deployment. If a necessary action exceeds actual authority, obtain the relevant permission or use direct execution. Do not require a separate universal standing-budget registry or invent a numeric cost cap. A skill cannot enforce a quota ceiling where the harness has no such controls.

### Cross-harness fallback, handoff, accountability

- Use only actual available native subagent facilities (e.g. OpenCode, Codex, Claude Code, Pi/Devin where supported); no assumption of identical model, effort, permission, isolation or telemetry interfaces. No setup/install/configure tools merely because the skill activates.
- Unsupported, unavailable, unsafe or uneconomic delegation: continue directly without interruption or an obligatory explanation. If the user specifically requires delegation and it cannot be satisfied, report that limitation rather than imply compliance. Do not make delegation a task prerequisite.
- Give workers clear bounded objectives, relevant source-of-truth references, allowed scope, meaningful acceptance checks and material stop conditions. Use minimal sufficient context. Ensure actual worker permissions respect user/project confidentiality; child sessions alone do not imply filesystem isolation or narrower permissions.
- No competing writers; use safe non-overlapping ownership and verified isolation for concurrent mutations, otherwise serialize or perform directly. Preserve Git and external action gates. Parent inspects actual artifacts/diffs and integrates/verifies behavior, not just worker assertions. Recover directly when sensible; stop/escalate only for real scope/permission or task blockers.

### Two layers of observability

Preserve the existing universal skill-load acknowledgement, grouped where appropriate (e.g. `Skills loaded: adaptive-delegation, yagni`). It means guidance was loaded, not that a worker was launched.

When actual delegation occurs, use the consistent cue **Adaptive Delegation:** with a short natural description of what was delegated and why; at relevant completion convey the actual contribution/results, significant failure or fallback if useful. Model or usage may be included when readily available and meaningful; no mandatory telemetry, receipt format beyond the stable cue, separate report, repeated no-delegation explanations, or new task fields. Do not imply a proposed or failed launch succeeded.

## 3. Implementation plan

1. **Ground current integration and safety.** Read current production skill and reference, Agent Builder task contract and root, relevant design guide/observability conventions, manifest/catalogue and actual retirement/distribution mechanism. Targeted search active source/config/docs/tests for old name and mandatory planning contract; historical records remain evidence, not active instruction. Inspect safe-retirement workstream outcome before selecting rename strategy. No broad repository cleanup.
2. **Replace skill.** Rebrand to `skills/adaptive-delegation/SKILL.md`; write proactive execution-oriented description and compact research-informed contract above. Adapt `references/delegation-design.md` only if useful for uncommon complexity, preserve nonduplicative guidance, remove planning-only mandates. Retain historical original through established archive conventions where appropriate. No duplicate active skills or alias workflows.
3. **Reconcile task ownership.** Remove the mandatory delegation decision, planning-time trigger, execution ban on opportunistic delegation and mandatory planned-versus-actual receipt in `skills/agent-builder-sync/references/tasks.md`. Replace with a minimal pointer/boundary if useful; adaptive-delegation owns runtime strategy, Agent Builder owns state, permissions and consequential actual outcomes. Inspect directly affected root/other active references for contradiction. Ordinary task writing/execution needs no forced subagent pass. Preserve existing explicitly restrictive task permissions and historical decisions; do not bulk rewrite old tasks or treat this change as retroactive worker approval.
4. **Rename/distribute safely.** Replace manifest entry in `personal-skills.toml`, reconcile catalogue and directly affected active references. Reuse the approved normal-sync safe-retirement approach if implemented and applicable. If not available, coordinate with that workstream and choose a bounded safe migration within authorized scope or explicitly defer installed adoption; never assume deselection deletes old copies, remove unowned/modified copies, or publish contradictory active guidance. Do not invent another registry or custom orchestrator. Preserve separate harness installation authorization.
5. **Retain knowledge.** During authorized docs/KB sync read Agent Builder Sync's docs and KB references and relevant backend guidance. Capture accepted design/rationale at the canonical Agent Core doc owner (catalogue points to current skill; Skill Design Guide may receive a small nonredundant clarification of author/executor responsibility if not already covered). Capture reusable research findings and trade-offs in `chingfhen/knowledge-base`, main, `knowledge-base/` through established KB conventions; verify source details and distinguish research-specific results from general heuristics and untested Agent Core predictions. No unrequested broad KB synthesis. Preserve locators and outcomes in this task. If a destination is inaccessible, report pending capture rather than substitute storage.
6. **Verify and deliver.** Check coherent source, old active references, selected manifest, safe retirement interaction, permissions, activation/cue, concise root/reference split and no regression in unrelated task/Git contracts. Use existing focused tests for actual code/distribution changes when authorized; do not invent a new testing service. Verify Git delivery per applicable current workflow and explicit scope. Record actual changed files, verification, residual risks and next action; update task/index only with authorization.

## 4. Verification and adoption

Source-level review should cover representative scenarios (not a required paid benchmark):

| Scenario | Expected behavior |
| --- | --- |
| Human and agent exploring design / planning a large feature | No routine delegation activation or worker-plan deliverable. |
| Authorized substantial implementation with separable component | Recognizes opportunity; may allocate one scoped worker, parent retains integration. |
| Valuable independent work emerges after execution begins | Adapt within existing authorized resource/scope constraints without forced replanning. |
| Simple fix, tightly coupled mutation, or low incremental benefit | Complete directly; no worker ceremony. |
| Large task with multiple independent valuable work units | Justified bounded expansion possible; no arbitrary swarm. |
| Harness lacks subagents or exposes no model selector | Continue normally if delegation unavailable; do not fabricate control or claim settings. |
| Shared checkout/conflicting writes, restricted tool access or extra cost required | Safe serialization/direct work or real permission escalation, never bypass. |
| Worker fails or result is unreliable | Parent verifies actual state and recovers directly when sensible; no retry cascade. |
| Skill loaded, no worker launched / actual worker used | Existing load acknowledgement / consistent Adaptive Delegation cue; no false utilization claim. |
| Existing task with explicit no-worker or other narrower authority | Preserve that restriction; new default is not retroactive approval. |

For adoption, prefer ordinary user-directed development (especially substantial TripVerge work on OpenCode) rather than a dedicated benchmark. Observe actual activation and utilization, useful outcomes, human interruptions, failures/fallbacks, elapsed time and quota/model usage where exposed. Compare against experience with ordinary direct execution; no precise causal or savings claim without comparable evidence. If frequent irrelevant workers, unexpectedly fast quota depletion, degraded quality or passivity occurs, investigate actual traces and adjust/retire based on observed causes. Separate canonical source delivery, installed adoption and actual behavioral efficacy. A representative runtime trial or installation is separately authorized; do not launch workers simply to prove this task.

## 5. Research context for the skill author

Prior discussion and existing skill references identify these promising sources; verify details before durable KB capture, and use the smallest sufficient evidence set. Do not require the executor of ordinary implementation to read them.

- [Anthropic: multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) — scoped worker instructions, independent context, parallel exploration and token overhead. Reported research token ratios are workload-specific, not coding quota multipliers.
- [Anthropic: when/how to use multi-agent systems](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) and [when to fold subagents into the main loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) — context isolation, specialization, parallel work, and avoiding coordination overhead.
- [Google Research: scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) — workload dependence and coordination trade-offs; parallelizable versus sequential work.
- [When Sub-Agents Work in Parallel](https://arxiv.org/abs/2610.10263) — prior skill cites mixed coding outcomes; verify actual paper, methodology and applicability before relying on quantitative details.
- [OpenCode agents](https://opencode.ai/docs/agents), [Codex subagents](https://developers.openai.com/codex/subagents), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) — consult current official docs where needed; documentation does not verify actual installed configuration.
- [Freehand](https://arxiv.org/abs/2612.02442) and Agent Core guiding principles — support reducing unnecessary prescription and using runtime intelligence; not proof of this proposed skill's effectiveness.

## Permission boundary

On 2026-12-13 the human approved the Adaptive Delegation direction and requested detailed task plans saved to Agent Core. This authorizes updating this existing task and directly affected index on main only. It does not yet authorize production skill/doc/KB changes, source delivery, harness installation, migration/cleanup, live worker launches, paid experiments, provider changes or unrelated project work. Later explicit implementation authorization must establish the actual scope and publication authority, including planned docs/KB capture if requested then. Preserve narrower repo/workplace/tool permissions. No new spending grant is created by this task. Existing past approved worker arrangements remain bounded by their actual approvals.

## Resume context

Required for source work: [steward guidance](../../../AGENTS.md), [Skill Design Guide / guiding principles](../../../docs/skill-design-guide.md#guiding-principles), [current delegation skill](../../../skills/delegate-implementation/SKILL.md) and [reference](../../../skills/delegate-implementation/references/delegation-design.md), [Agent Builder Sync](../../../skills/agent-builder-sync/SKILL.md) and [tasks contract](../../../skills/agent-builder-sync/references/tasks.md), [manifest](../../../personal-skills.toml), [skills catalogue](../../../docs/skills-catalog.md).
- [Safe skill retirement](../skill-design/2026-12-10--retire-unused-skills.md) — dependency for clean installed rename; inspect current implementation, not only task claims.
- [Previous planning-owned design](../../2026-11/delegation/2026-11-24__make-delegation-a-planning-decision.md) and [original budget-gated design](../../2026-11/delegation/2026-11-18__implement-budget-gated-subagent-delegation.md) — historical rationale and safeguards, not new execution instructions.
- [Trustworthy Git delivery](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) — separate delivery workstream; preserve current binding permissions.
- [Minimal skill observability](../agent-observability/2026-12-03--validate-minimal-skill-observability.md) — existing universal acknowledgement and distinction between static delivery and observed use.
- For later authorized durable capture: [docs maintenance](../../../skills/agent-builder-sync/references/docs.md), [KB maintenance](../../../skills/agent-builder-sync/references/knowledge-base.md) and confirmed remote KB route in steward guidance. Research links above are the selective evidence entry points.

**Resume cue:** Resume Adaptive Delegation in Agent Core at this task. Read approved design and current source; on explicit implementation authorization, deliver the scoped execution-owned redesign, safe rename, Agent Builder reconciliation, research/docs capture and proportionate verification. Do not introduce orchestration or require worker deployment.
