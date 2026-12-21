---
title: Resource-Aware Execution — Framework and Foundations
description: Durable design principles for achieving more ambitious agent outcomes with proportionate inference, resource allocation, and recoverable execution.
updated: 2026-12-21
---

# Resource-Aware Execution — Framework and Foundations

**Status: First design draft, 2026-12-21.** The human endorsed the intent and broad direction in collaborative exploration. This framework is the proposed anchor for one portable skill; its detailed operating contract, optional tooling, and adoption remain to be reviewed and separately authorized. It does not describe deployed behavior or grant spending, provider access, or execution authority.

## North star

Enable agents to undertake more valuable, ambitious work with greater confidence that they will deliver the intended outcome despite finite inference resources. The primary task remains primary.

Resource awareness is an enabling capability, comparable to Agent Builder: it should improve ordinary work while drawing little attention to itself. We are optimizing **accomplished, verified work**, not tokens, model usage, benchmark rank, or delegation frequency. A resource-aware agent must not silently lower the required quality, remove scope, or skip necessary verification to save resources. It should spend more where that creates material value, and less where it does not.

This work was motivated by the human's ambition to entrust agents with larger complete undertakings and explore more possibilities without repeatedly stalling on subscription limits. Ambitious Thinking discovers more valuable outcomes; Ambitious Execution pursues an authorized outcome through obstacles and delivery; Resource-Aware Execution makes available intelligence and other resources go further. Each remains independently useful and optionally composable; none is a required prerequisite.

## Design principles

1. **Quality is a constraint, not a discountable objective.** Match the required reasoning, tool capabilities, reliability, confidentiality, and verification to the task. Model choice is not a proxy for verified correctness. If the quality bar cannot be satisfied with authorized resources, preserve state and surface the real constraint instead of presenting degraded work as complete.
2. **Optimize total useful work, not unit cost.** Account for rework, context transfer, duplicated inference, iteration, latency, infrastructure, human attention, and interruption risk. Sometimes the stronger model first is more economical than rescuing a weak result. More inference can be worthwhile when it improves the outcome sufficiently.
3. **Opinionated defaults before deliberation.** The skill author does the research, distills practical heuristics, and establishes good default choices. The executing agent adapts those choices to current evidence, not a new optimization project on every invocation. Ordinary or small work should proceed directly when resource analysis has little marginal value.
4. **Optimize by exception.** Reconsider allocation at a consequential decision, a meaningful change of work, resource pressure, failed verification, or an unavailable provider. Avoid a mandatory preflight, per-tool-call router, quota report, or repeated model-selection thinking. The economics of the resource-awareness activity itself matter.
5. **Prefer mechanical computation and native mechanisms.** Deterministic filtering, pricing arithmetic, retrieval, tests and existing harness controls should do what they can cheaply and reliably. Use models for judgment. Reuse native provider catalogs, quota interfaces, subagents, compaction, budgeting and recovery before creating custom services.
6. **Separate durable policy from changing facts.** Model names, benchmark versions, model availability, prices, metering, subscription structure and current user permissions evolve. Keep them replaceable outside the stable skill contract. Do not assume an API price predicts a subscription's quota draw.
7. **Be resilient, honest, and bounded.** Unknown capacity is unknown, not zero or unlimited. Optional signals and facilities degrade gracefully. Preserve recoverable progress where authorized; distinguish anticipation of an interruption from the infrastructure's ability to resume after it. Never bypass costs, restrictions, data boundaries, or explicit task/harness permissions.
8. **Prefer simple foundations and observed improvement.** No trained router, mandatory evaluation pipeline, orchestration platform, new memory subsystem, multi-benchmark aggregator, or elaborate scoring engine without demonstrated need. Measure usefulness through actual work and refine when evidence warrants it.

## Resource-aware execution as a capability

These are promising areas of behavior, not a fixed set of phases, required reports, skill dependencies or final taxonomy. The skill should encode only techniques that materially change useful behavior.

| Area | Appropriate default |
| --- | --- |
| Model and effort allocation | Use sufficient capability for the task or work unit; conserve scarce premium inference where less expensive intelligence is adequate. |
| Resource diversification | Use independent, connected, authorized capacity when beneficial; recognize shared meters and do not assume every model has an independent quota. |
| Context economy | Retrieve sufficient high-signal context, avoid revisiting settled work unnecessarily, use native caching/compaction when useful, and transfer only enough context for a worker or resumption. |
| Deterministic work | Prefer ordinary reliable computation, tools, scripts, search, tests, and targeted edits over asking models to reproduce mechanical work. |
| Prevent rework and protect quality | Clarify consequential uncertainty and verify cheaply where possible; escalate intelligence or investigate when evidence shows the current approach is insufficient. |
| Continuity and recovery | Anticipate material resource pressure; preserve state through existing authorized mechanisms; use bounded native fallback or stop safely with a meaningful recovery path. |

