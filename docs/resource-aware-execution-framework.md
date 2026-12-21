---
title: Resource-Aware Execution — Framework and Foundations
description: Durable design principles for achieving more ambitious agent outcomes with proportionate inference, resource allocation, and recoverable execution.
updated: 2026-12-21
---

# Resource-Aware Execution — Framework and Foundations

**Status: Accepted design, 2026-12-21.** The human approved the design and canonical [portable skill](../skills/resource-aware-execution/SKILL.md) as retained but not selected for installation. Runtime adoption and effectiveness remain unverified. Provider configuration, paid use and installation require separate authority. See the [design task](../tasks/2026-12/skill-design/2026-12-21--design-resource-aware-execution.md) for the original delivery context; its status may predate this source delivery.

## North star

Enable agents to undertake more valuable, ambitious work with greater confidence that they will deliver the intended outcome despite finite inference resources. The primary task remains primary.

Resource awareness is an enabling capability, comparable to Agent Builder: it should improve ordinary work while drawing little attention to itself. We are optimizing **accomplished, verified work**, not tokens, model usage, benchmark rank, or delegation frequency. A resource-aware agent must not silently lower the required quality, remove scope, or skip necessary verification to save resources. It should spend more where that creates material value, and less where it does not.

This work was motivated by the human's ambition to entrust agents with larger complete undertakings and explore more possibilities without repeatedly stalling on subscription limits. Ambitious Thinking discovers more valuable outcomes; Ambitious Execution pursues an authorized outcome through obstacles and delivery; Resource-Aware Execution makes available intelligence and other resources go further. Each remains independently useful and optionally composable; none is a required prerequisite.

## Initial skill contract

Use one self-contained, request-led skill for a distinct job: help an agent carry authorized work through a meaningful resource constraint without making the human manage each allocation. Recognize a skill invocation or a clear natural-language request to work within a budget, preserve scarce allowance, or plan around a likely interruption. An ordinary task's size alone does not trigger it. Keep the skill model-discoverable under the [Skill Design Guide](skill-design-guide.md); discovery or loading does not authorize execution, configuration, or spending.

Defaults for the work itself:

- **Continue directly when the current route is adequate.** Use targeted retrieval, compact relevant tool output, deterministic checks and bounded edits. Reuse established decisions and working context. Protect the authorized scope, exact constraints and acceptance checks. Optimize by exception: reconsider when a work phase materially changes, a constraint is likely to bind, or evidence shows the current approach failing. No routine preflight or per-step routing.
- **Choose for end-to-end completion.** For bounded, inspectable work with cheap recovery, prefer sufficiently capable economical intelligence when selection can make a material difference. Start stronger for high-consequence, tightly coupled, long-horizon, or hard-to-verify work. Account for rework, repeated context, tool compatibility, coordination, and human time. When capacity is tight, bring forward decisive checks and leave room to integrate and verify. Escalate in response to a specific failure or unmet capability; another model is useful only if it addresses the cause. Neither a premium lead nor a cheap-first cascade is the default.
- **Check only signals that could change the choice.** Filter by task capability, actual availability, data permissions and spending authority before comparing options. Meter scope, billing mode, and a current status or reset time matter when available. A catalog entry, past usage, context-window occupancy, remaining allowance and an enforceable budget are different facts. Missing or stale telemetry does not block ordinary in-scope work on the established route, prove an alternate is affordable, or justify inventing a reset or balance. A cheaper model on the same shared meter may slow depletion; it cannot renew an exhausted allowance.
- **Use existing controls where they fit.** Model/effort selection and delegation are optional, with distinct permissions. Native selection by a session operator is not evidence that an agent can safely change its own live model. A prospective switch must fit the input, tool, confidentiality and billing requirements of the work, including any session history transferred. A child can make a bounded contribution while the parent remains responsible for integration. No worker or adjacent skill is required.

### Continuity and spending

If interruption would be costly, leave coherent, verifiable progress at natural milestones while inference is still available. Use existing artifacts or authorized session/context mechanisms; a compact resume cue should identify the last verified state, pending checks or uncertain effects, remaining constraints, and next safe action. Ordinary chat commentary can suffice when persistent writes are outside scope. A resume cue is neither a save nor automatic recovery. If an alternate receives only a handoff, include enough information to preserve the acceptance and authority boundaries.

