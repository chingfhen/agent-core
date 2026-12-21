# Task: Design Resource-Aware Execution

**File:** tasks/2026-12/skill-design/2026-12-21--design-resource-aware-execution.md
**Created:** 2026-12-21
**Last Updated:** 2026-12-21

## Current

**Priority:** Next
**Status:** Active
**Goal:** Maximize useful, verified agent outcomes within available compute, time, quota and financial constraints without sacrificing necessary quality or imposing excessive ceremony.
**Deliverables:** Collaborative research and design proposal for a portable resource-aware-execution skill, including ownership boundaries, activation, practical resource allocation and validation scenarios.
**Success Bar:** Human understands and approves a proportionate design; it addresses real quota interruptions and supports economical execution without unnecessary delegation or provider coupling.
**Chosen Direction:** Standalone provider-independent skill, explicitly invoked (proposed disable-model-invocation: true; reconcile with current Agent Core invocation contract). No hardcoded model names, prices, subscriptions or mandatory skill dependencies. Optimize productivity, not merely token minimization.
**Current State:** Early discussion captured; no implementation or live configuration performed.
**Next Action:** Resume collaborative design exploration at higher reasoning effort when the human's allowance resets. Review existing Adaptive Delegation and related skills, verify provider capabilities, challenge assumptions and propose a minimal design for human review.
**Blockers:** None for design; human intends to resume after usage reset.
**Permission Boundary:** Research and design only on resumption; no production skill edits, infrastructure changes, subscriptions, spending, or publication of installed skills without separate approval.

## Design context

The human experiences ChatGPT Plus five-hour shared allowance interruptions even while weekly capacity remains. A Sprite/OpenCode task previously stalled on quota exhaustion. Preserve the personal ChatGPT account and memory while exploring independent engineering capacity. ChatGPT Pro (reported weekly-only shared limit) remains a promising but more expensive alternative; compare current official terms before relying on them.

Explore context economy, selective reasoning, resource allocation across available providers, and execution resilience. In particular:
- OpenCode reportedly supports Go subscription balance fallback (Use balance), allowing subsequent requests to use funded pay-as-you-go credit after quota exhaustion. Verify exact behavior, model eligibility, spending controls, and failure modes; do not promise uninterrupted execution.
- OpenCode reportedly supports provider/model-specific subagents. A GPT primary agent authenticated through a ChatGPT subscription could delegate suitable work to an economical OpenCode Go worker, using independent allowances within one workflow. Verify supported authentication, terms, model configuration, quota accounting, concurrency and behavior when the primary agent itself exhausts quota. Native ChatGPT app delegation to external OpenCode workers is not established.
- Consider cheaper exploration, routine implementation and independent verification while preserving premium reasoning for difficult decisions and final judgment. Delegation overhead, context transfer, worker quality and rework can outweigh savings. Cross-model review is a potential benefit, not proof of quality.
- Consider quota-aware continuity and recoverable checkpoints, avoiding speculative orchestration or automatic paid fallback without authorized budgets. Determine what resource signals are actually exposed versus unknowable.
- Compare Plus + Go ($30/month at previously discussed prices), Go Plus, separate subscription and Pro as experiments, not locked recommendations. Verify current prices and limits; no purchase approved.

## Proposed ownership boundaries

Resource-Aware Execution owns resource tradeoff judgment and resource-conscious strategy; Adaptive Delegation owns whether/how to delegate and parent accountability. Agent Workspace Infrastructure owns authentication, provider configuration, model availability and billing/fallback controls. Agent Builder owns portable context and authorized persistence, not billing or provider selection. Ambitious Thinking/Execution own outcome ambition and execution depth. Reconcile overlap with YAGNI and existing skills rather than introducing redundant workflows.

## Resume Context

### Required before design recommendation
- [Adaptive Delegation task](../delegation/2026-12-10--adaptive-implementation-delegation.md) — existing design and ownership.
- [Adaptive Delegation skill](../../../../skills/adaptive-delegation/SKILL.md) — current operative behavior.
- [Agent Core steward contract](../../../../AGENTS.md) — activation, permissions and production edit gates.
### Conditional
- [Ambitious Thinking and Execution task](../playground/2026-12-16--design-ambitious-and-experimental-building.md) — complementary ambition boundaries.
- [OpenCode Go documentation](https://opencode.ai/docs/console/go) and [OpenCode agents](https://opencode.ai/docs/agents/) — starting points for current capability verification.

## Open questions

What resource signals can agents reliably observe? What defaults should be portable versus harness-specific? How should the skill interact with Adaptive Delegation without duplicating it? Should it be explicitly invoked only, and how does that fit the current invocation contract? How should authorized cost ceilings, fallback and quota exhaustion be handled? What representative experiments demonstrate improved throughput and quality rather than merely lower token counts?

Prior conversation decisions are design inputs, not production approval. Provider claims and actual Sprite behavior remain unverified in this task. Keep the design simple and proportionate.
