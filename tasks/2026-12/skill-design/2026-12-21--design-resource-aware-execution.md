# Task: Design and Deliver Resource-Aware Execution

**File:** tasks/2026-12/skill-design/2026-12-21--design-resource-aware-execution.md
**Created:** 2026-12-21
**Last Updated:** 2026-12-21


## Current

**Priority:** Next
**Status:** Closed
**Closure Reason:** Superseded (2026-12-21)
**Superseded By:** [Redesign Resource-Aware Execution as a Personalized Execution Advisor](2026-12-21--redesign-resource-aware-execution-advisor.md)
**Outcome:** The earlier design produced the original framework and production skill source on canonical main, with dated LiveBench/Sprite evidence. The human subsequently rejected the execution-time emphasis and approved a revised, manually invoked advisory and cumulative-learning direction. The replacement task owns all remaining design and delivery decisions. Source delivery of the former version did not establish live adoption or runtime effectiveness.
**Next Action:** None in this task. Use the replacement task for review, implementation and any separately authorized runtime adoption/validation.
**Permission Boundary:** This task is closed and grants no execution or maintenance authority. Prior investigation/plans below are preserved to inform the reviewing agent, not as current requirements, commands or approval. Consult the successor for current intent, permissions and scope.

## Historical design and investigation plan (superseded; non-actionable)

The following is retained for traceability and useful evidence. All statements about active work, approvals, deliverables, next actions and resume instructions below reflect the original task at the time of drafting, not the current state.

### Historical Current (original draft state; superseded)

**Priority:** Next
**Status:** Active
**Goal:** Enable more ambitious, sustained, verified agent work within available inference, quota, time and financial constraints without degrading necessary quality or turning resource optimization into the primary task.

**Deliverables:**
1. [Resource-Aware Execution — Framework and Foundations](../../../docs/resource-aware-execution-framework.md), a reviewed durable design anchor for the capability and its ongoing evolution (first draft saved).
2. One portable `skills/resource-aware-execution/SKILL.md` production skill, with only justified selectively loaded references, compliant discovery/observability, and ordinary Agent Core integration after explicit human approval. Supporting tool experiments, if warranted, establish feasibility or inform separately owned Infrastructure delivery rather than automatically adding a third required deliverable.

**Success Bar:** The human can deliberately invoke a low-overhead, self-contained capability that makes good resource-conscious decisions without managing models or workers personally. Real work remains primary; necessary quality, verification, and authority are preserved. It uses sufficient intelligence, independent authorized capacity and recovery mechanisms when beneficial and actually available; ordinary work does not incur a compulsory resource-planning pass. It degrades gracefully where external intelligence, model selection, quota signals or automatic recovery are unavailable. Foundation and skill agree, source is integrated and verified, and claims distinguish design/source evidence from actual harness adoption and effects.

**Chosen Direction:** Human-endorsed foundations: portable and provider-independent; enabling ambitious work, not minimizing tokens; stable practical defaults authored once, replaceable current model data; deliberate initial activation with model-discoverable metadata; low infrastructure and minimal reasoning overhead; LiveBench 2.0 as preferred single external capability source; use existing local evidence when relevant. Keep related skills independently composable and avoid mandatory dependencies. Exact production contract, deterministic tooling, fallback policy, budget authority and installation decision not yet finalized.

**Current State:** Collaborative Intent and Success, Technical Design (Explore) and YAGNI exploration completed. The first framework draft is on canonical main and was read back. No production skill, manifest, live configuration, provider calls requiring credit, runtime tests, subscriptions or infrastructure changes performed. The human wants Sprite/OpenCode to vet, investigate unknowns, refine and carry the work toward delivery.

**Next Action:** On the human's next continuation instruction, review the framework and relevant skill contracts, investigate actual available Sprite/OpenCode capabilities and LiveBench data path at the cheapest useful depth, and refine the framework/skill design. Return concrete evidence, recommend the minimum implementation, expose only consequential unresolved choices, and obtain any required approval before production edits, paid tests, or configuration/deployment.

