---
title: Resource-Aware Execution — Framework and Foundations
description: Historical design and evidence for the retired Resource-Aware Execution advisor.
updated: 2026-12-22
---

# Resource-Aware Execution — Framework and Foundations

**Historical — superseded on 2026-12-22.** [Ambitious Execution](ambitious-execution-design.md)
owns requested execution planning. The standalone advisor, manual-only exception
and dedicated profile are retired. The [archived source](../archive/skills/2026-12-22--resource-aware-execution/SKILL.md)
and [delivery task](../tasks/2026-12/skill-design/2026-12-21--redesign-resource-aware-execution-advisor.md)
preserve the prior contract and its evidence. The sections below describe that
former design, including deferred checks; they are historical only.

## Purpose and invocation

Optimize for **accomplished, verified work**. A lead can run out of shared allowance even when it uses inference efficiently. Choose a feasible allocation before work begins so the executor can concentrate on the original outcome. Preserve ambition, agreed scope, privacy, quality and acceptance. Reassess on request if constraints actually change or an observed failure changes the recommendation.

On a supported OpenCode client, say `@resource-aware-execution Advise on the resource setup for this task` after the skill is made available. An equivalent native manual attachment is sufficient. The approved `disable-model-invocation: true` exception hides the advisor from OpenCode V2 model discovery; explicit exact-ID loading is still possible and the body requires a deliberate human invocation. The human selects the recommended lead/effort where the harness requires an operator and separately starts execution. Ambitious Thinking and Ambitious Execution remain independently usable and optional; ordinary execution gets no advisor preflight or optimization loop.

## Choosing resources for the actual task

- Start with the established route, relevant verified local outcomes and a short list of worthwhile alternatives. Verify required tools, context, provider-qualified ID, effort, actual eligibility and data/spending constraints. Native discovery and official terms answer different questions: reported, documented, configured, and successfully observed are different levels of evidence. A public listing or configured credential does not establish entitlement or billing independence. Ask only about missing decision-changing inputs.
- Prefer one accountable lead. Select sufficient intelligence for the full horizon, including hard-to-detect failures, integration and final verification. A feasible economical lead can beat a stronger one likely to stall. Independent contributors may warrant a specific worker route and effort, especially with a genuinely separate allowance. Count coordination, duplicated context, integration and rework. Tightly coupled or sequential work favors one context. Recommend different effort by phase, an early decisive check or existing deterministic tooling when it materially changes the chance of completion.
- Assume a fresh full allowance for each confirmed subscription, including a five-hour window where it applies, unless current evidence contradicts it. Weekly/monthly limits and shared meters still matter. Multiple models, advisor sessions and workers can compete for the same budget. A benchmark run is no estimate of workload time or allowance consumption. Give a grounded judgment—credible, uncertain or unlikely—and identify the condition for additional authorized capacity or operator resumption.
- Plan continuity around existing checked state, with enough lead capacity to verify it. Distinguish preventing depletion, a provider continuing on an already authorized billing path, and resuming a stopped lead. A stopped lead cannot switch itself; a worker's independent allowance cannot resume it either. Use normal operator or verified native mechanisms, retain constraints, and inspect uncertain effects before replay. Use existing bounded retries for temporary faults; a depleted route needs a reset or an eligible authorized alternative.

A configured fallback or funded balance is no spending grant. Verify any hard cap against the actual billing path, including fallback and concurrent spend when relevant. Respect permissions for each transfer, including history on a route change. If a worker route matters and is still unproven, require explicit covering authority for a minimal harmless probe. Verify the actual provider/model/effort where observable and successful parent receipt; one probe cannot prove independent metering, advantageous cost or automatic recovery.

## Profile and reuse

The skill semantically owns one **AI Execution Resource Profile** in the human's configured private KB. Use the confirmed identity (in Agent Core's configured remote, `chingfhen/knowledge-base` at `main:knowledge-base/`) and find any existing artifact before creating `managed/YYYY-MM-DD--ai-execution-resource-profile.md`. The date is its actual creation date; keep its path and index link stable. Agent Builder owns retrieval and authorized persistence, including the [KB managed artifact contract](../skills/agent-builder-sync/references/knowledge-base.md). No KB access or artifact is assumed.

