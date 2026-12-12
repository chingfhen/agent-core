# Task: Retire redundant skills and consolidate session handoff

**File:** `tasks/2026-12/skill-design/2026-12-10--retire-unused-skills.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** Reduce unnecessary skill overhead and make end-of-session continuation easy to understand and use.

**Deliverables:** Source retirement and Session Handoff (delivered); safe manifest reconciliation in normal CLI sync; concise removal/preservation receipts, proportionate regression tests, and updated distribution contracts. Actual harness adoption and Session Handoff behavior are separate validation outcomes.

**Success Bar:** The human can read a concise next-steps briefing and copy a separate prompt to the next agent without reviewing the prompt itself. The prompt identifies itself as a prior-agent handoff and points to accessible saved task context rather than duplicating it. Safe approval and Git responsibilities survive skill retirement. Normal sync removes only deselected, unchanged, fingerprint-owned native skills in the selected harness, preserves modified or unowned resources, reports exact removals and conflicts, and retains transactional rollback.

**Chosen Direction:** On 2026-12-12 the human approved retirement of review-before-approval, commit-changes and create-markdown-diagrams, and explicitly approved the independent session-handoff replacement and direct implementation on main. Session Handoff produces both outputs by default, consumes Sync results when invoked together, remains read-only and works independently. No redesign of Git or System Operations in this initiative; only reconcile references to retired skills. Keep the Operations maintenance reference unchanged.

**Current State:** [Canonical source change a544998](https://github.com/chingfhen/agent-core/commit/a544998c164dbfa4a50589b5a807cfed42a074c1) includes archived originals, selected manifest reduction (27 to 24 skills), Session Handoff, removal of Sync's Next Prompt reference, and dependent skill/docs reconciliation. Separate Pi/Devin commit-agent definitions remain untouched. Source delivery and actual harness adoption are distinct; no installed-copy removal or fresh-session trial in this change.

**Next Action:** First of the four approved skill-improvement workstreams (2026-12-12). Inspect the current sync engine, ownership state schema, manifests, named migration paths and existing tests. Develop the approved automatic reconciliation design into a small implementation plan; no need to reopen the approved policy. Confirm material unresolved choices and actual delivery scope before code changes. After source delivery, separately validate selected-harness adoption and Session Handoff with Sync and independently.

**Blockers:** Installed state and actual invocation behavior are unverified. Normal manifest deselection does not uninstall previously published copies.

## Approved safe skill retirement direction — 2026-12-12

- `personal-skills.toml` expresses the desired shared-skill set. Normal `agent-core sync` (including `--harness opencode`) installs/updates selected skills and removes deselected native skill copies only when the existing per-harness ownership record establishes the exact destination and its current fingerprint matches. Derive candidates from ownership records, not a growing list of retired names or a filesystem-wide scan.
- Preserve modified, unowned, ambiguous or unsafe destinations; report meaningful warnings with exact paths for known conflicts. Do not delete unrelated resources or affect other harnesses, project-local skills, agents, prompts or settings. Previously untracked installs cannot be automatically retired. Keep existing named migration safety behavior unless an explicitly considered change is warranted.
- Reuse current preflight, fingerprint, ownership and rollback mechanisms; no separate prune command or registry. Recheck candidates at mutation boundaries, reject unsafe paths/types, and update ownership atomically with publication/removal. Decide missing-owned-copy metadata handling and interaction with existing migration logic during design. Preserve fail-closed behavior for malformed ownership.
- Show actual removed skill names and preserved conflicting copies in normal sync output; distinguish planned removals from successful ones. Keep ordinary receipts concise; no required per-file output for unchanged resources.
- Verify with isolated fixtures: selected update/install; unchanged owned deselection; modified/unowned preservation; missing and unsafe paths; harness isolation; rollback on failure; repeat sync/idempotence; reselecting a retired skill; existing named migration regression. Reuse tests and maintain Python 3.10 standard-library-only runtime. Update the distribution contract, steward guidance and operating manual alongside any eventual implementation.

## Permission boundary

The human approved canonical source implementation directly on main on 2026-12-12. No permission for consumer migration, local harness installation or cleanup, worker launch, or unrelated Git workflow/System Operations redesign. On 2026-12-12 the human also approved the automatic safe-retirement policy and pursuing this workstream, and authorized this task/index sync to main. This pass is task maintenance only; exact implementation and live cleanup/adoption are not performed or authorized by this sync. Existing scoped repository and workplace gates prevail.

## Resume context

- [Steward guidance](../../../AGENTS.md) and [Skill Design Guide](../../../docs/skill-design-guide.md)
- [Personal manifest](../../../personal-skills.toml), [Skills catalogue](../../../docs/skills-catalog.md), [Session Handoff](../../../skills/session-handoff/SKILL.md)
- [Distribution contract](../../../docs/consumer-repo-enrollment.md) — current ownership and non-pruning behavior, to be revised only with implementation.
- [Sync engine](../../../agent_core/sync.py), [manifest](../../../agent_core/manifest.py), [sync tests](../../../tests/test_agent_core.py), [Agent Builder migration tests](../../../tests/test_agent_builder_retirement.py) and [Python migration tests](../../../tests/test_python_skill_retirement.py) — inspect existing reconciliation and rollback before design.
- Archived originals and Next Prompt reference are linked in the Skills catalogue.
- [Trustworthy Git delivery](../agent-observability/2026-12-03--trustworthy-git-and-continuation.md) and [System Operations refinement](../system-operations/2026-12-10--capability-oriented-system-operations.md) remain separate initiatives.

**Resume cue:** Resume safe automatic skill retirement in Agent Core. Read this task and develop the approved policy into an implementation plan; preserve modified/unowned resources and show removals.