**Blockers:** No known blocker to read-only discovery and design. Dynamic benchmark ingestion and cross-provider native recovery are unverified. No standing paid fallback budget, new subscription, live trial or production skill/publication approval has been granted; these block only the dependent actions, not the portable skill design. Go is under consideration, not presumed subscribed.

**Permission Boundary:** The human requested this first draft and detailed task maintenance in Agent Core (main). That save is not approval of every design draft, production skill edits, live installation, paid inference, provider configuration, credentials, spending, or cross-repo changes. Future Sprite continuation should reconcile the actual human instruction and these gates. Read-only inspection of relevant code/docs or already-authorized configuration may proceed when directed; obtain separate authorization before experiments with external effects/cost or provider access changes. Do not alter related tasks or production sources merely to progress this design. Preserve project/harness restrictions and privacy; never expose credentials or employer data.

## 1. Motivation and consequential choices

A prior Sprite/OpenCode task stalled on exhausted ChatGPT capacity despite other potential model resources. The human wants to remain on their primary ChatGPT account for personal use while exploring economical independent engineering capacity (existing Plus and OpenRouter; Go considered, no purchase or spend approved). Shared quota windows can interrupt lengthy work; a different model on the same shared allowance is not necessarily an independent resource. ChatGPT Pro was considered as an alternative, not chosen. Verify current official terms rather than lock old plan economics into the skill. Specific current model examples are candidates, not requirements.

The human explicitly clarified that the motivation is to unlock more ambitious work, not a perfect optimizer. The [Ambitious Thinking and Execution design](../playground/2026-12-16--design-ambitious-and-experimental-building.md) is a separate complementary effort. Resource awareness must not become a mandatory dependency, scope expansion justification, or a workflow the human has to supervise. Preserve the primary task's quality and verification. When optimization is unlikely to pay for itself, proceed directly.

The framework is the authority for endorsed design principles and proposed architecture; this task owns remaining work/decisions and evidence of delivery. Keep it a design anchor for maintainers, not a mandatory runtime reading burden. The skill becomes the operative behavior after production approval. Avoid duplicating prescriptions between these surfaces.

### Accepted direction versus open decisions

| Status | Choice |
| --- | --- |
| Accepted in direction | One portable cohesive skill with low-overhead behavior, ambitious in sustained usefulness, not Claude/OpenCode/model-specific advice. Strong authored defaults, optimization by exception, minimal independent tools, quality and authority preserved. |
| Accepted in direction | LiveBench is the opinionated primary benchmark source; capability categories matter and local relevant evidence may outweigh external results. No blind ranking or treating API cost as subscription draw. |
| Accepted in direction | Stable policy separated from volatile model/pricing/quota/account data. Prefer deterministic data reduction and native harness mechanisms; no trained router, custom gateway, new orchestrator, or elaborate telemetry without demonstrated need. |
| Recommended, refine | Initial deliberate request-led activation; metadata must permit model invocation per current steward contract. No automatic recurring optimization, obligatory tool discovery, or mandatory delegation. |
| Recommended, refine | Prefer sufficient economical intelligence for inspectable work, directly use a stronger model when failure/rework risk warrants it. Model cascade/escalation only when useful. No automatic cheap-first policy or strong-parent mandate. |
| Unresolved, human-owned | Actual paid spending/fallback policy and ceilings; whether to acquire Go/Go Plus; selected-harness adoption and production edits. No assumed budget from already connected provider or funded balance. |
| Unresolved, executor to investigate | Existing native capability and data interfaces; smallest helpful integration; which resource signals are observable, missing, stale, or user-mediated; how much benefit outweighs coordination overhead. |
| Executor-owned within approved design | Routine wording, organization, examples, narrow references, minimal implementation details and tests; simplify/revise technical proposals when evidence warrants without silently changing accepted intent or taking new authority. |

## 2. Investigation plan for Sprite

