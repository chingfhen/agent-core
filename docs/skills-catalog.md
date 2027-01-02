---
title: Skills Catalogue
description: Human- and agent-readable map of Agent Core skills, invocation cues, and personal installation status.
updated: 2027-01-02
---

# Skills Catalogue

**Find by job, not by similar-sounding names.** For skill-writing and cleanup decisions, see [Skill Design Guide](skill-design-guide.md).

`personal-skills.toml` is the authoritative list of skills published by `agent-core sync`. This catalogue is informational: being listed here **does not** install a skill. A removed shared-skill manifest entry retires unchanged fingerprint-owned native copies on the next successful sync of the selected harness; modified, unsafe and unmanaged copies are preserved.

Canonical skills permit model discovery. Request-only workflows activate on an
explicit human request or deliberate attachment; availability and loading do
not authorize unrelated effects.

All maintained skills should prefer [selectable questions](skill-design-guide.md#human-interaction-selectable-questions) for meaningful human decisions inside their own ownership, without adding approval gates or mandatory skill loads.

## Selected — in `personal-skills.toml`

| Skill | Reach for it when… | Boundary |
| --- | --- | --- |
| [agent-builder-retrieve](../skills/agent-builder-retrieve/SKILL.md) | Find prior context or reusable methods; resume work or discussions. | Selective reads and next-action preflight. No execution bookkeeping. |
| [agent-builder-sync](../skills/agent-builder-sync/SKILL.md) | Human-requested context and capability maintenance. | Routine checkpoints, bundled scoped Git delivery verifier, selective specialists, scoped standing withdrawal and necessary authorized Python maintenance. |
| [system-operations](../skills/system-operations/SKILL.md) | Investigate or operate a system, test an endpoint, obtain a runnable operational command, or show the current operational model. | Required relevant model/authority retrieval; direct authorized execution or paced human-assisted execution; no automatic context writes. Agent Builder owns explicit Operations sync. |
| [session-handoff](../skills/session-handoff/SKILL.md) | Request a handoff or next-agent prompt. | Read-only human next steps and copy-ready assignment. If also saving, brief from the actual result. |
| [intent-and-success](../skills/intent-and-success/SKILL.md) | "Help me refine this idea/intent", "let’s define success", or challenge an incomplete goal together. | Request-led intent discovery, preference formation and observable success definition; no automatic persistence, implementation or verification. |
| [technical-design](../skills/technical-design/SKILL.md) | Explore and compare technical directions, or develop a chosen design. | Request-led; Explore (default) and Develop (also “deepen”) selectively load their references. No automatic deep dive, reopening approved work, or execution. |
| [delivery-contract](../skills/delivery-contract/SKILL.md) | Deliver/verify an outcome covered by an existing contract, or explicitly request contract creation or revision. | Delivery (default) invokes the applicable verifier and presents its generated receipt; [Create](../skills/delivery-contract/references/create.md) only on explicit request. No new grant, duplicate routine check or contract framework. [Design](delivery-contract-design.md). |
| [fastapi-practices](../skills/fastapi-practices/SKILL.md) | Implement or review actual FastAPI routes, Pydantic models, dependencies, and endpoint contracts. | Version-matched framework patterns; no framework upgrade, automatic dependency changes, or blanket refactor. |
| [mcp-tool-development](../skills/mcp-tool-development/SKILL.md) | Build or review agent-facing MCP tools and host integration. | Tool usability, typed contracts, consent, failure behavior and actual host evidence; no implied deployment or registration. |
| [react-nextjs-practices](../skills/react-nextjs-practices/SKILL.md) | Write or review React/Next.js code with relevant data, state, rendering and bundle considerations. | Focused rules, not the full performance checklist; preserves project cache/security decisions. |
| [frontend-design](../skills/frontend-design/SKILL.md) | Design a concrete screen or flow with deliberate visual hierarchy and product-specific aesthetics. | Create design direction; not a required redesign for ordinary code maintenance. |
| [web-interface-review](../skills/web-interface-review/SKILL.md) | Audit a named interface or substantial interaction for accessibility, responsive behavior and honest states. | Evidence-based UI review; distinct from visual design, React implementation and general code review. |
| [security-hardening](../skills/security-hardening/SKILL.md) | Implement or review sensitive trust boundaries, authorization, private data, uploads or agent mutations. | Scoped threat model and testable controls; no unauthorized security/configuration changes or blanket audit. |
| [code-review-quality](../skills/code-review-quality/SKILL.md) | Review a code diff or PR for material bugs and change quality, especially before review or merge. | Risk-focused findings; no automatic edits, independent-review claims, or merge authority. |
| [ambitious-execution](../skills/ambitious-execution/SKILL.md) | Explicitly request “Apply Ambitious Execution” or deliberately attach it to a substantial engineering goal, draft or existing task. | Planner chooses lead, worthwhile exact-route assignments or direct execution, fallback and early proof. No automatic pass during design or implementation. [Design](ambitious-execution-design.md). |
| [git-workflow](../skills/git-workflow/SKILL.md) | Context-sensitive Git stewardship: refresh, branch decisions, code delivery, review and recovery. | Routine Git in the root; selective branch/reconciliation/provider references; early selectable choices, task-linked route checkpoint and bundled delivery verifier. No new worktrees or implied publication/merge authority. |
| [human-learning](../skills/human-learning/SKILL.md) | Learn a concept, understand a mechanism, debrief a change, invite ongoing teaching, or explicitly request Socratic tutoring. | Learn (default), Quick for limited time, Foundations for substantial difficulty, [Socratic](../skills/human-learning/references/socratic-mode.md) for explicit opt-in guided mastery. Announces selected and available modes at activation; no compulsory assessment outside Socratic or automatic persistence. |
| [learning-notebook](../skills/learning-notebook/SKILL.md) | Create, find, open, or extend a guided learning notebook. | Owns notebook routing and discovery; uses human-learning and Agent Builder's Python contract for teaching and the shared personal environment. |
| [resolve-human-blockers](../skills/resolve-human-blockers/SKILL.md) | The agent cannot progress without access, authentication, approval, or a human decision. | Give the human a precise action and resume; not general preflight. |
| [human-understanding](../skills/human-understanding/SKILL.md) | Re-explain an unclear answer or make the agent's communication easier to understand, follow and use. | Bare invocation repairs the preceding substantive answer when applicable and sets a session preference; targeted requests stay local; no file edits or persistent preference implied. |
| [reasoned-advocacy](../skills/reasoned-advocacy/SKILL.md) | Build or challenge a defensible position, evaluate counterarguments, or prepare for stakeholder questions. | Quick or Deep; reasoning and spoken defense, not implementation planning or automatic persistence. |
| [blind-comparison](../skills/blind-comparison/SKILL.md) | Request an independent, anonymized comparison or ranking of alternatives. | Delegates to a reviewer; reports actionable findings and material limitations and may propose changes without silently implementing them. |
| [grilling](../skills/grilling/SKILL.md) | Proactively enrich collaborative exploration, design and planning with high-value selectable questions; also "grill my plan". | Selective, adaptive questioning; native choice tools when suitable; no grilling during authorized autonomous execution or new approval gates. |
| [yagni](../skills/yagni/SKILL.md) | Proactively assess suspected overengineering in technical solutions, execution plans or implementations; explicit YAGNI/simplification requests. | Contribute materially simpler alternatives, choose autonomously within delegated scope, preserve settled decisions and make selected alternatives visible. No extra approval gate. |
| [humanize-spoken-output](../skills/humanize-spoken-output/SKILL.md) | Rewrite spoken scripts, narration, and interview answers naturally. | Content editing, not technical teaching. |

## Retained — not selected in `personal-skills.toml`

| Skill | Reach for it when… | Note |
| --- | --- | --- |
| [document-text-extraction](../skills/document-text-extraction/SKILL.md) | Explicitly extract a named PDF/image locally. | Temporary extraction only; independent of KB and `evidence-authoring`. |
| [repo-audit](../skills/repo-audit/SKILL.md) | Request a dedicated whole-repository risk/bloat audit. | Specialized full-repo report, not routine code review. |
| [ml-architecture-review](../skills/ml-architecture-review/SKILL.md) | Explicitly request focused ML architecture decision analysis. | Specialized investigation; separate from general technical options comparison. |

## Superseded — retained source for comparison and rollback, not selected

`git-stewardship` was consolidated into [Git Workflow](../skills/git-workflow/SKILL.md) on 2027-01-02. Its useful behavior is now the root's default; the previous package is archived and unchanged owned copies retire on normal harness sync.

The authoring-only `delivery-contract-design` was replaced on 2027-01-02 by [Delivery Contract](../skills/delivery-contract/SKILL.md), with delivery as the default and the authoring procedure in the explicit Create reference. The [previous source](../archive/skills/2027-01-02--delivery-contract-design/SKILL.md) is historical; normal selected-harness sync retires unchanged owned native copies.

`adaptive-delegation` and `resource-aware-execution` were replaced on 2026-12-22 by [Ambitious Execution](../skills/ambitious-execution/SKILL.md). The predecessor packages are archived ([Adaptive Delegation](../archive/skills/2026-12-22--adaptive-delegation/SKILL.md), [Resource-Aware Execution](../archive/skills/2026-12-22--resource-aware-execution/SKILL.md)); their IDs are historical. Ordinary executor judgment and parent verification still apply. Installed retirement and Mobile adoption are separate from source cutover.

The former [`agent-builder` skill](../archive/skills/2026-12-12--agent-builder/SKILL.md) and the earlier `manage-project-tasks`, `maintain-project-docs`, `maintain-knowledge-base`, `improve-agent-workflows`, `project-scripts`, `run-and-manage-python`, and `workspace-setup` are replaced by Agent Builder Sync. Use current Retrieve/Sync names and capabilities; retired names are historical references, not invocation aliases. Their source remains recoverable in the repository; do not install or invoke them alongside the replacement. Selected-harness sync retires exact fingerprint-owned installed predecessors; existing workspace resources are not migrated automatically.

## Archived — not active

Historical sources live in `archive/skills/`, named by retirement date:

- Replaced on 2026-12-21: [git-branch-to-review](../archive/skills/2026-12-21--git-branch-to-review/SKILL.md) → Git Workflow and Git Stewardship. Consolidated on 2027-01-02: [git-stewardship](../archive/skills/2027-01-02--git-stewardship/SKILL.md) → `git-workflow`. Previous IDs are historical, not invocation aliases; installed retirement occurs through normal selected-harness sync.

- Replaced on 2026-12-13: [delegate-implementation](../archive/skills/2026-12-13--delegate-implementation/SKILL.md) → `adaptive-delegation` (since superseded by Ambitious Execution). The mandatory planning contract was retired.

- Replaced on 2026-12-12: [action-clarity](../archive/skills/2026-12-12__action-clarity-SKILL.md) and [Agent Builder Next prompt](../archive/skills/2026-12-12__agent-builder-sync-next-prompt.md) → [session-handoff](../skills/session-handoff/SKILL.md). One read-only end-of-session skill, with a human-facing briefing and copy-ready agent prompt by default.
- Retired on 2026-12-12: [review-before-approval](../archive/skills/2026-12-12__review-before-approval-SKILL.md), [commit-changes](../archive/skills/2026-12-12__commit-changes-SKILL.md) and [create-markdown-diagrams](../archive/skills/2026-12-12__create-markdown-diagrams-SKILL.md). Ordinary approval judgment, safe Git execution and useful diagramming remain available without dedicated skills. The next selected-harness sync retires unchanged owned native copies.

- Replaced on 2026-12-06: [ease-into-work](../archive/skills/2026-12-06__ease-into-work-SKILL.md) → `action-clarity` (now superseded by `session-handoff`). Decision-ready status and action ownership at any point, not motivational re-entry. Ordinary sync retires the unchanged owned native copy.

- Retired on 2026-12-05: [code-design](../archive/skills/2026-12-05__code-design-SKILL.md) and its [review scenarios](../archive/skills/2026-12-05__code-design-SCENARIOS.md). Routine structure belongs to the implementing agent; requested consequential design belongs to `technical-design`. No separate replacement skill; unchanged owned native copies retire on selected-harness sync.
- Replaced on 2026-12-05: [tech-design-options](../archive/skills/2026-12-05__tech-design-options-SKILL.md) → `technical-design` (Explore and Develop). The old name remains an Explore cue; ordinary selected-harness sync retires unchanged owned native copies.

- Replaced on 2026-12-01: [learning](../archive/skills/2026-12-01__learning-SKILL.md) → `human-learning`; [improve-readability](../archive/skills/2026-12-01__improve-readability-SKILL.md) → `human-understanding`. Unchanged owned native predecessors retire on ordinary selected-harness sync.

- Superseded by KB: `evidence-authoring`.
- Covered by Agent Builder's tasks reference and ordinary decision work: `execution-readiness`, `execution-topology`.
- Replaced by `tech-design-options` on 2026-11-11 (now `technical-design`): [planning](../archive/skills/2026-11-11__planning-SKILL.md) (the replacement has a narrower job).
- Replaced by `code-design` on 2026-11-11 (itself retired 2026-12-05): [engineering](../archive/skills/2026-11-11__engineering-SKILL.md) (ordinary execution remains with the main agent; the replacement has a narrower job).
- Covered by `yagni`: `yagni-review`.
- Earlier technical teaching line, now consolidated into `human-learning` (via `learning`): `quick-orientation`, `human-technical-orientation`, `technical-coach`, `debrief` (via `explain-tech`).
- Replaced by `learning` on 2026-10-21: `explain-tech`, `learning-markdown` ([archived explain-tech](../archive/skills/2026-10-21__explain-tech-SKILL.md), [archived learning-markdown](../archive/skills/2026-10-21__learning-markdown-SKILL.md)).
- Converted into [Skill Design Guide](skill-design-guide.md): `skill-refinement-reference`.

## Replaced writing prompt

[human-understanding](../skills/human-understanding/SKILL.md) succeeds `improve-readability`, which replaced `prompts/anti-mannered-prose.md`.
It retains reader-centered communication and meaning preservation, explicitly avoids mannered prose, and repairs unclear answers without becoming a dedicated editing workflow. The original
prompt is retained in [archive](../archive/prompts/2026-10-19__anti-mannered-prose.md),
not maintained as a second active instruction. `human-learning` remains an independent specialist skill, not a dependency. Diagramming is ordinary agent work.

## Specialist engineering skills — why these seven were selected

On 2026-11-18, the user reviewed 15 recommended Claude/developer skills and research on both skill effectiveness and skill-induced regressions. The aim was to fill Agent Core's **engineering-execution blind spots** for TripVerge (FastAPI, Next.js/React, MCP, private data and cross-client approval), not grow the catalogue for its own sake. The user approved seven focused specialists in this selected section; API/interface design was initially incorporated into `code-design`; since its retirement, consequential design is handled by `technical-design` and ordinary implementation by the agent and relevant specialists.

The seven have distinct jobs: framework-specific backend patterns, MCP tool construction, React/Next.js practices, visual frontend design, UI/accessibility review, security boundaries, and diff/PR code quality. They are deliberately bounded: no fixed MCP evaluation quota, automatic redesign, all-70-React-rules checklist, exhaustive security audit, generic review ceremony, or new permission to deploy/commit. The upstream reference for each is in its skill file.

**Not adopted in this pass:** browser-testing specialization, standalone generic systematic debugging, test-driven development, verification-before-completion, Vercel deployment, standalone code simplification, CI/CD automation, and performance optimization. These remain usable upstream references or later candidates; a separate [Agent-Led Verification design task](../tasks/2026-11/verification-design/2026-11-11__evaluate-agent-led-verification.md) is still unresolved. The user explicitly deferred auto-invocation tuning and skill A/B experiments.

**Evidence limit:** [SkillsBench](https://arxiv.org/abs/2602.12670), [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) (including its October 2026 revision), and [Agent Skills Can Be Harmful](https://arxiv.org/abs/2608.11888) show benefits vary and overly prescriptive skills may worsen results. The `fastapi-patterns` benchmark result motivated scrutiny of version-matched FastAPI guidance, **not a measured improvement by our adapted `fastapi-practices` skill**. No TripVerge runtime, fresh-session routing, local harness installation, or skill-effectiveness tests were performed. For future admissions and refinements, use the [Skill Design Guide's evidence criteria](skill-design-guide.md#evidence-led-selection-of-specialist-engineering-skills). Manifest selection alone is not local installation.

## Before making another skill

Check this catalogue, identify the nearest active skill, and decide whether the missing behavior is a **mode or edit** rather than a new job. See [Skill Design Guide](skill-design-guide.md). Never infer installation from directory presence.
