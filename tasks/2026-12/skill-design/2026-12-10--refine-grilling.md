# Task: Refine Grilling for high-value human decisions

**File:** `tasks/2026-12/skill-design/2026-12-10--refine-grilling.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-13
**Priority:** Next
**Status:** Active

**Goal:** Make human-agent collaboration more productive and enjoyable through well-timed, high-quality, selectable questions, particularly on mobile.

**Deliverables:** A concise revised Grilling skill and proportionate representative interaction validation, subject to separate implementation/validation authorization.

**Success Bar:** The agent recognizes worthwhile opportunities without explicit invocation, asks useful questions with meaningful selectable answers and grounded recommendations, and preserves momentum, human control and autonomous execution. Zero questions is a valid outcome. Avoid incessant questioning, artificial completeness, and new approval gates.

**Chosen Direction:** On 2026-12-13 the human accepted approach C (proactive selective interrogation) and endorsed the subsequent refinement proposal. Grilling owns the interaction technique, not codebase investigation, intent discovery, technical design or execution. The author defines purpose, phase boundaries and interaction preferences; the executing agent judges the appropriate timing, question, depth and frequency in context.

**Current State:** Design agreed; production skill unchanged. Existing skill mandates sequential questions, codebase investigation, selectable tools when available, and continued interrogation until important branches resolve. Human reported a previous OpenCode Mobile session failed to produce selectable questions due to cross-harness compatibility issues; actual cause and current tool behavior remain unverified.

**Next Action:** On explicit skill-edit approval, draft a narrow revision to Grilling and reconcile its directly affected catalogue entry. Preserve explicit invocation and native selectable interaction. Validate representative behavior and OpenCode Mobile tool compatibility only within separately authorized scope.

**Blockers:** Production edit approval and runtime validation authorization/capability evidence remain outstanding; no blocker to reviewing the saved design.

## Agreed design and rationale

- Proactively recognize opportunities during collaborative exploration, design and pre-execution alignment. Do not make the human remember skill names; avoid mandatory invocation or planning gates.
- Do not initiate grilling during authorized autonomous execution (e.g. the human says proceed and leaves for lunch). Genuine blockers and required permissions remain the underlying workflow's responsibility.
- Remove Grilling's codebase-investigation instruction; investigation belongs to the underlying work. Do not duplicate Intent and Success or Technical Design, or hardcode cross-skill dependencies. Use a discoverable description and concise body so the agent recognizes relevant situations naturally.
- Ask questions worth the human's attention, helping form preferences and improving decisions. Offer concrete recommendations and meaningful selectable options; preserve natural discussion when it is more suitable. Prefer host-native selectable-question tools when available and appropriate, discovering actual capabilities rather than assuming tool names; gracefully fall back to text if unsupported.
- Preserve one-at-a-time as a useful default for substantial or dependent questions, not a rigid rule. Group independent questions only when genuinely easier. Do not require exhaustive interrogation; stop naturally once further questions add little value. Explicit grilling can support sustained dialogue without endless questioning.
- No new infrastructure, modes framework, global guidance, cross-skill orchestration or additional approval gates. Keep scope to Grilling and directly affected metadata.

## Representative validation (not yet performed)

- Collaborative consequential product/design discussion: proactively offer a useful selectable question with a grounded recommendation.
- Clear routine work or no valuable question: continue without grilling.
- Approved autonomous execution: no Grilling interruption; existing genuine-blocker/permission handling remains.
- Explicit grilling: adapt sequence and stop without needless turns.
- OpenCode Mobile and other applicable harnesses: verify actual native selectable interaction and honest fallback; source review alone does not demonstrate runtime behavior.

## Permission boundary

The human authorized task/index maintenance on 2026-12-10 and this audit checkpoint on 2026-12-13. Design agreement is not authorization to edit production skills, publish unrelated changes, run experiments, launch workers, install tools, modify consumer projects or harness configuration, or spend money. Obtain explicit approval for production edits and applicable validation; preserve narrower repository/workplace rules. No implementation or runtime verification has occurred.

## Resume context

- [Agent Core steward guidance](../../../AGENTS.md) — production skill and task-write boundaries.
- [Approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles) — marginal value, selective activation and autonomy.
- [Current Grilling](../../../skills/grilling/SKILL.md) — required before proposed edit.
- [YAGNI](../../../skills/yagni/SKILL.md) — precedent for selective proactive activation, not a dependency.
- [Intent and Success](../../../skills/intent-and-success/SKILL.md) and [Technical Design](../../../skills/technical-design/SKILL.md) — adjacent ownership, consult when needed to avoid overlap.
- [Skill catalogue](../../../docs/skills-catalog.md) — reconcile the affected entry only when the production revision is authorized.

**Resume cue:** Resume the agreed proactive Grilling redesign in Agent Core; use this task as the audit and continuation brief. Do not reopen settled design decisions without material new evidence.