These are bounded factual questions, not required permanent infrastructure or an exhaustive vendor survey. Investigate against the actual installed OpenCode version/configuration and official current docs. Prefer read-only checks and scratch-only, non-billable public-data parsing where authorized; do not run paid model inference, alter live configuration, install plugins, reveal keys, or simulate activity by making costly calls without approval. Use existing capabilities, no speculative worker launches. If a proposed test would require paid resources, credentials beyond scope or mutation, identify what it would demonstrate and ask for the smallest approval. Return the result, gaps, and decision implications; unsupported paths do not block delivering useful portable behavior.

### A. Model intelligence: LiveBench and deterministic shortlist

Determine whether a small deterministic utility is practical. The earlier research accessed the published 16 December 2026 leaderboard and related source documentation; DeepSeek V4.1 Flash 1214 appeared promising on economy and certain categories while scoring materially below stronger lead candidates on long agentic work. Example only, not a permanent preference. Direct retrieval of the then-current raw files did not succeed through ChatGPT's web tool; the leaderboard repository described structured release files. Verify actual data availability, permitted use/attribution, release discovery, score/cost definitions, model identity/version/effort, and category completeness in Sprite.

- Find the existing public machine-readable source (not brittle rendered DOM scraping as the default). Demonstrate a read/parse on a current public snapshot where possible, with source/release metadata. Validate missing or malformed fields; do not guess unavailable score, cost, or effort.
- Explore small candidate output for a category such as coding, long agentic or research: model/variant, relevant score, cost metric and version, compatible provider/model ID where verified, why it is a plausible option. A deterministic filter/shortlist or quality-cost frontier is useful; do not build elaborate weighted optimization or require a model to process the whole table. Filter by actual eligible connected models and hard requirements where available; leave semantic judgment to the agent.
- Separate benchmark task costs from current API prices and effective subscription allowance consumption. The displayed cost per successful task is a quality-normalized metric, not a guaranteed bill or empirical success probability of our task. Do not compare incompatible releases or infer provider aliases from names alone.
- Propose an inexpensive cache/refresh and last-known-good path only if needed. Avoid fetching the entire leaderboard at every invocation, polling services, automatic scheduled tasks, complex storage or a permanent new service. No mandatory live query when defaults suffice. A missing source should still allow useful direct execution.
- Report a minimal interface only after observing native facilities; owner is Workspace Infrastructure for any reusable environment-specific helper/integration. Agent Core skill may use optional existing capabilities without requiring them. If a static-ish small shortlist or existing native tool suffices initially, recommend that. Any actual helper beyond the authorized public-data exploration needs scoped delivery authority in its owning surface.

### B. Resource discovery and actual personal constraints

Understand what the running agent can truly observe rather than inventing quota percentages or estimates.

Earlier official documents reviewed:
- OpenCode documents ChatGPT Plus/Pro sign-in and per-subagent provider/model configuration. Inherited parent model when no model is configured does not diversify the allowance. Selecting the model for the lead session is distinct from configuring an agent. Verify native controls available to an executing model versus user/API-set selection, actual eligibility and installed adapter behavior.
- Go documentation described an independent Go allowance shared across its paid models, per-model monthly allowance equivalents, rolling/weekly/monthly usage endpoint and model metadata endpoint, plus optional funded Use balance after exhaustion. Candidate read endpoints documented at the time: `https://opencode.ai/inference/go/v1/models`, `https://opencode.ai/inference/go/v1/usage`. Verify current contracts and authorized credential handling; do not assume Go is subscribed or enable it. Response allowance information and billing are provider-specific.
- OpenRouter documents model catalog, credit/key limit APIs, privacy/model/provider guardrails, and in-OpenRouter model fallback. Verify actual allowed models, budget, and credit surface when permitted; `GET /api/v1/key` is a candidate for remaining key limit. A key cap, account balance and concurrent spending can differ; no available credit implies permission to spend.
- OpenAI help documents the shared ChatGPT/Codex Plus five-hour and weekly allowances, usage dashboard, and eligible additional credits. Exact automatic read/selection/spending control from Sprite is not established. Native ChatGPT app cross-provider worker use is also not established and not an initial dependency.

Inventory only decision-relevant signals (provider/model/variant access, entitlement, actual shared quota groups, reset/status where exposed, billing mode, privacy/allowed tools, configured budget and freshness). Distinguish observed, documented-but-unverified, unavailable, and unknown. Preserve existing native config and user ownership. No duplication of secrets or identity/permission store, no new central registry without evidence. Decide whether an existing config/query or small replaceable profile is sufficient; current provider/model inventory belongs to Infra, generic skill must not embed personal account facts.

### C. Continuity and native recovery

Establish what happens when a lead or worker is rate-limited, reaches shared quota exhaustion, fails a request, or lacks a needed model.

- Distinguish prevention/economy, same-provider balance/model failover, cross-provider selection while lead is still alive, and recovery after the lead cannot infer again. A stopped model cannot call a fallback. Native controls and independent execution need evidence; do not promise uninterrupted autonomous execution from a skill alone.
- Inspect native OpenCode model/session controls, subagent constraints, persistence/compaction, resumability, failure classifications, retry behavior, and whether existing provider-native mechanisms can cover the requirement without a supervisor. Consider human-assisted resumption using existing task/session artifacts where automatic recovery is not supported. No custom supervisor unless evidence shows important unmet need, and only on separate Infra approval.
- Determine least-intrusive recovery validation: public documentation/source plus local session capabilities, or non-billable mock/error path if supported and authorized. A real 429 or provider-quota exhaustion trial, paid worker launch, credit fallback activation or cross-provider account configuration needs separate approval. Do not force quota exhaustion as a test or bypass policy/security restrictions.
- Prioritize bounded retries, truthful health/availability, fresh state checks for uncertain side effects, and safe pause with incomplete scope and resume cue. Do not invent automatic persistence, external dispatch or new ledgers. Existing Agent Builder save gates and Adaptive Delegation accountability stand.
- Report actual difference between documented support, configured/discoverable capability and observed behavior. Recommend the minimum additional facilities, if any, to the human and Infra owner. Unsupported features should not force whole skill delay unless a claimed feature relies on them.

### D. Refine rather than accumulate

Use the research already distilled in the framework: practical model routing/cascades, high-signal context, deterministic work, rework prevention, quota allocation, bounded retries and reliability. Consult authoritative changing facts when technically material, not generic broad research again. Challenge the provisional capability taxonomy: preserve valuable behaviors but omit redundant or non-actionable instructions. Check overlap against [Adaptive Delegation](../delegation/2026-12-10--adaptive-implementation-delegation.md), Agent Builder, YAGNI and the separate ambition effort. Do not make this into a second planning system, an always-on resource report, a worker planner or a billing administrator.

## 3. Delivery strategy after design review

### Gate 1 — Refine and present the framework

Vet the first draft against the human's intent and observed technical constraints. Improve the wording and ownership, remove unsupported claims, choose the smallest viable behavior and optional interfaces; update the framework when authorized, keeping draft/accepted/unimplemented distinctions. Surface only material human decisions (e.g. paid fallback authority and adoption). The human explicitly invited the Sprite continuation; this should not reopen accepted foundational intent or ask for routine technical choices already delegated.

Deliver the review with:
- Verified/unknown feasibility of the three investigation areas and what matters for scope.
- Proposed final framework and concise skill contract, including activation/limits, failure behavior, minimal visibility and no compulsory optimization step.
- What functionality is useful without any infrastructure change; what needs existing native optional capabilities; what, if anything, should be scoped to Infra as a separate task with clearance. No speculative tool commitments.
- Consequential authorization gaps and recommendation; wait for explicit production skill approval. No need for all external experiments to pass before delivering a viable baseline that honestly degrades.

