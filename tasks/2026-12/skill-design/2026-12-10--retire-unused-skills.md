# Task: Review and retire unused personal skills

**File:** `tasks/2026-12/skill-design/2026-12-10--retire-unused-skills.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-10
**Priority:** Next
**Status:** Active

**Goal:** Reduce unnecessary selected skills and context/maintenance burden based on actual usefulness to the human, while keeping valuable capabilities recoverable.

**Deliverables:** A recommended keep/unselect/archive list, exact affected dependencies, an approved retirement plan and proportionate checks.

**Success Bar:** The human can see what would disappear from discovery versus what remains reusable, whether ordinary model execution covers the job, and how to remove obsolete installed copies safely without touching unrelated resources.

**Chosen Direction:** Human explicitly reports rarely using create-markdown-diagrams and commit-changes and wants a retirement review. They are initial candidates, not approved removals. Other unused skills may be suggested only with a reason.

**Current State:** Both candidates are selected in personal-skills.toml. Mermaid root is ~1,040 lines and contains useful specialized expertise, but the human does not prioritize restructuring it. Commit Changes may duplicate normal Git execution; verify any special contract, subagent or consumer references. No removals performed.

**Next Action:** Check the manifest, catalogue, canonical skills and actual direct references. Ask for usage input only where the decision depends on it. Compare keeping, unselecting, archiving or integrating genuinely unique knowledge. Propose a small candidate-specific retirement plan for approval.

**Blockers:** None for read-only design discussion. Any implementation depends on the relevant approved scope and verified capabilities.

## Considerations for the fresh session

- Do not make low usage alone proof of no value: rare specialist skills can be retained unselected. Prioritize the two named candidates; no automatic catalogue-wide purge, arbitrary numeric target or Mermaid rewrite.
- Distinguish source archive, manifest deselection, catalogue status and installed-copy removal. Normal sync is non-destructive for removed manifest entries; follow existing ownership/fingerprint safeguards and propose explicit cleanup only where authorized. Check Pi/Devin/OpenCode references, commit-agent relationship, and stale copies without assuming they exist.
- Preserve recoverable history and needed unique contracts. Verify references and selected skill paths after any separately approved change. No deletion, manifest edit, archive move or harness sync in this task-authoring pass.

## Permission boundary

The human authorized this task record and index update on 2026-12-10 for future human-started work. This is a design/investigation brief, not permission to edit production skills, publish other changes, launch workers, install tools, modify consumer projects or harness configuration, spend money, or perform external/live operations. Preserve all narrower repository and workplace rules. Obtain explicit approval for the actual implementation scope where required; do not reopen settled decisions unnecessarily.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md) and [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), then relevant sources below at the current revision. Load Agent Builder and its tasks reference for authorized task execution/maintenance. Use Technical Design when the human requests substantive design exploration; the task's next action is investigation and recommendation, not implementation.

- [Personal manifest](../../../personal-skills.toml)
- [Skills catalogue](../../../docs/skills-catalog.md)
- [Mermaid skill](../../../skills/create-markdown-diagrams/SKILL.md)
- [Commit Changes](../../../skills/commit-changes/SKILL.md)
- [Distribution contract](../../../docs/consumer-repo-enrollment.md)

**Resume cue:** Resume "Review and retire unused personal skills" in Agent Core and discuss the proposed improvements with me.
