# Task: Make implementation delegation usable and adaptive

**File:** `tasks/2026-12/delegation/2026-12-10--adaptive-implementation-delegation.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** Make delegation genuinely useful in the human's ordinary workflows, allowing a capable executor to adapt to runtime evidence within explicitly authorized limits.

**Deliverables:** A grounded diagnosis of why delegation is not fitting current workflows, a comparison of planning-time versus runtime ownership, a proportionate proposed contract and a representative validation plan.

**Success Bar:** The human can see when delegation helps, how to authorize it without designing every worker, what decisions the executor can make independently, what costs and risks are bounded, and how to establish a net benefit over main-agent execution.

**Chosen Direction:** Human approved pursuing adaptive delegation, reaffirmed on 2026-12-12 as the third workstream after safe skill retirement and Git redesign; exact execution envelope, activation, model selection, approval and fallback rules are unresolved.

**Current State:** The current delegate-implementation skill and Agent Builder tasks reference require a preapproved worker strategy, model/effort and fallback; unplanned delegation is barred. The human reports difficulty integrating this skill into their workflow. Static review rated this opportunity 9/10 (judgment, not measurement).

**Next Action:** Begin by examining actual representative tasks and the human's current experience; determine whether workflow friction, harness capabilities, cost or lack of useful decomposition is the real issue. Compare the existing contract with a bounded runtime delegation envelope and simpler alternatives; recommend one before requesting implementation approval.

**Blockers:** None for read-only design discussion. Any implementation depends on the relevant approved scope and verified capabilities.

## Considerations for the fresh session

- Consider authorizing a class of worker actions with model/effort options, resource/attempt ceilings, allowed scopes, isolation, escalation/stop conditions, and parent-owned integration and verification. Let runtime evidence guide worker count, decomposition, scheduling and ordinary substitutions within that envelope.
- Verify actual intended harness support and usage visibility; do not promise controls that do not exist. Preserve no overlapping writers, confidentiality, scoped authorization, spending limits, traceability and a credible main-agent fallback. Never convert permission to delegate into permission to deploy, publish or mutate unrelated resources.
- Compare the cost of upfront planning and repeated human approval with end-to-end quality, time, tokens and coordination overhead. Consider ordinary execution and no delegation as serious baselines.
- Coordinate any proposed changes to the skill and Agent Builder task contract; no parallel conflicting authority. Use one bounded representative workflow, not an orchestration platform or speculative swarm.

## Permission boundary

The human authorized this task record and index update on 2026-12-10 for future human-started work. This is a design/investigation brief, not permission to edit production skills, publish other changes, launch workers, install tools, modify consumer projects or harness configuration, spend money, or perform external/live operations. Preserve all narrower repository and workplace rules. Obtain explicit approval for the actual implementation scope where required; do not reopen settled decisions unnecessarily.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md) and [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), then relevant sources below at the current revision. Load Agent Builder Sync and its tasks reference for authorized task execution/maintenance. Use Technical Design when the human requests substantive design exploration; the task's next action is investigation and recommendation, not implementation.

- [Delegate Implementation](../../../skills/delegate-implementation/SKILL.md)
- [Agent Builder task contract](../../../skills/agent-builder-sync/references/tasks.md)
- [Trustworthy Git delivery](../../../tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md)

**Resume cue:** Resume "Make implementation delegation usable and adaptive" in Agent Core and discuss the proposed improvements with me.
