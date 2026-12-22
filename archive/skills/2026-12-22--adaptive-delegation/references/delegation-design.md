# Delegation design — optional guidance for complex execution

Use only when actual execution presents difficult worker boundaries, coordination, resource or model-selection trade-offs. The root skill is sufficient for ordinary work.

## Choose boundaries that reduce coordination

| Work shape | Useful approach |
| --- | --- |
| Independent component against a settled contract | One implementation worker; parent integrates. |
| Multiple genuinely independent components | Parallel workers only where each contribution is worthwhile and isolation is safe. |
| Context-heavy exploration or distinct bug hypothesis | Bounded investigation with concise evidence and actionable findings. |
| Consequential change with a useful independent oracle | Worker implements tests or checks behavior without redoing the parent's implementation. |
| Shared authorization, schema or transactional invariant | Parent retains the invariant; delegate only separable supporting work. |
| Ordered, tightly coupled changes | Direct or sequential work; concurrency may multiply stale-state errors. |

Use a parent/worker pattern. Divide by independently useful deliverables and stable interfaces, not artificial development roles or file counts. Parallelism is optional; a sequential worker may provide context isolation or specialization. Prefer an inspectable result over lengthy worker conversation. Avoid workers whose main job is to coordinate other workers.

## Allocate resources and hand off

Compare the useful contribution against direct execution, including context duplication and parent verification. A cheaper model can lose its advantage through retries or excessive context; use a suitable model/effort when the harness actually exposes selection. Reuse a useful existing worker/session when supported rather than spawning duplicates, and conclude the assignment when the result is sufficient. Honor actual budgets and avoid unapproved resource changes. Unknown usage is not proof of savings.

A focused brief should contain what the worker needs: objective, relevant accepted contract/source pointers, permitted read/write scope, expected artifact or findings, useful verification and when to return a blocker. No compulsory template. Ask for concrete evidence (changed files/diff, checks or relevant observations), not a large transcript. The parent resolves interface conflicts, inspects artifacts and verifies integration. Never allow simultaneous competing writers; separate conversations alone do not prove separate workspaces.

## Harness-specific boundaries

[OpenCode agents](https://opencode.ai/docs/agents), [Codex subagents](https://developers.openai.com/codex/subagents), and [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) describe their own native mechanisms. Check the actual installed harness rather than importing another harness's model identifiers, effort controls, cost assumptions, write isolation or permission semantics. Do not configure or install anything merely to enable delegation. Native limits, higher-priority instructions and existing authority prevail.

## Research basis

- [Google Research: scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) — benchmark gains depend on parallelizable work; sequential coordination and tool density can impose substantial costs.
- [Anthropic: multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) and [when to use multi-agent systems](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) — context separation, parallelism, specialization, bounded work and resource costs.
- [OpenAI: multi-agent guidance](https://developers.openai.com/api/docs/guides/responses-multi-agent) — extra token use and limitations of ordered tasks and shared mutable state.

These are research-informed heuristics, not demonstrated performance or quota savings in Agent Core. See the [research record](https://github.com/chingfhen/knowledge-base/blob/main/knowledge-base/records/2026-12/agent-workflows/2026-12-13--adaptive-delegation-research.md) for source qualifications and practical implications. Routine execution does not require new research.
