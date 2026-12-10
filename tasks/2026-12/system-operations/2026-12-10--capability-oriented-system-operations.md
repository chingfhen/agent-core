# Task: Improve System Operations through reusable operational capabilities

**File:** `tasks/2026-12/system-operations/2026-12-10--capability-oriented-system-operations.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-10
**Priority:** Next
**Status:** Active

**Goal:** Make an already frequently used operational skill more effective by improving the agent's actual ability to discover execution environments and independently run authorized operations.

**Deliverables:** A practical review of real friction, prioritized capability improvements, ownership decisions and a bounded validation proposal.

**Success Bar:** On a representative operational request, agents use the right environment, known methods and existing grants, run authorized checks themselves where possible, and require fewer human interventions without increasing safety or maintenance burden.

**Chosen Direction:** Human wants deeper review of System Operations. Reusable capabilities are a promising proposal, not a settled architecture.

**Current State:** System Operations and Agent Builder Operations source were published in the existing pilot; runtime validation remains separate. Static review scored capability improvements 8/10. The existing skill already uses flexible evidence-driven investigation.

**Next Action:** Read the existing pilot and current skill/reference. Use actual operational friction or a fictional representative restricted-environment case to identify what knowledge, tooling, access or feedback is missing. Compare reusable scripts/probes, maintained operational records and ordinary agent execution before recommending changes.

**Blockers:** None for read-only design discussion. Any implementation depends on the relevant approved scope and verified capabilities.

## Considerations for the fresh session

- Consider execution-context discovery (shell, host, tool availability, network vantage point, identity/target) and reuse of recurring approved commands as small deterministic scripts when repetition warrants it. Prefer existing tools and maintained procedures; do not invent universal adapters or build infrastructure for hypothetical cases.
- Separate actual capability, current access and authorization. Keep permission scope/revocation, human-assisted copy-ready commands, confidentiality and explicit persistence unchanged unless separately approved.
- Compare improvement against the existing pilot's success criteria and observations, not a fresh reimplementation. Use authorized evidence; employer-specific topology, internal URLs, credentials, logs and policy must not enter personal Git. No live workplace tests or configuration changes without appropriate scope and permission.

## Permission boundary

The human authorized this task record and index update on 2026-12-10 for future human-started work. This is a design/investigation brief, not permission to edit production skills, publish other changes, launch workers, install tools, modify consumer projects or harness configuration, spend money, or perform external/live operations. Preserve all narrower repository and workplace rules. Obtain explicit approval for the actual implementation scope where required; do not reopen settled decisions unnecessarily.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md) and [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), then relevant sources below at the current revision. Load Agent Builder and its tasks reference for authorized task execution/maintenance. Use Technical Design when the human requests substantive design exploration; the task's next action is investigation and recommendation, not implementation.

- [System Operations](../../../skills/system-operations/SKILL.md)
- [Operations persistence](../../../skills/agent-builder/references/operations.md)
- [Existing introduction and pilot](../../../tasks/2026-12/system-operations/2026-12-05--introduce-system-operations.md)

**Resume cue:** Resume "Improve System Operations through reusable operational capabilities" in Agent Core and discuss the proposed improvements with me.