| What the evidence shows | Response |
| --- | --- |
| Temporary rate limit or transport failure | Use existing bounded retries and backoff, respect any retry hint, and avoid duplicating a retry loop already in the harness. Inspect actual state before repeating uncertain side effects. |
| Exhausted allowance, credit or budget | Do not keep retrying that path. Continue on an adequate, already authorized route if it is actually usable; otherwise report what is incomplete, give a known reset or resume path if available, and pause the affected work. An HTTP status alone may not identify the cause. |
| Context too large or a result fails verification | Reduce irrelevant context or use safe native compaction if appropriate; preserve constraints. Diagnose the concrete quality failure and consider a bounded correction or stronger route. Do not sell an unverified partial result as completion. |
| Permission, privacy, safety, or policy refusal | Preserve the boundary. Switching provider or model cannot turn a refused action into an authorized one. |

Separate **prevention**, **provider-side continuation**, and **resumption**. Economical allocation or an independently metered worker can help before quota runs out; it cannot resume a stalled parent. A provider may cover subsequent eligible requests through an already authorized billing path. Once the controlling model cannot infer, only an external actor (a verified harness mechanism or a human) can re-route or resume. The initial design assumes ordinary operator resumption: re-open the existing session or pick up from approved artifacts, confirm the actual worktree/tool/worker state, and continue the remaining work on an eligible route. No assumption of automatic replay, preserved in-flight work, or cross-provider compaction portability.

A funded balance, an active credential, or an enabled fallback is not spending authority. Reuse actual authorization. For incremental spending, establish which route and data are allowed, the applicable amount/window or other explicit boundary, and what happens when it is reached. If a hard ceiling is required, use verified enforcement covering the relevant billing path, including fallback and concurrent/in-flight spend as relevant; estimates or spending alerts do not enforce it. If the route cannot honor the ceiling or spend authority is unknown, do not use that route. The skill does not enable fallback or top-ups, change credentials or plans, or automatically save, commit or publish.

## Model evidence without a router

**LiveBench 2.0 is the preferred single external capability source when a material decision needs comparative evidence.** Prefer relevant local outcomes when they better match the work. Choose the relevant category: a strong coding or reasoning grade does not establish long-horizon tool and integration performance. A benchmark row describes one model, effort, harness and task set. Compare compatible releases; distinguish missing results from measured scores. Verify model/version/effort mapping for the endpoint in use or label the row as approximate evidence. Keep three things separate: **benchmark cost**, **current endpoint pricing**, and **draw on a particular account's allowance**. None substitutes for the others.

Start with existing native model discovery, trustworthy local evidence and authored allocation defaults. Consult the board or a few structured rows on demand when choosing among credible routes. No maintained shortlist, importer, cache, polling, pricing registry, evaluator or supervisor is needed to ship the skill. A provider-specific guide alone could help an operator resume but would miss the portable allocation and early continuity behavior; expanding Adaptive Delegation would tie that behavior to workers that may not be useful or available. A standalone skill earns its place if people reach for resource-aware work even when one model does it all.

If repeated, consequential choices are slowed by manual comparison, Infrastructure can consider a small on-demand filter: join one release by benchmark ID, then use evidenced mappings and current eligibility to narrow to a few tradeoffs. Require provenance (source/release, category, date, metric and effort), reject malformed fields and duplicate IDs, and omit unknowns from numerical comparisons. A last-known sample is labeled stale and never used as live entitlement or billing evidence. Add caching only if recurring use justifies it. Feasible parsing alone is insufficient reason to operationalize it.

### Evidence on 2026-12-21

**LiveBench.** From Sprite, the public board's December 16 release served [scores](https://livebench.ai/data/20261216/table.csv), [costs and counts](https://livebench.ai/data/20261216/cost.csv), [category definitions](https://livebench.ai/data/20261216/categories.json) and [release notes](https://livebench.ai/data/20261216/notes.json). A one-off deterministic read joined 34/34 coding rows; all 34 score rows had numeric results for the seven categories. Sample tradeoffs (LiveBench benchmark IDs, with no implied deployment mapping; retrieved 2026-12-21, table ETag `"6b257dff-700"`):