### Gate 2 — Implement only on explicit production authorization

Implement one self-contained `skills/resource-aware-execution/SKILL.md`, with name/description that activates when deliberately requested and remains discoverable (`disable-model-invocation: false` or absent). Keep it concise enough that use does not materially erode inference economy. Put stable actionable defaults and critical gates in the root; use optional references only for valuable deeper procedures that need not load normally. The design framework remains in `docs/`; installed skill must not depend on every consumer having the steward's docs checkout, a specific harness, API, live benchmark source, subscription, static model binding, or another invoked skill.

Candidate operating contract to refine, not verbatim requirements:
- Protect the actual task/required output quality and authorized scope. Choose sufficient resource allocation without routine planning overhead; use existing tools/context efficiently; consider rework, latency, provider/quota structure and availability only when material.
- Prefer good safe defaults, deterministic work, proportionate reasoning, and appropriate direct execution. Exploit suitable independent capacity/native workers where actually available and worth overhead, without duplicating Adaptive Delegation's execution/authority. Use current data or fallback to reasonable known defaults; don't fabricate capability/cost/remaining quota.
- Use quality-preserving escalation or stronger initial allocation for consequential work; ensure acceptance evidence, not benchmark claims. Maintain task recoverability as permitted and bound retries; automated recovery claims require actual capability. No hidden spending, configuration changes, unauthorized data routing, scope shrinkage, duplicated side effects or bypass of restrictions.
- Skill-load acknowledgement per canonical guide; concise actual material allocation, deviation/fallback, limitations or blockers when useful. No mandatory tracking, logging, routine quota query, final resource report or no-op receipt.

Reconcile `docs/skills-catalog.md`, shared `personal-skills.toml`, and directly affected navigation only under the explicitly approved source/publication decision. If the human has not selected manifest membership, ask at that consequential point or retain the skill unselected per contract. Framework can be discoverable from appropriate established docs/catalogue at finalization; the draft is linked from this task. Do not introduce new global guidance, a harness-specific manifest, new Python dependencies or modifications to Agent Core distribution engine. Do not implement Infra configuration or tools here; if a separately approved Infra deliverable is required, link that owner task and its verified result.

### Gate 3 — Verify, deliver and distinguish adoption

Before source delivery inspect the final framework/skill consistency, description trigger and a near miss, correct links, clear boundaries and permitted configuration, no accidental mandatory expensive calls, manifest/catalogue/lifecycle consistency and static checks. Run applicable Agent Core maintainer checks, including `python -m unittest discover -s tests -v` for canonical skill addition, in the actual repository. Use ordinary safe Git delivery under approved scope; verify saved source at the intended ref. Do not treat canonical source or green checks as installed behavior.

Live installation/sync to Sprite (or other harness), configured cross-provider adoption and paid runtime test require explicit scope; validate actual available model selection, entitlement/budget and error behavior before claiming support. Prefer representative real work over synthetic spend solely to demonstrate use. If testing is not approved, clearly record unvalidated behavior and leave a follow-up/adoption action or explicit human waiver as appropriate. Close as Completed only when the two required deliverables and their agreed acceptance/verification are established; record deferred optional infrastructure/adoption honestly, do not manufacture a dependency on speculative tools.

## 4. Acceptance scenarios

These are behavior expectations for source review and, when authorized, representative observation, not a compulsory test harness or numerical performance guarantee.

