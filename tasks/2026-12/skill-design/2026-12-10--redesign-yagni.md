# Task: Redesign YAGNI around total simplicity

**File:** `tasks/2026-12/skill-design/2026-12-10--redesign-yagni.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-10
**Priority:** Next
**Status:** Active

**Goal:** Preserve deliberate minimalism without constraining capable models to short code, rigid presentation or brittle rules.

**Deliverables:** Principle-first replacement skill, representative before/after examples and a lightweight comparison plan.

**Success Bar:** Choose the least burdensome adequate solution over its useful lifetime while retaining correctness, maintainability, security, explicit requirements and useful verification. Remain easy to invoke without distorting unrelated communication.

**Chosen Direction:** Human accepted the recommended principle-first rewrite on 2026-12-10 and left implementation details to the steward. Keep YAGNI independent as a judgment lens, not a planning or design workflow. Remove fixed intensity levels and default session persistence; retain explicit ongoing session use and stop controls. Consider alternatives selectively when they could materially reduce total burden.

**Current State:** Replacement source and catalogue reconciled in this change. The fixed ladder, one-line/shortest-diff preference, mandatory comments, output ceiling and arbitrary test quota are removed. Source review is not evidence of improved agent behavior; installed copies and behavioral comparison remain unverified.

**Next Action:** On human request, compare the current skill against the previous version and an ordinary no-skill baseline using a few representative scenarios, or collect evidence during normal use. No separate planning skill proposed or authorized.

**Blockers:** No known design blocker. Behavioral validation requires a suitable harness and authorization for any separate experiments or workers; selected-harness installation is distinct.

## Representative comparison plan

Use identical scenarios and context for no skill, the pre-redesign skill (available in Git history), and the redesigned skill. Where practical, blind the reviewer to configuration. Compare unnecessary work, total burden, correctness, maintenance, verification, and compliance with existing constraints. Do not infer a measured benefit from static review.

- Speculative feature: deferral remains appropriate.
- Repeated validation: a shared abstraction may reduce inconsistency rather than duplicate rules.
- Dependency choice: a proven library may reduce total maintenance despite adding a dependency.
- Operational automation: a small reusable script may reduce recurring human/agent effort.
- Correctness-critical path: adequate checks and safety constraints take precedence over code brevity.

Keep comparisons small and representative; do not build a benchmark framework or require testing during unrelated work.

## Permission boundary

The human accepted the presented scoped source/catalogue/task change on 2026-12-10. No permission to launch workers, install or publish to harnesses, modify consumer projects or configuration, spend money, or perform external/live experiments. Preserve narrower repository and workplace rules. Further changes or formal experiments require applicable authorization.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md), [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), and [current YAGNI](../../../skills/yagni/SKILL.md). The prior version is preserved in Git history. Load Agent Builder and its tasks reference for authorized task execution/maintenance.

**Resume cue:** Resume "Redesign YAGNI around total simplicity" to evaluate the redesigned skill against representative work, if requested.