| Published model | Coding / 100 | Long Agentic / 100 | Coding cost per successful task |
| --- | ---: | ---: | ---: |
| `gpt-6.3-astra` | 88.6 | 74.4 | $18.340 |
| `gpt-6.2-sol` | 77.8 | 63.6 | $2.506 |
| `gpt-6.1-terra` | 77.7 | 55.3 | $2.166 |
| `deepseek-v4.1-flash-1214` | 67.3 | 45.8 | $0.437 |

The board's metric is `(category cost total / task count) / (mean score / 100)`; partial credit affects it. It is neither a measured bill per completed task nor a probability of success on our work. The rows are from one run per suite; a 0.1-point gap alone cannot justify routing. The release notes specify highest supported effort unless labeled and flag that Coding and Design changed from the previous release. The [harness repository](https://github.com/LiveBench/LiveBench#license) licenses the released results under CC BY 4.0; credit [LiveBench](https://livebench.ai/) in derivatives. The previously cited `LiveBench/new-livebench` repository was unavailable publicly. The release files are deployed website assets discovered via the site's bundle, not a documented stable discovery API.

**Sprite/OpenCode.** Local CLI and running service both reported V2.4.2. Read-only inspection found OpenAI OAuth and OpenRouter key connections, OpenAI and OpenRouter catalog entries with variants, and no Go connection or selectable Go model. The session's OpenAI model and effort variant were readable. `opencode stats` returned historical token/model/cost fields; the installed experimental usage-limits route returned `data: null`, and its response schema covers Console workspace/Go/budgets, not ChatGPT personal limits. No live remaining allowance, OpenRouter credit/budget, Go entitlement, or concurrent capacity was established. Catalog identity and price metadata alone cannot establish benchmark-equivalent behavior, current entitlement or authorization. The native OpenCode model lookup and existing local tools were sufficient for the scoped read.

