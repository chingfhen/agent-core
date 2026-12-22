---
title: Ambitious Execution — Design
description: Canonical design for planner-led execution decisions on substantial OpenCode Mobile engineering work.
updated: 2026-12-22
---

# Ambitious Execution — Design

**Status:** Implemented in the [Ambitious Execution skill](../skills/ambitious-execution/SKILL.md).
Source delivery, Mobile adoption and real-work validation are separate stages.
The [consolidation task][task] records acceptance evidence and adoption state.

## Objective and trigger

Improve the odds that a substantial engineering undertaking reaches its agreed
quality and verified delivery with little routine human supervision and less
wasted inference. The skill can improve a draft or an existing task. Its value
is the better decisions it makes about the work, model routes, delegation and
verification; a rewritten task is not a required output. If the task is small
or its plan already addresses the consequential decisions, add nothing.

The name describes how the skill supports execution of an already ambitious
task; it does not mean making the task itself more ambitious. Work within the
agreed goal and scope. Better allocation, earlier checks and stronger evidence
serve that goal, rather than adding features or expanding it without approval.

`ambitious-execution` is model-discoverable and request-only. An explicit
request such as “Apply Ambitious Execution to this task” or a deliberate
attachment starts a planning pass. A large task alone, ordinary implementation
and collaborative design do not trigger it. One agent may plan and later execute
in the same session when authorized; the roles still differ. Intent and
Success and Technical Design keep their own jobs. Standalone Ambitious
Thinking and Experimental Building are deferred. Creative latitude, material
scope changes and new external effects still require their own authority.

## Ownership

| Owner | Responsibility |
| --- | --- |
| Skill author | Research and distill delegation, model selection and inference efficiency. Encode reusable judgment, evidence and mechanical lookups in one skill package. Update these when experience or material source changes warrant it. |
| Planner using the skill | Read the actual task and resolve the few decisions that affect delivery. Pick or confirm the lead and effort where material; for a worthwhile worker, name the native agent and exact provider-qualified model route, the deliverable, trigger and fallback. Bring forward a decisive check and account for integration and delivery. Save task changes only when authorized. |
| Executor | Own implementation, iteration, verification and authorized delivery. Follow the planned assignment when its conditions hold; make the final call if its assumptions fail or the work changes. Use the direct fallback when appropriate. Resolve routine choices without repeating model research or loading the planning skill again. |

Use the existing task or conversation and add only information that changes how
to execute it. “Delegate if useful” leaves the main decision unresolved; a
bounded assignment on a named route, with an observable start condition and a
direct fallback, lets the executor act. Name what the lead will inspect and
verify. Keep this compact for Mobile and use the existing Session Handoff
mechanism when requested. Ask a native selectable question when a material
choice genuinely needs the human; routine allocation remains planner-owned.

## Execution decisions the planner owns

**Keep shared invariants with one lead.** A sizeable project can still have a
tightly coupled critical path. For a worker, look for a settled interface and
non-overlapping implementation, a focused investigation that saves the lead
broad context, or an independent check with a clear way to verify its result.
Start with the smallest effective allocation, usually one worker when one is
worthwhile. Give the worker a different deliverable from the lead's, with an
identified revision or checked state, narrow source pointers, permitted scope,
the expected artifact or finding, and a stop condition. Preserve decisive
evidence by reference rather than copying the whole task or transcript. Count
briefing, duplicated context, integration and possible rework alongside elapsed
time and model usage. If the lead would have to redo the contribution to trust
it, do it directly. Avoid competing writers and verify isolation before
concurrent mutations; a separate session alone does not provide it. The lead
inspects the worker's actual contribution and verifies the integrated result.
A useful plan may explicitly keep the work single-agent.

**Prevent expensive rework early.** Identify the highest-consequence
assumption or integration point and the cheapest real check that could disprove
it. Name the user-visible evidence required at the end. Use project-native
tools and targeted feedback during iteration, with broader checks when risk
or delivery requires them. Preserve full source and decisive error evidence
by reference; compact briefs and results can omit repetition without
discarding details needed to repair or verify the work. Reuse checked state
for recovery when useful. The task and applicable permissions govern
commits, deployments and other external effects.

**Allocate intelligence and quota by contribution.** In this user's setup a
capable ChatGPT Plus lead, such as a suitable Sol or Terra model, is a likely
default for the hard, connected work. Consider an eligible Go worker for a
bounded contribution with a reliable check. A Plus worker such as Luna may
also fit; when it shares the lead's subscription meter it adds no independent
allowance. Use a stronger model or effort when the expected quality or
avoided rework warrants it. Compare the actual route and variant, and avoid
unnecessary model switches. These are starting preferences, not fixed
rankings or spending authority.

## Model evidence and lookup boundaries

Model selection combines three distinct kinds of evidence:

1. **Fit for the assignment.** Prefer verified results on comparable work.
   Use a small [LiveBench][livebench] comparison when it could change the
   decision: Long Agentic for sustained tool work, Coding for bounded tested
   changes, and the relevant category for other contributions. Preserve the
   release and configuration caveats. Scores and normalized benchmark costs
   do not measure subscription usage or prove equivalence between variants.