The operating posture is **select, execute, observe, adapt** as part of the primary work. It is not a new planning workflow. Most work needs only a default, if any special resource action at all.

### Allocation and escalation

A model's fit is task-specific: a good reasoner may not be a reliable autonomous lead for a prolonged engineering task. Consider required capabilities such as tool use, context size, coding, research, design, modalities, integration, and verification. Short, independent and inspectable work can be a good fit for economical workers; tightly coupled, high-consequence or hard-to-verify work may warrant a stronger lead directly. A cheaper lead with selective escalation may also be appropriate. Do not mandate a premium parent, a model switch or workers.

Prefer a sufficiently capable economical route when the result can be evaluated and recovery is cheap. Start stronger when failure or rework would be costly or difficult to detect. Escalate after material evidence of insufficiency, not mere uncertainty; bound retries and preserve the quality bar. Verify actual artifacts or behavior rather than relying on a worker's confidence. No compulsory second-model review.

At a meaningful allocation decision, use available trustworthy signals: task/role, allowed models and tools, current or last-known capacity, cost/allowance structure, required quality and local evidence. Hard constraints (authorization, privacy, availability, required capability and approved expenditure) filter candidates before cost-quality comparison. Consider likely end-to-end burden. Avoid false precision or elaborate numerical optimization; a small set of credible defaults is usually sufficient.

### Quota and recovery are separate from model choice

Money, included allowance, latency and availability are different resources. Inclusion in a subscription does not mean inference has no opportunity cost. A low API price is not necessarily low quota consumption. Multiple models on the same shared allowance cannot create independent capacity merely by switching among them.

Proactively use economical capacity and protect enough capability to finish critical work where signals and task size warrant it. Recheck changing live signals only when useful. A transient rate limit, exhausted allowance, insufficient credit, context limit, poor result and security/permission error require different responses. Retry transient faults with bounded backoff where supported; do not retry a spent allowance until a genuine reset or permitted alternative. A safety or authorization failure is not a reason to route around the restriction. Check actual state before repeating a possibly completed side effect.

A skill cannot execute after its controlling model stops receiving inference. Native provider/model failover, an independently functioning harness control loop, or human resumption is necessary for such recovery. Same-provider balance fallback differs from cross-provider recovery, which differs from selecting a worker before the parent stalls. Do not promise unattended recovery merely because a skill, alternate model, or child session exists. Preserve existing task/context permissions; no automatic Agent Builder Sync or extra checkpoint ledger. Existing saved task, artifacts, native session state and authorized handoff are preferred continuity mechanisms.

Use existing authorized included capacity or permitted paid capacity according to the configured policy and quality requirements. Paid fallback is not inherently authorized by available credentials, a funded wallet, or skill invocation. Actual provider-side enforcement is preferable to relying on model estimates. If no permissible adequate route remains, report the remaining work and recovery options.

## Candidate model intelligence

**LiveBench 2.0 is the preferred single external capability signal.** The human endorsed an opinionated initial source rather than a collection of leaderboards. It offers category-level quality and cost information, including long-horizon agentic, coding, research, reasoning, design, browser use and data analysis. It evaluates particular model/effort/harness configurations on its own tasks. Results are evidence for selection, not a guarantee of quality on our tasks or a measure of personal quota draw. Its quality-normalized cost metric is not a literal observed probability-adjusted completion bill. Compare compatible releases and metric definitions; avoid interpreting missing scores as poor performance or guessing model identity. Local representative evidence takes precedence when materially more relevant.

The proposed lightweight approach is to discover available models and, when beneficial, use deterministic retrieval/filtering of structured benchmark data to return a compact shortlist of suitable candidates for a task category. Prefer existing machine-readable sources, bounded caching with provenance and freshness, a last-known-good result, and no repeated LLM interpretation of entire leaderboards. A shortlist should consider capability fit (including model/version/effort mapping), relevant category scores, price/estimated task cost, actual entitlement/availability and metering where obtainable. Do not blindly choose the top score, the lowest cost, or a single score-to-price ratio. One simple quality-cost frontier or few useful alternatives can support judgment; avoid training or optimizing a router.

Benchmark information, provider/harness capability data, and user-specific resource constraints are distinct inputs. Use actual accessible configuration and current applicable authority for the latter; do not assume subscriptions or pricing exist. Strong defaults can be supplied by a replaceable, small model shortlist or existing provider configuration, with version/date and reason when appropriate. Establish exact locations and interfaces only after checking existing facilities. Missing tooling must not make the skill unusable. A new model or provider should not require rewriting the stable policy.

Implementation questions (actual data endpoints/schema, model identity mapping, refresh strategy, quota access, runtime controls, and the smallest useful integration) belong to the [active task](../tasks/2026-12/skill-design/2026-12-21--design-resource-aware-execution.md). These are not settled infrastructure contracts.

## Ownership and authority