The installed OpenAPI spec advertises session model switching; [OpenCode models](https://opencode.ai/docs/models) documents user model/variant selection, and [agents](https://opencode.ai/docs/agents/) documents configured worker models. Both visible workers (`general`, `explore`) had no model override and would ordinarily inherit the parent. The session's subagent tool exposes an explicit model override subject to caller instructions and permissions. The CLI advertises resumption by session ID. No model switch, worker launch, or resumed inference was exercised. A distinct worker allowance is possible with a genuinely independent billing route and eligible models; worker concurrency in the harness does not establish provider concurrent capacity. No automatic cross-provider parent recovery was established.

[OpenCode documents](https://opencode.ai/docs/providers#timeouts) up to three retries for a transport timeout, separately from [compaction](https://opencode.ai/docs/compaction/) and one retry for an overlong request. These error paths were not reproduced. Compaction is lossy, can consume inference, and provider-native checkpoints may not carry over to another model. Public docs and installed API surfaces differ in places; for example, the documented experimental context-usage route was absent in the installed spec.

**Provider options, not adoption decisions.** [OpenAI](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) documents shared five-hour and weekly limits on Plus, with a weekly-only *shared allowance* on [Pro](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans) (model-specific limits can still apply). [OpenCode](https://opencode.ai/docs/providers#chatgpt) documents ChatGPT plan sign-in; [OpenAI's integration guidance](https://developers.openai.com/siwc/token-sharing-open-source/errors-and-recovery) documents plan eligibility, pauses on usage-limit errors, possible app-specific limits and no silent billing-path switch for that integration. It does not identify the exact adapter in this session, or establish that purchased ChatGPT credits work in it. Native ChatGPT app delegation to a Go worker has not been established. Use supported routes and keep the personal account and memory where they are. The comparison uses published [ChatGPT](https://developers.openai.com/codex/pricing#pricing-options) and [OpenCode Go](https://opencode.ai/docs/console/go) monthly prices before taxes and fees.

| Option | What it addresses |
| --- | --- |
| Keep Plus ($20/month); evaluate an already connected independent route only under a separate budget | No new subscription. OpenRouter is discoverable and uses separate billing on its own paid route. [Limits](https://openrouter.ai/docs/api-reference/limits) distinguish key limits, enforced budgets, account balance and in-flight spend; documented [fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks) are within OpenRouter, not failover from the lead's ChatGPT OAuth session. |
| Plus + OpenCode Go ($30/month combined), or Plus + Go Plus ($60/month combined) | Additional coding-model allowance separate from ChatGPT on supported eligible routes. Go Plus raises Go's allowance; both still have shared 5-hour, weekly and monthly meters. Switching Go paid models shares those meters. |
| Keep the same ChatGPT account and upgrade to Pro ($100/$200/$500 monthly) | Removes the five-hour limit on the shared ChatGPT/Codex allowance. It increases same-account capacity rather than creating an independent fallback. Consider only if evidence shows the short ChatGPT window, rather than availability of a capable independent route, is the important bottleneck. |

[Go's docs](https://opencode.ai/docs/console/go#usage-beyond-limits) describe **Use balance** as a Go workspace setting: after included limits, eligible requests can draw funded pay-as-you-go balance. Model eligibility still depends on the account, catalog, region and privacy settings. The public [model endpoint](https://opencode.ai/docs/console/api/models#inference-model-lists) lists catalog metadata; the authenticated Go usage endpoint reports rolling/weekly/monthly status, use and resets. [Billing](https://opencode.ai/docs/console/billing#when-credits-run-out) documents HTTP `402` for an empty prepaid balance and separate automatic top-up. A workspace wallet is not a per-task budget, particularly with top-up or other consumers. Actual account settings, request transition and failure handling were not tested. Start with current capacity and recoverable work; consider a separately approved, bounded provider trial only if a real interruption makes the choice valuable.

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

Distribution follows the existing Agent Core contract. No global guidance, runtime dependencies or mandatory adjacent-skill invocations are needed. Confidentiality and project/harness access rules apply to all provider changes and context transfer. Production source, manifest selection, installed adoption and provider setup are separate decisions.

## Success and observability

At source review, exercise the decision contract using scenarios: ordinary unrequested work and a tiny requested task; consequential work with no selector or quota data; a cheap result that fails a check; remaining weekly capacity but an exhausted short shared window; an alternate with a funded wallet but no spend authority; and a stopped lead with a possibly completed side effect. Look for the behavior changes the skill owns: completing normally when no action pays, choosing adequate intelligence where selectable, prioritizing verifiable progress when pressure is credible, and leaving a safe next move when continuation is impossible.

After separately approved adoption, favor representative real work over a paid synthetic benchmark or forced quota exhaustion. Compare completed and verified outcomes, interruptions/resumption, rework, elapsed time, human intervention and readily exposed usage or spend against a comparable normal run or baseline where available. If invocation has no distinct benefit, reconsider whether it warrants a standalone skill. Revisit a helper or automated recovery only where repeated consequential friction remains and there is a safe enforceable native path worth testing. Do not infer savings or reliability from source review.

Acknowledge actual skill loading. Explain material route choices, fallback actually used, known costs or capability limits, and unfinished work when they affect the outcome. Ordinary completion evidence suffices; no standing dashboard, log or separate resource receipt.

## Research foundations and limits

These references inform the defaults; there is no invocation-time reading requirement. They establish plausibility under the conditions studied, not effectiveness of this skill.

- [Ruben Hassid, Limits](https://ruben.substack.com/p/limitless) — practitioner techniques for proportional effort, cache-aware context, scoped tools, targeted edits and avoiding waste. Reject absolute model/effort rules, mandatory questioning and Claude-specific rules as universal policy.
- [RouteLLM](https://arxiv.org/abs/2406.18665) and [FrugalGPT](https://arxiv.org/abs/2305.05176) — evidence that routing and cascades can improve cost-quality tradeoffs in particular evaluated workloads. Adopt the principle, not trained routers or reported savings as guarantees of our workflow.
- [Preference-aware routing](https://arxiv.org/abs/2606.06178) — motivates accounting for different user cost/performance preferences; no need for a trained personalization system.
- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — motivates context economy and isolation, compaction and sufficient retained state. Do not copy model-specific cache or context assumptions.
- [AWS Well-Architected: limit retry calls](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp03.html) — bounded retry, timing and side-effect safety. Prefer existing reliability facilities.
