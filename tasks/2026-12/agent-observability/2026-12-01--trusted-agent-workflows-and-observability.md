# Task: Trusted agent workflows and human-visible skill use

**File:** tasks/2026-12/agent-observability/2026-12-01--trusted-agent-workflows-and-observability.md
**Created:** 2026-12-01
**Last Updated:** 2026-12-03
**Priority:** Later (historical)
**Status:** Closed — source rollout completed; remaining work separated

**Goal:** Give the human confidence and a sense of connection while working through increasingly silent coding harnesses without increasing supervision or distracting agents from their intended work.

**Outcome:** The human approved the minimal embedded observability design on 2026-12-03, then approved source implementation and requested task closure. The [Skill Design Guide](../../../docs/skill-design-guide.md#observability-is-part-of-the-deliverable) is the canonical design. Implemented on main in [f500505](https://github.com/chingfhen/agent-core/commit/f5005055d3f01ffd2e4a994ba8652ce0a5e0b842): 29 maintained skill roots (26 selected and 3 retained) have the single universal acknowledgement instruction; Agent Builder defines compact resource/action receipts and five supporting references reconcile reporting. Existing substantive decision, verification and exception reporting remain; Blind Comparison's prohibition on preparation receipts was clarified to avoid conflict with load acknowledgements. Other skill outputs are reused. Seven superseded skill sources, manifests, global guidance and harness configurations were unchanged.

**Verification:** Source-level Git comparison established 34 changed paths: 29 skill roots and five Agent Builder references. Twenty-seven roots have only a two-line insertion; Agent Builder and Blind Comparison have one additional targeted reporting-line replacement. No new code, dependencies, counters or telemetry. Canonical main updated successfully. No native harness installation/sync or fresh-session trials were performed; timely visible feedback and absence of quality regressions are not yet demonstrated.

**Closure and residual work:** Closed at human request for the completed source rollout. The original combined initiative also contained independently continuable work, retained as [behavioral validation](2026-12-03--validate-minimal-skill-observability.md) and [trustworthy Git and continuation](2026-12-03--trustworthy-git-and-continuation.md). Neither is claimed complete. No further implementation is authorized by this closure.

## Historical motivation

- In OpenCode/Sprite, a main-only fetch configuration prevented discovery of a feature branch; the agent asked the human to fetch it.
- A handoff to an unmerged infrastructure PR required the human to remember its identifier.
- Silent coding harnesses obscure actual skill and supporting-reference loading. The human wants a brief acknowledgement at the earliest supported opportunity and only predefined compact outcome receipts where useful. No extra work for reporting, prescribed presentation, special failed-load policy or new infrastructure.

The approved observability convention is independent of the deferred Git initiative. Refer to the follow-up tasks for remaining actions and original infrastructure context.