| Owner | Job and boundary |
| --- | --- |
| Resource-Aware Execution | Portable resource-aware execution judgment, allocation, context economy, quality-sensitive escalation, and recoverability posture. It is not billing, provider setup, process supervision or a router service. |
| [Adaptive Delegation](../skills/adaptive-delegation/SKILL.md) | Whether/how to delegate worthwhile bounded work through available native capabilities, coordination, isolation, and parent integration/accountability. Resource intelligence informs rather than replaces it. |
| Agent Workspace Infrastructure | Provider credentials/connectivity, model catalog/entitlements, dynamic resource signals, native agent selection, budget enforcement and runtime failure handling; owns any justified helper/setup. Agent Core does not distribute global provider configuration. |
| [Agent Builder](agent-builder-design.md) | Portable context, selective retrieval and human-authorized persistence/capability maintenance; no billing or model selection. |
| Ambitious Thinking / Ambitious Execution (in design) | Outcome ambition and execution ownership; neither depends on this skill, nor grants extra spending, delegation or scope. |
| Verification / project owners | Determine appropriate acceptance evidence and safety/quality requirements. Do not replace actual verification with a model ranking. |
| [YAGNI](../skills/yagni/SKILL.md) | Challenge total complexity and maintenance burden, including speculative resource tooling. |

No additional always-loaded instructions, mandatory adjacent-skill invocations, setup, provider grants, automatic storage, or extra permission inheritances follow from this design. Respect existing authority, including confidentiality and prohibitions on employer-to-personal transfers. Use the current [skill design guide](skill-design-guide.md): all canonical skills are model-discoverable; an initial deliberate request-led activation can be expressed in its contract. Invocation behavior and exact scope remain to be finalized. No tool or model control is presumed across harnesses.

## Success and observability

A successful skill is useful even where model routing is unavailable. Small tasks continue normally; effective larger tasks benefit from proportionate intelligence, economical context and reduced interruptions; failed cheap attempts are caught and escalated when warranted; stalled execution has a truthful recoverable state where supported. We want more completed, verified outcomes for available resources and less unnecessary human supervision, not a guarantee of identical quality for every model substitution or a quota-reduction percentage.

Use ordinary completion evidence and material exception reporting. Acknowledge actual skill loading; make meaningful resource decisions, real delegation or fallback, important known costs/limitations, and unresolved blockers visible when useful. Do not introduce a separate receipt for every decision, telemetry requirement, monitoring dashboard or reporting-only work. Evaluate on representative real workflows (including ambitious project execution) with comparable quality/acceptance, interruption/continuity, rework, elapsed time, human effort and actual available usage signals. Distinguish source delivery, adoption, observed effects and comparative evidence. No unmeasured savings or reliability claims.

## Research foundations and limits

These references inform the proposed practical techniques; they are not a standing reading list for executors, evidence that our skill is effective, or an endorsement of every source's recommendation. Investigation in the December 2026 design discussion established the following directions; current provider-specific behavior still requires verification in the actual environment.

- [Ruben Hassid, Limits](https://ruben.substack.com/p/limitless) — practitioner techniques for proportional effort, cache-aware context, scoped tools, targeted edits and avoiding waste. Reject absolute model/effort rules, mandatory questioning and Claude-specific rules as universal policy.
- [RouteLLM](https://arxiv.org/abs/2406.18665) and [FrugalGPT](https://arxiv.org/abs/2305.05176) — evidence that routing and cascades can improve cost-quality tradeoffs in particular evaluated workloads. Adopt the principle, not trained routers or reported savings as guarantees of our workflow.
- [Preference-aware routing](https://arxiv.org/abs/2606.06178) — motivates accounting for different user cost/performance preferences; no need for a trained personalization system.
- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — motivates context economy and isolation, compaction and sufficient retained state. Do not copy model-specific cache or context assumptions.
- [LiveBench](https://livebench.ai/#/) and [LiveBench harness](https://github.com/LiveBench/LiveBench) — capability and cost signals, test-harness dependence, release-specific evidence. [Leaderboard source](https://github.com/LiveBench/new-livebench) describes machine-readable release data; verify the current interface and data definitions. Direct current-date raw file access was not established during the discussion.
- [AWS Well-Architected: limit retry calls](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp03.html) — bounded retry, timing and side-effect safety. Prefer existing reliability facilities.
- [OpenCode providers](https://opencode.ai/docs/providers), [agents](https://opencode.ai/docs/agents), [Go](https://opencode.ai/docs/console/go), [compaction](https://opencode.ai/docs/compaction/) and [OpenRouter limits](https://openrouter.ai/docs/api-reference/limits) — changing vendor capabilities and economic signals; verify current docs and actual configuration before relying on them.

The framework is a durable design anchor for maintainers. The future production skill must be self-sufficient for normal use, distill the high-impact principles into a short operating contract, and load additional detail only when warranted. This document should not be injected into every execution.
