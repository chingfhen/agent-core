# Task: Redesign YAGNI around total simplicity

**File:** `tasks/2026-12/skill-design/2026-12-10--redesign-yagni.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-10
**Priority:** Next
**Status:** Active

**Goal:** Preserve the value of deliberate minimalism without constraining capable models to short code, rigid presentation or brittle rules.

**Deliverables:** A focused principle-first redesign proposal, with before/after examples and a small representative comparison plan.

**Success Bar:** The skill helps agents choose the least burdensome adequate solution over its lifetime, while retaining correctness, maintainability, security, explicit requirements and useful verification. It remains easy to invoke and does not distort unrelated communication.

**Chosen Direction:** Human approved the redesign direction; exact skill text, mode behavior and implementation remain for the fresh session.

**Current State:** Current YAGNI uses a fixed ladder, shortest diff/one-line preferences, mandatory comments, output limits, persistent behavior and a one-check rule. These can conflict with comprehensibility and proportionate testing. Static review rated the opportunity 8.5/10.

**Next Action:** Read the current skill and examine a few realistic counterexamples. Propose a concise replacement that retains the useful challenge to speculative work and native/reuse preference without imposing code length or fixed reporting. Present the actual edit scope before changing production source.

**Blockers:** None for read-only design discussion. Any implementation depends on the relevant approved scope and verified capabilities.

## Considerations for the fresh session

- Optimize total burden: implementation, cognitive effort, maintenance, debugging, performance, migration and human supervision, rather than number of lines or files.
- Challenge whether the feature is needed; prefer existing/native capabilities where fit, but let the agent choose based on evidence. A longer clear linear-time implementation can be better than a clever short one.
- Replace mandatory yagni comments, three-line answer ceilings and arbitrary testing quotas with proportionate judgment. Examine whether persistent modes and intensity levels earn their keep; preserve useful human controls unless the human approves a change.
- Retain safeguards for correctness, privacy, security, accessibility, explicit requirements and observed physical/operational realities. Do not make a new skill or change unrelated workflows.

## Permission boundary

The human authorized this task record and index update on 2026-12-10 for future human-started work. This is a design/investigation brief, not permission to edit production skills, publish other changes, launch workers, install tools, modify consumer projects or harness configuration, spend money, or perform external/live operations. Preserve all narrower repository and workplace rules. Obtain explicit approval for the actual implementation scope where required; do not reopen settled decisions unnecessarily.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md) and [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), then relevant sources below at the current revision. Load Agent Builder and its tasks reference for authorized task execution/maintenance. Use Technical Design when the human requests substantive design exploration; the task's next action is investigation and recommendation, not implementation.

- [Current YAGNI](../../../skills/yagni/SKILL.md)

**Resume cue:** Resume "Redesign YAGNI around total simplicity" in Agent Core and discuss the proposed improvements with me.