2. **Provider economics.** Read current [Go catalog metadata][go-models] for
   exact route and canonical model IDs, offered effort and tool support,
   token and cache rates, conditional price multipliers, and the plan's
   model-specific included usage.
   Go's paid routes share one allowance, but the share consumed by a request
   differs by route. Compare both rates and included usage under explicit
   assumptions. Published usage and any derived estimate are not the
   remaining balance, a hard cap or observed draw. [OpenAI's model docs][openai-models]
   inform Plus candidates; API pricing and access are different evidence.
3. **Local selectability and observed use.** Check the target OpenCode
   Location and execution session for the exact selectable provider-qualified
   route and available variants. Match the selectable ID, even when another
   route shares its underlying model ID. Check the native agent binding and
   whether an explicit override is available and permitted on the actual
   dispatch surface. An unbound child inherits its parent's model in the
   [documented native mechanism][oc-agents]. Naming the model in a worker
   prompt does not select it. If planning and execution happen in different
   sessions, or the route changes, the executor rechecks the narrow dispatch
   condition once. Public listing, native selectability, permitted override,
   observed child model/effort and actual billing are different claims. Use the
   direct fallback when exact selection cannot be established.

The package has two optional lookups:

- **LiveBench:** Retain the tested parser and official, dated assets. Keep a
  clearly labeled vetted pin and an explicit release input. When freshness
  could change a choice, the planner resolves a trustworthy date from the
  official board and passes it explicitly. A failed or unverifiable fresh
  lookup never silently substitutes the pin. Do not automate discovery from
  the frontend bundle; label a deliberately reused dated comparison as such.
- **Go catalog:** Fetch the official public Go list and return only requested
  exact routes. Keep the canonical identity, supported tools and efforts,
  available token/cache rates, conditional multipliers, plan-specific included
  usage, and provenance. Keep standard and Fast rows distinct even when they
  share a canonical model. For Plus, use native discovery alongside official
  [ChatGPT/Codex model guidance][openai-models]; do not infer subscription
  eligibility or draw from API pricing.

Refresh candidate evidence on first substantial use where it could change an
allocation, or after relevant route, tool, plan or evidence changes. Otherwise
reuse applicable evidence. Both lookups use bounded public reads, explicit
missing-data behavior, and no credentials, project payloads or persistent
state. If a lookup is unavailable, use relevant verified outcomes or dated
evidence with its limits; keep an uncertain choice conditional or go direct.
The executor receives the decisions and their conditions.

Both [Go limits][go] and [Plus shared limits][plus] can bind while work is in
progress. Treat unknown remaining quota as unknown rather than a full window.
Consult an already authorized live meter or ask the human only when the answer
would change the plan. A subscription-only allowance is not authority to spend
from a configured balance after the limit. Preserve enough capacity or a
checked recovery point for integration and verification. If the lead stops,
an operator may have to resume it or choose an authorized alternative; check
uncertain effects before replaying them. No automatic balance spending,
credential access, provider setup or paid fallback.

## How the skill learns and is revised

Learn on authorized real work. An eligible, exactly selectable but unproven
worker can receive one useful low-risk assignment with an inspectable result
and direct fallback. On authorized maintenance, use ordinary task evidence:
actual route and effort if exposed, the verified contribution or reason for
fallback, rework, interruption and human steering. Promote a finding into
compact skill guidance when it is reusable and supported by comparable work or
explains a material failure. One successful run is not evidence of general
savings. There is no separate resource profile, background tracker, trained
router or required worker probe.

## Replacement and adoption

This document is the design anchor. The short `SKILL.md` and selectively
loaded guidance own planner-facing instructions; scripts implement lookups.
The one selected skill replaces `adaptive-delegation` and
`resource-aware-execution`; both predecessors are archived in the
[catalogue](skills-catalog.md#superseded--retained-source-for-comparison-and-rollback-not-selected).
Ordinary execution retains
in-scope judgment, narrower task constraints, native permission checks and
parent accountability without an automatic planning pass. No provider or
harness configuration is part of the skill migration.

After separate adoption authority, use normal selected-harness sync and
verify the Mobile activation path and retirement of unchanged owned copies.
Distinguish preserved modified or unowned copies from retirement. Then observe
one authorized substantial TripVerge task: did the plan change a useful
decision, how much rework or steering followed, and did the lead reach the
original verification bar or establish an exact blocker? A sound direct
fallback is a valid result. The [task][task] records dated evidence and the
specific acceptance and delivery sequence.

### Research basis

- [When Sub-Agents Work in Parallel](https://arxiv.org/html/2610.10263) and
  [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296v3):
  use decomposition, bounded ownership and independent verification to select
  work; concurrency is no guarantee of higher quality or lower consumption.
- [Token Reduction Is Not Cost Reduction](https://arxiv.org/html/2607.12161v4) and
  [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents):
  optimize for verified work per resource, preserve actionable context, and
  avoid treating smaller tool output as measured quota savings.
- [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents):
  use checked intermediate progress and actual end-to-end behavior to establish
  completion. These sources inform the design; none validates this skill in
  OpenCode Mobile.

[task]: ../tasks/2026-12/playground/2026-12-16--design-ambitious-and-experimental-building.md
[livebench]: https://livebench.ai/
[go-models]: https://opencode.ai/docs/console/api/models
[openai-models]: https://developers.openai.com/codex/models
[oc-agents]: https://opencode.ai/docs/agents/#model
[go]: https://opencode.ai/docs/console/go#usage-limits
[plus]: https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits
