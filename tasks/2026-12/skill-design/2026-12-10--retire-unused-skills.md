# Task: Retire redundant skills and consolidate session handoff

**File:** `tasks/2026-12/skill-design/2026-12-10--retire-unused-skills.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** Reduce unnecessary skill overhead and make end-of-session continuation easy to understand and use.

**Deliverables:** Archive the three approved redundant skills; replace Action Clarity and Agent Builder Next Prompt with Session Handoff; reconcile selected manifest, canonical guidance and direct dependencies. Distinguish source delivery from installed-copy retirement and actual behavior.

**Success Bar:** The human can read a concise next-steps briefing and copy a separate prompt to the next agent without reviewing the prompt itself. The prompt identifies itself as a prior-agent handoff and points to accessible saved task context rather than duplicating it. Safe approval and Git responsibilities survive skill retirement.

**Chosen Direction:** On 2026-12-12 the human approved retirement of review-before-approval, commit-changes and create-markdown-diagrams, and explicitly approved the independent session-handoff replacement and direct implementation on main. Session Handoff produces both outputs by default, consumes Sync results when invoked together, remains read-only and works independently. No redesign of Git or System Operations in this initiative; only reconcile references to retired skills. Keep the Operations maintenance reference unchanged.

**Current State:** Canonical source change includes archived originals, selected manifest reduction (27 to 24 skills), Session Handoff, removal of Sync's Next Prompt reference, and dependent skill/docs reconciliation. Separate Pi/Devin commit-agent definitions remain untouched. Source delivery and actual harness adoption are distinct; no installed-copy removal or fresh-session trial in this change.

**Next Action:** On separately authorized selected-harness adoption, inspect exact existing installed copies and ownership, preserve modified/unowned resources, and agree safe cleanup of obsolete copies. Verify Session Handoff with Sync and independently in a representative fresh session. No new global prune mechanism.

**Blockers:** Installed state and actual invocation behavior are unverified. Normal manifest deselection does not uninstall previously published copies.

## Permission boundary

The human approved canonical source implementation directly on main on 2026-12-12. No permission for consumer migration, local harness installation or cleanup, worker launch, or unrelated Git workflow/System Operations redesign. Existing scoped repository and workplace gates prevail.

## Resume context

- [Steward guidance](../../../AGENTS.md) and [Skill Design Guide](../../../docs/skill-design-guide.md)
- [Personal manifest](../../../personal-skills.toml), [Skills catalogue](../../../docs/skills-catalog.md), [Session Handoff](../../../skills/session-handoff/SKILL.md)
- [Distribution contract](../../../docs/consumer-repo-enrollment.md) — exact ownership and non-pruning behavior
- Archived originals and Next Prompt reference are linked in the Skills catalogue.
- [Trustworthy Git delivery](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) and [System Operations refinement](../system-operations/2026-12-10--capability-oriented-system-operations.md) remain separate initiatives.

**Resume cue:** Resume the skill retirement and Session Handoff initiative. Source work is approved; inspect adoption and cleanup only within separately authorized scope.
