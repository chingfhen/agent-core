# Task: Trusted agent workflows and human-visible skill use

**File:** tasks/2026-12/agent-observability/2026-12-01--trusted-agent-workflows-and-observability.md
**Created:** 2026-12-01
**Last Updated:** 2026-12-01
**Priority:** Later
**Status:** On Hold

**Goal:** Give the human confidence and a sense of connection while working through increasingly silent coding harnesses. Agents own ordinary Git/continuation mechanics and communicate enough actual workflow activity for the human to understand and supervise work without remembering branches, PR numbers or internal procedures.

**Current State:** Human explicitly deferred the combined Agent Core design discussion until the general-purpose OpenCode/Sprite workspace is ready. Requirements below are human-stated needs; specific implementation is not yet selected or approved. No skill edits or harness changes performed.

**Success Bar (provisional):** A fresh agent can resolve the correct task, repository, checkout, branch, PR and next permitted action from a natural request such as “continue this project,” without requiring the human to know the identifiers. During relevant work the human receives concise, timely and truthful notices of which skills were actually read/invoked and which supporting reference files were read, including references loaded later. Human can tell what the agent is doing, what state it is operating on, and when intervention is needed. Preserve existing permission boundaries, minimize unnecessary narration and distinguish reading a skill from applying it or verifying behavior.

## Motivating examples and evidence

- In the OpenCode/Sprite initiative, the human asked to continue Agent Core work on a feature branch. The agent reported that the local clone fetched only main and asked the human to run a fetch despite prior Git/gh setup. Actual runtime cause has not yet been diagnosed; infrastructure readiness owns that investigation.
- During infrastructure handoff the agent saved context to an unmerged PR #4 and told the human to resume using its identifier. The human objected: they may not even know that a PR or branch exists, especially when using OpenCode Mobile. A handoff pointer is helpful for audit, not a required human memory burden. Agent should discover pending work, including authorized relevant remote branches/PRs, reconcile task/host state, and surface material ambiguity rather than guess or silently duplicate work.
- Coding harnesses are increasingly silent from the human's perspective. Even if internal tool logs exist, the human wants explicit visible feedback at the point a skill is read and supporting reference files are read. A final summary alone is not necessarily enough. This is a broad cross-skill human-agent interaction need, not only Git status visibility or one OpenCode bug.

## Scope to consider together

- **Trustworthy Git and continuation:** discover active/pending work, confirm actual checkout/ref/remote and approval, fetch relevant refs, preserve local/other-writer work, distinguish unpublished/published/merged state and keep continuation discoverable across sessions. Make material state and choices visible; routine mechanics are agent-owned. Preserve approval gates for branch creation, publishing, integration and destructive operations as applicable. Do not require human-supplied PR/branch identifiers when discoverable.
- **Skill observability:** report actual skill name and actual reference file names as they are loaded, preferably at the useful point in the conversation, including incremental reference reads. Distinguish merely available, actually read, selected/applied, failed/unavailable and verified outcomes when relevant; avoid claiming compliance just because a file was loaded. Keep notices brief and meaningful across long sessions; do not expose hidden reasoning, secrets or irrelevant raw tool logs.
- **Ownership/design candidates:** compare shared guidance, Skill Design Guide conventions, targeted updates to existing skills, and native harness hooks/telemetry where supported. Evaluate what can be reliably observed across ChatGPT, OpenCode and other relevant harnesses; avoid duplicating a mandatory reporting section in every skill if a simpler reliable mechanism exists. Do not assume a deterministic event stream is supported. Compare actual user-visible behavior rather than only source text.
- **Git helper ideas retained in infrastructure:** read-only repository status/fetch reporting, conservative explicitly requested fast-forward updates, preserve dirty/diverged/feature-branch checkouts, no blind pulls/switch/reset/stash, concurrent writer awareness, concise verified context receipt. Coordinate contracts with infrastructure implementation rather than creating competing helpers. The user wants trustworthy agent operation, not to become a Git operator.

## Re-entry and permissions

Resume only after the workspace readiness work is resolved and the human asks to tackle this combined initiative. Begin with define-success and tech-design-options as appropriate; review current Agent Builder, Git workflow, Skill Design Guide and representative harness behavior. Investigate gaps and propose proportionate cross-harness changes before implementation. No production skill changes, global guidance changes, branch/PR implementation, harness configuration or workers are authorized by this task capture. Existing Agent Core steward gates remain. Human explicitly authorized this task/index maintenance only.

## Related context

- [Original Sprite and Agent Builder initiative](../../2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md) — historical goals and cross-harness ownership; reconcile actual progress with infrastructure.
- [Agent Workspace Infra readiness handoff (PR #4)](https://github.com/chingfhen/agent-workspace-infra/pull/4) — current infrastructure work and startup issue; at capture, unmerged. Discover actual current PR/task state at resume, do not require human to remember this locator.
- [Deferred infrastructure Git workflows](https://github.com/chingfhen/agent-workspace-infra/blob/20261129-workspace-checkpoint/tasks/2026-12/terra/2026-12-01--trusted-git-workflows.md) — design candidates, not implementation authority; locate current canonical copy if branch merged or deleted.
- [Agent Builder](../../../skills/agent-builder/SKILL.md), [Tasks reference](../../../skills/agent-builder/references/tasks.md), [Git workflow](../../../skills/git-branch-to-review/SKILL.md), [Skill Design Guide](../../../docs/skill-design-guide.md) — read current versions before consequential design changes.
