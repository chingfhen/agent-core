# Task: Reduce Agent Builder maintenance burden through executable capabilities

**File:** `tasks/2026-12/agent-builder/2026-12-10--capability-oriented-agent-builder.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-10
**Priority:** Next
**Status:** Active

**Goal:** Improve a frequently used skill's reliability and autonomy by reducing repeated maintenance work where deterministic tooling or better resource access can provide more value than instructions.

**Deliverables:** A focused assessment of observed pain points, candidate small utilities or guidance changes, a recommendation with total maintenance cost, and representative verification criteria.

**Success Bar:** The agent maintains correct durable state with less redundant context retrieval, reasoning and human intervention, while preserving resource ownership, portable workflows, explicit maintenance timing, permissions and meaningful verification.

**Chosen Direction:** Human wants deeper review of Agent Builder. Automation of deterministic checks is a candidate, not a commitment to build tooling.

**Current State:** Agent Builder recently consolidated seven workflows and uses selective references. The static review rated small capability improvements 7.5/10. Existing Sprite hardening, branch context discovery and trustworthy Git delivery tasks own overlapping but distinct problems.

**Next Action:** Read relevant Agent Builder root/modules and existing related tasks; gather concrete examples of repeated maintenance friction. Identify deterministic operations with real benefit (e.g. scoped link/index consistency checks) versus judgment-heavy reconciliation. Compare ordinary model execution, better routing, existing scripts and small utilities before proposing any changes.

**Blockers:** None for read-only design discussion. Any implementation depends on the relevant approved scope and verified capabilities.

## Considerations for the fresh session

- Preserve one authority per claim, explicit task/KB/docs permissions, owner boundaries, local/remote identity, confidentiality, existing layouts and cross-harness portability.
- Prefer read-only validation and narrowly scoped deterministic helpers when they remove repeat work. Do not automate semantic judgments, blindly regenerate guidance, create a mandatory CLI, registry or background service, or introduce broad dependencies.
- Coordinate with adaptive delegation for task-contract changes, System Operations for operational helpers, and existing context discovery/Git tracks for branch continuity. Avoid duplicate implementation and do not reopen completed Sprite provisioning.
- Assess whether a utility actually reduces end-to-end time, context, errors or human supervision using representative maintenance actions. Separate proposed behavior from actual installation and verification.

## Permission boundary

The human authorized this task record and index update on 2026-12-10 for future human-started work. This is a design/investigation brief, not permission to edit production skills, publish other changes, launch workers, install tools, modify consumer projects or harness configuration, spend money, or perform external/live operations. Preserve all narrower repository and workplace rules. Obtain explicit approval for the actual implementation scope where required; do not reopen settled decisions unnecessarily.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md) and [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), then relevant sources below at the current revision. Load Agent Builder and its tasks reference for authorized task execution/maintenance. Use Technical Design when the human requests substantive design exploration; the task's next action is investigation and recommendation, not implementation.

- [Agent Builder](../../../skills/agent-builder/SKILL.md)
- [Task maintenance](../../../skills/agent-builder/references/tasks.md)
- [Cross-branch context](../../../tasks/2026-12/agent-builder/2026-12-09--discover-project-context-across-branches.md)
- [Sprite residual Agent Builder work](../../../tasks/2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md)
- [Trustworthy Git delivery](../../../tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md)

**Resume cue:** Resume "Reduce Agent Builder maintenance burden through executable capabilities" in Agent Core and discuss the proposed improvements with me.