First use: prefill only observed native facts. Ask together about missing routes, spending/data constraints and separate consent for needed public lookup and saving the confirmed setup. Keep concise workstation/harness sections with confirmed, prospective, unknown and discontinued routes, shared meter groups, dated eligibility/effort evidence and relevant preferences. Keep credentials and private histories out; a preference is not a grant. If lookup or storage is unavailable or declined, produce useful conditional advice in chat. Reuse unchanged verified setup rather than rediscover or reprobe it.

Return one **Execution Resource Strategy** in the existing task if writes are authorized, or the equivalent copy-ready briefing: lead and operator action, worthwhile worker assignments or none initially, feasibility and what would require a different route or resumption, and the material evidence, uncertainty and decision. The strategy conveys advice within the task's existing scope and permission.

On human-requested review or covering Sync, compare the choice to completion and verification, interruptions, human intervention, rework and readily available usage. Retain applicable configurations, limitations and meaningful counterexamples with outcome links. One result is evidence for a similar workload, not a universal ranking. Update only with covering authority; first-use consent, ordinary completion and handoff are not continuing write grants. Reuse existing task/session evidence instead of adding instrumentation or a resource ledger.

## Model evidence and the packaged lookup

[LiveBench 2.0](https://livebench.ai/) is the preferred single external capability signal when a choice needs comparison. Use category fit and relevant local outcomes ahead of overall rank. Long Agentic exercises sustained multistage work with tools and changing requirements; Coding exercises bounded implementation with checkable correctness. Research measures evidence and synthesis; Design concerns produced documents, presentations and PDFs, not general UI/UX. Browser Use depends on actual interactive tool availability. Data Analysis and Reasoning exercise discrete problems. See the [methodology overview](https://blog.abacus.ai/blog/2026/11/06/livebench-2-0) and [benchmark harness](https://github.com/LiveBench/LiveBench).

The [archived helper](../archive/skills/2026-12-22--resource-aware-execution/scripts/livebench.py) uses verified Python 3.10+ and only the standard library. It takes repeatable `--category` and `--model` and an optional `--release YYYYMMDD`. The code pins a verified dated release and prints its date and source. It reads the official dated `table.csv`, `cost.csv` and `notes.json` via bounded HTTPS, with no redirects, credentials, project/profile payload or writes. It joins exact IDs within that release and emits only requested model/category pairs with scores, task counts, normalized cost and relevant published notes. Missing metrics are null; a missing score-table model is identified separately. An unusable score file fails; optional-asset errors give warnings alongside available scores. No older-release fallback or automatic discovery.

The board's normalized USD cost is `(category cost total / task count) / (mean score / 100)` when defined. Partial credit affects this value; published zeroes can also represent unmeasurable tasks. Compare compatible configurations at comparable effort; qualify unmapped providers/variants. Benchmark cost, endpoint price and draw on a subscription are different measurements. Use relevant local evidence or a few authorized public rows if the helper is unavailable. Refresh the pin when newer official data could change real recommendations or repeated stale/unavailable lookups cause friction. No runtime scraping, registry, caching or monitoring is needed.

## Dated evidence retained from the December 21 investigation

**LiveBench.** From Sprite, the public board's December 16 release served [scores](https://livebench.ai/data/20261216/table.csv), [costs and counts](https://livebench.ai/data/20261216/cost.csv), [category definitions](https://livebench.ai/data/20261216/categories.json) and [release notes](https://livebench.ai/data/20261216/notes.json). A one-off deterministic read joined 34/34 coding rows; all 34 score rows had numeric results for the seven categories. Sample tradeoffs (LiveBench benchmark IDs, with no implied deployment mapping; retrieved 2026-12-21, table ETag `"6b257dff-700"`):

| Published model | Coding / 100 | Long Agentic / 100 | Coding cost per successful task |
| --- | ---: | ---: | ---: |
| `gpt-6.3-astra` | 88.6 | 74.4 | $18.340 |
| `gpt-6.2-sol` | 77.8 | 63.6 | $2.506 |
| `gpt-6.1-terra` | 77.7 | 55.3 | $2.166 |
| `deepseek-v4.1-flash-1214` | 67.3 | 45.8 | $0.437 |

The rows are from one run per suite; a 0.1-point gap alone cannot justify routing. The release notes specify highest supported effort unless labeled and flag that Coding and Design changed and are not comparable with the previous release. The [harness repository](https://github.com/LiveBench/LiveBench#license) licenses released results under CC BY 4.0; credit [LiveBench](https://livebench.ai/) in derivatives. The release files are deployed website assets discovered via the site's bundle, not a documented stable discovery API.

**Sprite/OpenCode.** Local CLI and running service both reported V2.4.2. Read-only inspection found OpenAI OAuth and OpenRouter key connections, OpenAI and OpenRouter catalog entries with variants, and no Go connection or selectable Go model. The session's OpenAI model and effort variant were readable. `opencode stats` returned historical token/model/cost fields; the installed experimental usage-limits route returned `data: null`, and its response schema covers Console workspace/Go/budgets, not ChatGPT personal limits. No live remaining allowance, OpenRouter credit/budget, Go entitlement, or concurrent capacity was established. Catalog identity and price metadata alone cannot establish benchmark-equivalent behavior, current entitlement or authorization. The native OpenCode model lookup and existing local tools were sufficient for the scoped read.

The installed OpenAPI spec advertised session model switching; [OpenCode models](https://opencode.ai/docs/models) documents operator model/variant selection, and [agents](https://opencode.ai/docs/agents/) documents configured worker models. Both visible workers (`general`, `explore`) had no model override and would ordinarily inherit the parent. The session's subagent tool exposed an explicit model override subject to caller instructions and permissions. CLI resumption by session ID was documented. The subsequent design review observed one bounded worker return with child metadata `openai/gpt-6-luna`, default variant. The human reported working cross-subscription dispatch on Mobile; the Sprite review did not validate that route, its meter, Mobile manual attachment, a model switch, resumed inference or automatic cross-provider recovery.

[OpenCode documents](https://opencode.ai/docs/providers#timeouts) up to three retries for a transport timeout, separately from [compaction](https://opencode.ai/docs/compaction/) and one retry for an overlong request. These error paths were not reproduced. Compaction is lossy, can consume inference, and provider-native checkpoints may not carry over to another model. Public docs and installed API surfaces differ in places; for example, the documented experimental context-usage route was absent in the installed spec.

**Provider options reviewed on that date.** [OpenAI](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) documented shared five-hour and weekly limits on Plus and a weekly-only *shared allowance* on [Pro](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans) (model-specific limits can apply). [OpenCode](https://opencode.ai/docs/providers#chatgpt) documented ChatGPT plan sign-in; [OpenAI's integration guidance](https://developers.openai.com/siwc/token-sharing-open-source/errors-and-recovery) documented eligibility, pauses on usage-limit errors, possible app-specific limits and no silent billing-path switch. It did not establish the actual Sprite adapter or purchased-credit compatibility. The prices below are historical [ChatGPT](https://developers.openai.com/codex/pricing#pricing-options) and [OpenCode Go](https://opencode.ai/docs/console/go) monthly equivalents before taxes and fees. None establish personal eligibility or current terms.

| Option | What it addresses |
| --- | --- |
| Keep Plus ($20/month); evaluate an already connected independent route only under a separate budget | No new subscription. OpenRouter is discoverable and uses separate billing on its own paid route. [Limits](https://openrouter.ai/docs/api-reference/limits) distinguish key limits, enforced budgets, account balance and in-flight spend; documented [fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks) are within OpenRouter, not failover from the lead's ChatGPT OAuth session. |
| Plus + OpenCode Go ($30/month combined), or Plus + Go Plus ($60/month combined) | Additional coding-model allowance separate from ChatGPT on supported eligible routes. Go Plus raises Go's allowance; both still have shared 5-hour, weekly and monthly meters. Switching Go paid models shares those meters. |
| Keep the same ChatGPT account and upgrade to Pro ($100/$200/$500 monthly) | Removes the five-hour limit on the shared ChatGPT/Codex allowance. It increases same-account capacity rather than creating an independent fallback. Consider only if evidence shows the short ChatGPT window, rather than availability of a capable independent route, is the important bottleneck. |

[Go's docs](https://opencode.ai/docs/console/go#usage-beyond-limits) described **Use balance** as a workspace opt-in for funded pay-as-you-go after included limits. Its public [model endpoint](https://opencode.ai/docs/console/api/models#inference-model-lists) returned catalog metadata, and the authenticated usage endpoint was documented to report rolling/weekly/monthly use and resets. [Billing](https://opencode.ai/docs/console/billing#when-credits-run-out) documented HTTP `402` for an empty prepaid balance and separate automatic top-up. A workspace wallet with other consumers or top-up is not a task budget. Account settings and request transitions were untested.

## Ownership and authority

| Owner | Job and boundary |
| --- | --- |
| Resource-Aware Execution | Pre-execution advice on lead, effort, worker routes, feasibility and continuity; owns the profile content and the packaged lookup. |
| [Adaptive Delegation (archived)](../archive/skills/2026-12-22--adaptive-delegation/SKILL.md) | Actual native delegation decisions and mechanics, isolation, coordination, parent integration and accountability. |
| Agent Workspace Infrastructure | Provider setup, credentials, connectivity, enforced billing limits and harness configuration. |
| [Agent Builder](agent-builder-design.md) | Context retrieval, authorized task and profile persistence and learning, and related handoff boundaries. |
| Ambitious Thinking / Ambitious Execution | Discover valuable outcomes / pursue the full authorized outcome. Independently usable with or without the advisor. |
| System Operations and project owners | Actual operations and required acceptance evidence. |

The [distribution contract](consumer-repo-enrollment.md) packages the nested helper with the skill when selected. Source delivery, manifest selection, installation, profile writes, provider setup and inference trials have separate approval boundaries.

## Adoption and verification

Check the source contract, lookup fixtures, bounded public lookup and packaging independently of Mobile. After authorized adoption, verify deliberate attachment of the intended copy, absence from model discovery and ordinary uninvoked behavior on the actual Mobile/Sprite client. If manual attachment is unavailable, adoption stays pending. With covering permissions, verify first-use onboarding, read-only route discovery, lookup and operator/worker selection as relevant.

Prefer a representative authorized undertaking followed by a similar advisory request. Check whether the advice changed a decision or justified the existing route, whether work met its original acceptance bar, how often it needed intervention or resumption, and whether later advice reused good evidence. A passed source test or a single good run cannot establish general effectiveness or savings.

## Research foundations and limits

These references inform the defaults; there is no invocation-time reading requirement. Their results apply to the conditions studied.

- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) and its [research summary](https://www.research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) tie multiagent benefit to task structure and coordination overhead. Some parallelizable work improved; some sequential work suffered. [Anthropic's multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) illustrates breadth and context-isolation gains alongside extra inference. Neither supplies a universal worker threshold or coding cost multiplier.
- [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) and [context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) support useful feedback, durable checked state and relevant context. Use existing artifacts and native controls. [METR time horizons](https://metr.org/time-horizons/) describe sustained task difficulty; they do not give agent wall-clock time or predict a subscription window.
- [RouteLLM](https://arxiv.org/abs/2406.18665), [FrugalGPT](https://arxiv.org/abs/2305.05176) and [compute-optimal test-time scaling](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b623663fd9b874366f3ce019fdfdd44-Abstract-Conference.html) support choosing suitable capability and effort with evidence. This advisor needs neither a trained router nor a cheap-first cascade.
- [SkillsBench](https://arxiv.org/abs/2602.12670), [Agent Skills Can Be Harmful](https://arxiv.org/abs/2608.11888) and [Evaluating AGENTS.md](https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd) show that extra guidance can help, add cost or interfere. Keep this advice selective, with no required framework read or executor-side optimization procedure, and evaluate representative outcomes.
