# Task: Trusted agent workflows and human-visible skill use

**File:** tasks/2026-12/agent-observability/2026-12-01--trusted-agent-workflows-and-observability.md
**Created:** 2026-12-01
**Last Updated:** 2026-12-03
**Priority:** Later
**Status:** On Hold

**Goal:** Give the human confidence and a sense of connection while working through increasingly silent coding harnesses. Agents own ordinary Git/continuation mechanics and communicate enough actual workflow activity for the human to understand and supervise work without remembering branches, PR numbers or internal procedures.

**Current State:** On 2026-12-03 the human approved the minimal embedded skill-observability design and requested docs/task synchronization only. The [Skill Design Guide](../../../docs/skill-design-guide.md#observability-is-part-of-the-deliverable) is the canonical accepted design; production rollout and behavioral validation are outstanding and not authorized. Trustworthy Git/continuation design remains deferred pending workspace readiness; its earlier evidence and goals below remain relevant. No production skill edits or harness changes performed.

**Next Action:** On explicit human authorization, review current skills against the accepted convention, make the smallest applicable edits across the canonical catalogue, and validate representative fresh-session behavior proportionately. Do not reopen the accepted design absent contrary evidence. Separately resume Git/continuation investigation when workspace readiness and human intent permit.

**Success Bar:** For skill observability (accepted): the human receives truthful, brief skill/reference acknowledgements at the earliest supported opportunity, grouped where practical and including later reference reads. Only predefined skill-specific completed operations receive extra receipts, using readily available counts if any. No prescribed formatting, additional reads, counting passes, tracking or reporting-only checks; intended skill behavior, quality and substantive verification remain intact. Test visible behavior in representative harnesses rather than treating static edits or load acknowledgements as proof of compliance. For Git/continuation (provisional): a fresh agent resolves the correct task, repository, checkout, branch, PR and next permitted action from a natural request without requiring human-supplied identifiers; preserve permission boundaries and expose material ambiguity.

## Motivating examples and evidence

- In the OpenCode/Sprite initiative, the human asked to continue Agent Core work on a feature branch. The agent reported that the local clone fetched only main and asked the human to run a fetch despite prior Git/gh setup. Actual runtime cause has not yet been diagnosed; infrastructure readiness owns that investigation.
- During infrastructure handoff the agent saved context to an unmerged PR #4 and told the human to resume using its identifier. The human objected: they may not even know that a PR or branch exists, especially when using OpenCode Mobile. A handoff pointer is helpful for audit, not a required human memory burden. Agent should discover pending work, including authorized relevant remote branches/PRs, reconcile task/host state, and surface material ambiguity rather than guess or silently duplicate work.
- Coding harnesses are increasingly silent from the human's perspective. Even if internal tool logs exist, the human wants explicit visible feedback at the point a skill is read and supporting reference files are read. A final summary alone is not necessarily enough. This is a broad cross-skill human-agent interaction need, not only Git status visibility or one OpenCode bug.

## Remaining scope

- **Trustworthy Git and continuation:** discover active/pending work, confirm actual checkout/ref/remote and approval, fetch relevant refs, preserve local/other-writer work, distinguish unpublished/published/merged state and keep continuation discoverable across sessions. Make material state and choices visible; routine mechanics are agent-owned. Preserve approval gates for branch creation, publishing, integration and destructive operations as applicable. Do not require human-supplied PR/branch identifiers when discoverable.
- **Skill observability (design settled, rollout pending):** embed the minimal universal acknowledgement in each canonical skill; authors specify meaningful completion receipts only where useful, integrating existing reporting instructions. Follow the [accepted guide convention](../../../docs/skill-design-guide.md#observability-is-part-of-the-deliverable). Keep style flexible and the work on the executor negligible. No global AGENTS.md dependency, new skill, harness instrumentation or special failed-load reporting. Validate representative simple, reference-heavy and mutation workflows, including multiple skills and later references, against actual visible behavior and preservation of intended work. Do not add reporting overhead to gather metrics.
- **Git helper ideas retained in infrastructure:** read-only repository status/fetch reporting, conservative explicitly requested fast-forward updates, preserve dirty/diverged/feature-branch checkouts, no blind pulls/switch/reset/stash, concurrent writer awareness, concise verified context receipt. Coordinate contracts with infrastructure implementation rather than creating competing helpers. The user wants trustworthy agent operation, not to become a Git operator.

## Re-entry and permissions

The observability design is accepted independently of workspace readiness; resume its implementation only on explicit human authorization. The Git/continuation investigation remains deferred until workspace readiness is established and the human asks to resume it; investigate the current Agent Builder/Git workflow and infrastructure state before proposing changes. Existing steward gates remain. The 2026-12-03 request authorizes only docs/task/index maintenance, not production skill edits, harness installation/configuration, global guidance changes, Git workflow implementation or workers.

## Related context

- [Original Sprite and Agent Builder initiative](../../2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md) — historical goals and cross-harness ownership; reconcile actual progress with infrastructure.
- [Agent Workspace Infra readiness handoff (PR #4)](https://github.com/chingfhen/agent-workspace-infra/pull/4) — current infrastructure work and startup issue; at capture, unmerged. Discover actual current PR/task state at resume, do not require human to remember this locator.
- [Deferred infrastructure Git workflows](https://github.com/chingfhen/agent-workspace-infra/blob/20261129-workspace-checkpoint/tasks/2026-12/terra/2026-12-01--trusted-git-workflows.md) — design candidates, not implementation authority; locate current canonical copy if branch merged or deleted.
- [Agent Builder](../../../skills/agent-builder/SKILL.md), [Tasks reference](../../../skills/agent-builder/references/tasks.md), [Git workflow](../../../skills/git-branch-to-review/SKILL.md), [Skill Design Guide](../../../docs/skill-design-guide.md) — read current versions before consequential design changes.
