# Task: Refine Grilling for high-value human decisions

**File:** `tasks/2026-12/skill-design/2026-12-10--refine-grilling.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** Improve a frequently used interactive design-interrogation skill so the agent resolves discoverable questions independently and makes human deliberation productive rather than unnecessarily sequential.

**Deliverables:** A focused review of actual interaction friction, a proposed interaction policy preserving Grilling's distinctive purpose, and representative comparison scenarios.

**Success Bar:** The human gets meaningful recommended questions in an appropriate sequence, with fewer avoidable turns, enough context to form preferences, and no loss of depth, challenge, or control of consequential decisions.

**Chosen Direction:** Human wants deeper review of Grilling, reaffirmed on 2026-12-12 as fourth in the skill-improvement sequence, after adaptive delegation. Grouping independent questions is a hypothesis; one-at-a-time interaction may be a valued feature and must not be removed blindly.

**Current State:** Current skill requires one question at a time, recommended answers and interactive choice tools when available. It already instructs agents to inspect the codebase instead of asking discoverable questions. Static review rated the improvement opportunity 6/10, but frequent usage raises practical relevance.

**Next Action:** Explore with the human what they value in Grilling and where it stalls. Compare existing dependency-aware single questions with selective batching of independent decisions or agent-led resolution of routine unknowns. Recommend a narrow change only where it improves actual experience.

**Blockers:** None for read-only design discussion. Any implementation depends on the relevant approved scope and verified capabilities.

## Considerations for the fresh session

- Preserve explicit interrogation intent, constructive challenge, concrete recommendations and human ownership of consequential choices. Do not convert Grilling into a questionnaire, generic planning skill or automatic implementation workflow.
- Distinguish questions requiring human judgment from facts discoverable in docs/code/tools. Ask sequentially where answers depend on each other, consider grouping when independent and genuinely less burdensome, and use the host's suitable interface without forcing choices where open discussion works better.
- Contrast the job with Intent and Success and Technical Design; do not create overlap or remove the distinctive interaction mode for the sake of brevity.
- Evaluate a few real or representative planning interactions before approving exact edits.

## Permission boundary

The human authorized this task record and index update on 2026-12-10 for future human-started work. This is a design/investigation brief, not permission to edit production skills, publish other changes, launch workers, install tools, modify consumer projects or harness configuration, spend money, or perform external/live operations. Preserve all narrower repository and workplace rules. Obtain explicit approval for the actual implementation scope where required; do not reopen settled decisions unnecessarily.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md) and [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), then relevant sources below at the current revision. Load Agent Builder Sync and its tasks reference for authorized task execution/maintenance. Use Technical Design when the human requests substantive design exploration; the task's next action is investigation and recommendation, not implementation.

- [Grilling](../../../skills/grilling/SKILL.md)
- [Intent and Success](../../../skills/intent-and-success/SKILL.md)
- [Technical Design](../../../skills/technical-design/SKILL.md)

**Resume cue:** Resume "Refine Grilling for high-value human decisions" in Agent Core and discuss the proposed improvements with me.
