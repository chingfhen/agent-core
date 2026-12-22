# Task: Introduce Adaptive Delegation

**File:** `tasks/2026-12/delegation/2026-12-10--adaptive-implementation-delegation.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-22
**Status:** Closed

**Closure Reason:** Superseded by [Consolidate Ambitious Execution](../playground/2026-12-16--design-ambitious-and-experimental-building.md). The canonical cutover was verified on `main` at [1e84148](https://github.com/chingfhen/agent-core/commit/1e84148c5062a3428c8dbf4e27ec995544f3b9ae); the standalone Adaptive Delegation rollout ended before installed adoption.

**Goal:** Improve implementation productivity through intelligent, resource-conscious native subagent use, without human orchestration, unnecessary interruptions, or disproportionate quota consumption. Completing the user's actual task remains primary.

**Deliverables:** The `adaptive-delegation` skill and reference, Agent Builder task contract, catalogue and manifest reconciliation, archived former source, design rationale and KB research record were delivered and statically verified. The unperformed installed adoption and behavior checks no longer belong to this task.

**Success Bar:** An executing agent proactively recognizes material opportunities and delegates only when the expected incremental benefit warrants the cost. It uses minimal effective workers, adapts to actual implementation state, continues directly when unsupported or unhelpful, retains parent accountability, and exposes actual delegation with a consistent lightweight cue. Planning remains free of compulsory delegation decisions. No new orchestration infrastructure, unapproved costs, overlapping writers, approval ceremony or unnecessary reporting. Source delivery is distinguishable from installed adoption and observed effectiveness.

**Chosen Direction:** Human approved adaptive execution-owned delegation and the name `adaptive-delegation` on 2026-12-13. Conservative one-worker default with justified expansion; research-informed heuristics authored into the skill; native cross-harness capabilities only; two layers of observability. Preserve scope, resource and permission boundaries. Detailed implementation plan below.

**Current State:** Original source delivered on `main` in [2d1bfed](https://github.com/chingfhen/agent-core/commit/2d1bfed67a162b801c96cfec6f75838a73bbeb1a); KB research was indexed in [3ec8087](https://github.com/chingfhen/knowledge-base/commit/3ec808717a7288a5f8e3e308aeb2bb6e741b7ae1). The source and reference are now archived byte-for-byte and deselected. Installed state and live efficacy were not verified.

**Next Action:** None for this closed task. The successor owns separately authorized Mobile adoption, checking retirement or preservation of the predecessor copies, and observing useful real work.

**Residual checks:** General safe retirement is now [delivered](../skill-design/2026-12-10--retire-unused-skills.md). A selected-harness sync can retire unchanged fingerprint-owned copies and preserves modified or unowned copies. No installed state, runtime behavior or quota effects were established by this cutover.

## 1. Historical intent and rationale

The November 18 and November 24 designs addressed observed underutilization by introducing worker approval and eventually shifting the entire strategy to planning. This made opportunities deliberately visible but restricted adaptation: the planner has less implementation evidence, and executors are forbidden to exploit unplanned opportunities. The user now wants autonomy analogous to Grilling and YAGNI: the capability should create value without requiring the human to remember it, choose workers or supervise ordinary allocation decisions.

- Delegation frequency is not success; appropriate utilization and net productivity are. Neither passivity nor aggressive usage is desirable.
- The main **executing** agent owns delegation decisions, not the agent collaborating with the human on intent/design/plans. Do not routinely raise delegation in planning conversations or encode a worker plan as a prerequisite to implementation. Explicit human constraints remain binding.
- Proactive activation during real implementation (including natural proceed/implement/execute cues in context); these are examples, not required keywords. No automatic activation during planning, routine maintenance, or merely because a task exists. Implementation-first, with supporting investigation, debugging, testing or review when directly useful to implementation; do not turn it into a universal research coordinator.
- The skill author owns research distillation, useful heuristics and guardrails. The executor applies these to live evidence rather than performing fresh delegation research. This division is a design philosophy; do not burden the production skill with an explanation of the author role.
- Human retains authority over consequential resource, scope and security boundaries; execution strategy within ordinary authorized work is agent-owned. Remove per-task worker design and per-worker conversational approval as general prerequisites, not independent permissions or explicitly narrower historical approvals.
- The user's ChatGPT Plus quota and other constrained model allowances matter. More tokens may be justified by worthwhile quality, speed or context isolation, but invisible sustained consumption without commensurate benefit is a failure.

## 2. Historical production contract (design rationale)

The original contract kept the root concise and self-sufficient for ordinary execution, with a supporting reference for complex decomposition, coordination or model selection. The following preserves the original design rationale and scope.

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
- Accepted permission interpretation: ordinary in-scope worker allocation may use native configured capabilities under the same authorized task, existing resource allowance and permissions once this contract is explicitly adopted. It is not a blanket spending grant, new credential authority, or authority to expand scope/branch/worktree/publication/deployment. If a necessary action exceeds actual authority, obtain the relevant permission or use direct execution. Do not require a separate universal standing-budget registry or invent a numeric cost cap. A skill cannot enforce a quota ceiling where the harness has no such controls.

### Cross-harness fallback, handoff, accountability

- Use only actual available native subagent facilities (e.g. OpenCode, Codex, Claude Code, Pi/Devin where supported); no assumption of identical model, effort, permission, isolation or telemetry interfaces. No setup/install/configure tools merely because the skill activates.
- Unsupported, unavailable, unsafe or uneconomic delegation: continue directly without interruption or an obligatory explanation. If the user specifically requires delegation and it cannot be satisfied, report that limitation rather than imply compliance. Do not make delegation a task prerequisite.
- Give workers clear bounded objectives, relevant source-of-truth references, allowed scope, meaningful acceptance checks and material stop conditions. Use minimal sufficient context. Ensure actual worker permissions respect user/project confidentiality; child sessions alone do not imply filesystem isolation or narrower permissions.
- No competing writers; use safe non-overlapping ownership and verified isolation for concurrent mutations, otherwise serialize or perform directly. Preserve Git and external action gates. Parent inspects actual artifacts/diffs and integrates/verifies behavior, not just worker assertions. Recover directly when sensible; stop/escalate only for real scope/permission or task blockers.

### Two layers of observability

Preserve the existing universal skill-load acknowledgement, grouped where appropriate (e.g. `Skills loaded: adaptive-delegation, yagni`). It means guidance was loaded, not that a worker was launched.

When actual delegation occurs, use the consistent cue **Adaptive Delegation:** with a short natural description of what was delegated and why; at relevant completion convey the actual contribution/results, significant failure or fallback if useful. Model or usage may be included when readily available and meaningful; no mandatory telemetry, receipt format beyond the stable cue, separate report, repeated no-delegation explanations, or new task fields. Do not imply a proposed or failed launch succeeded.

## 3. Original delivery and cutover

**Source delivery (2026-12-13):** [2d1bfed](https://github.com/chingfhen/agent-core/commit/2d1bfed67a162b801c96cfec6f75838a73bbeb1a) on main implements the execution-owned skill and optional reference, replaces its manifest entry, archives the two old files byte-identically, and replaces the mandatory planning/worker receipt contract in Agent Builder Tasks. The skill catalogue and Agent Builder design doc reflect the new ownership; the Skill Design Guide preserves the author/executor distinction. Manifest retains 24 selected skills, with every selected root present. No new runtime code, dependency, orchestration or budget registry.

**Knowledge capture:** [When adaptive subagent delegation is worth its cost](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-13--adaptive-delegation-research.md) and December record index were saved to the selected private KB on main in [3ec8087](https://github.com/chingfhen/knowledge-base/commit/3ec808717a7288a5f8e3e308aeb2bb6e741b7ae1), with direct readback. Google Research and OpenCode docs were accessible; Anthropic and OpenAI source-index excerpts supplied relevant evidence, with retrieval limitations recorded. The newer coding preprint's full text could not be retrieved; no quantitative findings from it were promoted. No performance or quota guarantees are claimed.

**Verification performed:** staged-content consistency checks and direct main readback confirmed both observability layers, conservative allocation and direct fallback, absence of the old active production source, manifest replacement, all 24 selected roots, preservation of explicit task restrictions and legacy gates, removal of the old task strategy, archive SHA identity, catalogue and docs integration, and KB navigation. This is static source verification; scenario expectations below have not been executed in a live harness. No Python/runtime code changed, so no engineering suite was run.

**Deferred at original delivery:** Safe automatic retirement had not yet been delivered when adoption was deferred. Both the retirement mechanism and the later canonical Ambitious Execution replacement are now delivered. Standalone rollout was superseded before adoption; this record confers no installation authority.

## 4. Historical source scenarios and deferred adoption

The original source-level review used these representative expectations:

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

The original adoption proposal favored ordinary user-directed development over a dedicated benchmark and distinguished activation, useful contribution, human interruptions, fallback, and any exposed usage. These observations were deferred and were not made for Adaptive Delegation. Use the successor's acceptance conditions for any future authorized validation.

## 5. Research context for the skill author

Prior discussion and existing skill references identify these promising sources; verify details before durable KB capture, and use the smallest sufficient evidence set. Do not require the executor of ordinary implementation to read them.

- [Anthropic: multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) — scoped worker instructions, independent context, parallel exploration and token overhead. Reported research token ratios are workload-specific, not coding quota multipliers.
- [Anthropic: when/how to use multi-agent systems](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) and [when to fold subagents into the main loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) — context isolation, specialization, parallel work, and avoiding coordination overhead.
- [Google Research: scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) — workload dependence and coordination trade-offs; parallelizable versus sequential work.
- [When Sub-Agents Work in Parallel](https://arxiv.org/abs/2610.10263) — prior skill cites mixed coding outcomes; verify actual paper, methodology and applicability before relying on quantitative details.
- [OpenCode agents](https://opencode.ai/docs/agents), [Codex subagents](https://developers.openai.com/codex/subagents), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) — consult current official docs where needed; documentation does not verify actual installed configuration.
- [Freehand](https://arxiv.org/abs/2612.02442) and Agent Core guiding principles — support reducing unnecessary prescription and using runtime intelligence; not proof of this proposed skill's effectiveness.

## Permission boundary

The human approved the design and task capture on 2026-12-13, then explicitly instructed implementation and writing the skill into main. This authorized the scoped canonical production/manifest/Agent Builder/docs delivery, planned private KB capture and this task/index checkpoint. No approval was given for consumer migration, installed-copy cleanup, live worker launch, paid experiment, provider/configuration change or unrelated work. Existing narrower permissions prevail. New default delegation strategy in the skill is not a retroactive grant for explicitly restricted tasks or new spending.

## Historical context

- [Archived Adaptive Delegation skill](../../../archive/skills/2026-12-22--adaptive-delegation/SKILL.md) and [complex-execution reference](../../../archive/skills/2026-12-22--adaptive-delegation/references/delegation-design.md) — prior behavior.
- [Safe skill retirement](../skill-design/2026-12-10--retire-unused-skills.md) — delivered ownership-safe reconciliation, independent of live adoption.
- [Steward guidance](../../../AGENTS.md), [Skill Design Guide](../../../docs/skill-design-guide.md), [Agent Builder Sync](../../../skills/agent-builder-sync/SKILL.md) and [Tasks reference](../../../skills/agent-builder-sync/references/tasks.md) — maintenance and authority.
- [Manifest](../../../personal-skills.toml), [skills catalogue](../../../docs/skills-catalog.md), [Agent Builder design](../../../docs/agent-builder-design.md) — current source integration and rationale.
- [Archived former skill](../../../archive/skills/2026-12-13--delegate-implementation/SKILL.md) and [November planning-owned design](../../2026-11/delegation/2026-11-24__make-delegation-a-planning-decision.md) — historical only.
- [Research KB record](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-13--adaptive-delegation-research.md) — evidence, source limitations and practical implications.
- [Minimal skill observability](../agent-observability/2026-12-03--validate-minimal-skill-observability.md) — activation vs actual utilization and validation.

**Continuation:** Use [Consolidate Ambitious Execution](../playground/2026-12-16--design-ambitious-and-experimental-building.md) for the successor's separately authorized adoption.