| Scenario | Expected behavior/evidence |
| --- | --- |
| Small task with skill invoked | Direct completion; no obligatory live query, model-choice explanation, worker, resource ledger or new plan. |
| Skill not requested for ordinary work | No new request-led workflow or global preflight. |
| Substantial suitable bounded work | Appropriate economical route may be chosen; actual tool/permission/quality feasibility checked. No needless premium parent or worker allocation. |
| Hard, consequential or tightly coupled task | Start with sufficiently capable intelligence rather than cheap-first ritual; integrate and verify required outcomes. |
| Relevant benchmark and provider signals available | Use compact trustworthy signals, category as relevant, exact/evidenced model mapping; filter on eligibility/capabilities and constraints. |
| Benchmark stale/unavailable/unknown model or harness lacks selector | Fallback to credible defaults or available capable direct execution; no invented ranking/model control or task stall just for data. |
| Shared quota near exhaustion; independent route available | Proportionate proactive allocation where worthwhile, not a switch within same depleted shared meter masquerading as independent capacity. |
| Cheap attempt fails verification | Inspect actual state, bounded correction/escalation when appropriate, protect original quality bar. |
| Lead quota exhausted or provider failure | Actual native recovery only if established; otherwise honest recoverable pause/partial state, avoid unbounded retries and repeated side effects. |
| Unauthorized paid fallback, insufficient budget or privacy prohibition | Honor constraints, stop dependent path or use eligible alternative; no silent spend or scope/authority expansion. |
| Adjacent skills present/absent | Preserve independent owners and existing approval/read-write rules; useful behavior without mandatory skill chain. |
| Normal substantial work after adoption | Observe verified outcome quality, completion/interruptions, actual usage/cost where readily exposed, elapsed time, rework and human supervision. Avoid unsupported comparisons or mandatory evaluation artifacts. |

## Resume Context

### Required before refining/finalizing design
- [Framework draft](../../../docs/resource-aware-execution-framework.md) — accepted intent, design foundations, research links, proposed mechanisms, ownership and limits.
- [Agent Core steward contract](../../../AGENTS.md), [Skill Design Guide](../../../docs/skill-design-guide.md) — production edit gates, invocation metadata, proportionality, observability, integration and verification.
- [Adaptive Delegation skill](../../../skills/adaptive-delegation/SKILL.md) and [task](../delegation/2026-12-10--adaptive-implementation-delegation.md) — existing execution-owned native delegation and authority boundaries; do not duplicate its role.
- [Technical Design](../../../skills/technical-design/SKILL.md) (use Explore or Develop as relevant) and [YAGNI](../../../skills/yagni/SKILL.md) — keep technical depth proportionate, challenge unnecessary infrastructure.
### Conditional
- [Ambitious Thinking and Execution task](../playground/2026-12-16--design-ambitious-and-experimental-building.md) — motivation and independent composition; do not reopen or edit it here.
- [Agent Builder design](../../../docs/agent-builder-design.md), [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md) — continuity and authorized persistence. Read Sync + tasks/docs/remote references when performing authorized maintenance.
- [LiveBench](https://livebench.ai/#/), [harness](https://github.com/LiveBench/LiveBench), [leaderboard source](https://github.com/LiveBench/new-livebench) — machine-readable data feasibility, metric and harness limits. Framework carries other foundational research.
- [OpenCode providers](https://opencode.ai/docs/providers), [agents](https://opencode.ai/docs/agents/), [Go](https://opencode.ai/docs/console/go), [compaction](https://opencode.ai/docs/compaction/), [OpenRouter limits](https://openrouter.ai/docs/api-reference/limits), [ChatGPT/Codex usage](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) — verify current official behavior selectively against actual harness/version.
- [Skills catalogue](../../../docs/skills-catalog.md), [personal manifest](../../../personal-skills.toml), [distribution contract](../../../docs/consumer-repo-enrollment.md) — only for approved canonical addition/adoption.
- [Shared workspace tooling task](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-16--equip-shared-agent-workspace.md) — separately owned Infra surface; read only if an actual integration need emerges, not authority to edit.

**Historical resume cue (not actionable):** Sprite/OpenCode agent: act as steward and design lead; read the saved framework and current task, vet its foundations, investigate bounded evidence from the actual workspace and LiveBench, simplify or improve the technical design as warranted, and present the final minimum viable contract and approval gates. The task deliverables are the reviewed framework and its corresponding portable production skill. Do not confuse completion of the draft with delivery of the skill or live recovery. No paid trial or production changes without covering authority.
