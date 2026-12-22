---
title: Ambitious Execution — Design
description: Canonical design for planner-led execution decisions on substantial OpenCode Mobile engineering work.
updated: 2026-12-22
---

# Ambitious Execution — Design

**Status:** The single-skill direction and planner/executor ownership are agreed.
This page anchors future revisions. The production skill and migration still
need approval; the intended behavior has not been implemented or demonstrated.
The [consolidation task][task] owns current work, dated observations and open
decisions.

## Objective and trigger

Improve the odds that a substantial engineering undertaking reaches its agreed
quality and verified delivery with little routine human supervision and less
wasted inference. The skill can improve a draft or an existing task. Its value
is the better decisions it makes about the work, model routes, delegation and
verification; a rewritten task is not a required output. If the task is small
or its plan already addresses the consequential decisions, add nothing.

Use `ambitious-execution` deliberately in the planning role, including when the
human asks a planner to improve execution strategy for an already-defined
task. One agent may plan and later execute in the same session when authorized;
the roles still differ. Ordinary implementation and collaborative design do
not silently activate the skill. Intent and Success and Technical Design keep
their own jobs. Standalone Ambitious Thinking and Experimental Building are
deferred. Creative latitude, material scope changes and new external effects
still require their own authority.

## Ownership

| Owner | Responsibility |
| --- | --- |
| Skill author | Research and distill delegation, model selection and inference efficiency. Encode reusable judgment, evidence and mechanical lookups in one skill package. Update these when experience or material source changes warrant it. |
| Planner using the skill | Read the actual task and resolve the few decisions that affect delivery. Pick or confirm the lead and effort where material, name any worthwhile worker, and make its assignment, starting condition and fallback concrete. Bring forward a decisive check and account for integration and delivery. Save task changes only when authorized. |
| Executor | Own implementation, iteration, verification and authorized delivery. Follow the planned assignment when its conditions hold; make the final call if its assumptions fail or the work changes. Use the direct fallback when appropriate. Resolve routine choices without repeating model research or loading the planning skill again. |

The brief should say enough to drive action without prescribing routine
implementation. “Delegate if useful” leaves the main decision unresolved.
“Once the save contract is stable, assign standard DeepSeek Flash on Go the
stale-edit regression; if existing coverage already proves it or the route
can't be selected, check the gap directly” settles the material choice and
lets the executor act on actual conditions. Add only information that changes
how the current task should be executed. Use the existing task or conversation
and the existing Session Handoff mechanism when requested.

## Execution decisions the planner owns

**Keep shared invariants with one lead.** A sizeable project can still have a
tightly coupled critical path. For a worker, look for a settled interface and
non-overlapping implementation, a focused investigation that saves the lead
broad context, or an independent check with a clear way to verify its result.
Name the expected artifact or finding and the allowed scope; give enough
context to act, including pointers to the actual source and verification.
Count briefing, duplicate context, integration and possible rework alongside
elapsed time and model usage. Start with the smallest effective allocation.
Avoid simultaneous competing writers; verify isolation before concurrent
mutations. The lead inspects the worker's actual contribution and verifies
the integrated result. A useful plan may explicitly keep the work single-agent.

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
   token and cache rates, and the plan's model-specific included usage.
   Go's paid routes share one allowance, but the share consumed by a request
   differs by route. Compare both rates and included usage under explicit
   assumptions. Published usage and any derived estimate are not the
   remaining balance, a hard cap or observed draw. [OpenAI's model docs][openai-models]
   inform Plus candidates; API pricing and access are different evidence.
3. **Local selectability and observed use.** Check the actual OpenCode
   session or target environment for provider-qualified IDs and available
   effort. Check whether the worker can use the planned model under native
   controls and covering authority. Public listing, native selectability,
   successful worker dispatch and known billing are different claims. Where
   evidence is missing, keep the recommendation conditional and state a
   workable fallback.

The proposed package retains the existing LiveBench helper with an on-demand
freshness path and adds a compact provider catalog helper. On first substantial
use, or after a relevant change, gather the current candidate data; otherwise
reuse applicable evidence. Helpers are bounded, public, read-only lookups with
provenance and honest missing-data behavior. Native OpenCode discovery remains
the source for the actual environment. The executor receives the decisions and
any material conditions, not a leaderboard dump or a lookup routine.

Both [Go limits][go] and [Plus shared limits][plus] can bind while work is in
progress. Treat unknown remaining quota as unknown. Preserve a realistic path
to integration and verification, with a usable checked state if interruption
is plausible. If a route stops, an operator may need to resume it or select an
authorized alternative; a stopped lead cannot switch itself. No automatic
balance spending, credential access, provider setup or paid fallback.

## How the skill learns and is revised

Learn on authorized real work. An eligible but unproven worker can receive
one useful low-risk assignment with an inspectable result and direct fallback.
Record the exact route and observed result where available on authorized
maintenance. Prefer evidence of a verified contribution, rework, interruption
or human steering over raw token counts. Promote reusable findings into the
skill's guidance or a compact supporting reference when they earn their place.
There is no separate resource profile, background tracker, trained router or
required worker probe.

This document owns the intended design and its rationale. The future
`SKILL.md` and selectively loaded references will own planner-facing
instructions, while scripts implement lookups. Executors need the applicable
brief, not this repository or the author's research. Keep future revisions
aligned here when they change the intended contract. Use the [task][task] for
open decisions, dated evidence, the replacement of the two predecessors and
validation. Canonical source delivery, Mobile adoption and demonstrated
engineering value are separate outcomes.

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
[go]: https://opencode.ai/docs/console/go#usage-limits
[plus]: https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits
