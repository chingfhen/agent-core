# Task: Design trustworthy agent-managed Git delivery across harnesses

**File:** tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md
**Created:** 2026-12-03
**Last Updated:** 2026-12-21

## Current

**Status:** Closed — Completed

**Goal:** Make everyday Git stewardship and delivery predictable and trustworthy across OpenCode Mobile, CLI, Desktop, ChatGPT and other suitable harnesses. The human should not need to ask for a pull, discover the current branch, remind the agent to commit/push, mediate ordinary Git conflicts, or ask for proof of delivery. Agents own routine Git mechanics within authority, even when infrastructure sync was deferred or upstream changed. The user can inspect GitHub Mobile and switch agents without personally coordinating Git.

**Deliverables:** [Git Stewardship](../../../skills/git-stewardship/SKILL.md), [Git Workflow](../../../skills/git-workflow/SKILL.md), and the [framework](../../../docs/git-workflow-framework.md). The shared manifest selects both exact IDs.

**Current State:** Implemented and published on Agent Core `main` at [`ef368fd`](https://github.com/chingfhen/agent-core/commit/ef368fd4ca7159e1133005c776b16188841fc052). This Sprite's OpenCode has `@git-stewardship` and `@git-workflow`; the installed managed `git-branch-to-review` copy was retired. The two TripVerge guidance references were updated with an older-installation fallback and their approval gates preserved.

**Chosen Direction:** `git-stewardship` owns routine Git and straightforward permission gaps. `git-workflow` owns consequential delivery choices and managed review/integration. Both reuse native Git, existing host tools and explicit Agent Builder Sync.

**Success Bar:** Before meaningful work the human sees the actual repo/ref, freshness and material incoming changes; at delivery they see the verified destination, clickable result and any local residue or gaps. Agents handle safe mechanics, recover valid scope without repeated questions and repair missed behavior on request. No unauthorized write, publish, save or merge; ordinary direct work should not trigger a branch, task, PR or a second Git skill load just to proceed.

**Next Action:** None. Verify automatic selection and Mobile behavior in ordinary use if requested or if a concrete problem surfaces.

**Permission Boundary:** The human authorized implementation and closure, then explicitly approved the scoped main updates in Agent Core, TripVerge context and TripVerge app, plus installation in this Sprite's OpenCode. These were one-time actions. No standing grant, configuration change, other-harness installation or live PR/merge trial was authorized.

**Closure:** Scope delivered and checked on the requested Sprite. Maintainer suite: 218 collected, 213 passed, five skipped on this platform. OpenCode exact-ID loads succeeded for both installed packages, and the Agent Core, TripVerge context and nested app catalogs show both new IDs without the predecessor. Automatic selection, Mobile interaction and live PR/merge behavior were not tested.

## Resume context

- [Acceptance scenarios](../../../tests/git-workflow-scenarios.md) and [distribution contract](../../../docs/consumer-repo-enrollment.md) — use if investigating behavioral or adoption issues. A catalog result does not prove model selection.
- [Closed context continuity work](../agent-builder/2026-12-09--discover-project-context-across-branches.md) and [Infra startup verification](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-09--verify-startup-repository-sync.md) — background on independent context, not instructions to repeat migration.

## Rollout evidence

- [TripVerge context `7103f45`](https://github.com/chingfhen/tripverge-context/commit/7103f4563c5cbff9dd67f396c311fa1a1f22584d) and [TripVerge app `4968c0f`](https://github.com/chingfhen/tripverge/commit/4968c0fd2a4ec09392c33c5853804402dc3e00bd) reached their respective `main` refs before Agent Core's manifest cutover. Each changes only the existing skill reference.
- The installed Sprite wrapper refreshed the fixed Agent Core checkout to `ef368fd` and verified the OpenCode publication. Installed package bytes matched source; the old fingerprint-owned directory was removed and no other harness was synced.

## Design review evidence and rationale

- Agent Core was refreshed on `main` at `b00a78b`, two commits after checkpoint `87fceb9`; the framework and task were unchanged at that point. This OpenCode session reports v2.4.2, Git 2.53.0 and `gh` 2.79.0. The installed `git-branch-to-review` root matched canonical source. OpenCode V2 documents exact IDs, potential shadowing, conditional question UI, and model-driven discovery. That is not Mobile behavior or provider write evidence.
- The fixed `~/.agent-core` distribution checkout and the ordinary `~/workspace/agent-core` development checkout are separate clones, even when their remote and tip agree. The fixed checkout's `origin` fetch refspec covers only `main`, whereas the nested TripVerge app was configured for all branches. A feature branch missing from tracking refs can exist remotely. Reuse exact-ref inspection without changing config or rerunning Start.
- Read Infra source at [main `f47d14a`](https://github.com/chingfhen/agent-workspace-infra/tree/f47d14a1ce6d8891f1e8ad798b5f7f3e7e27bbbe) (`scripts/workspace.sh`, `scripts/repositories.py`, `scripts/agent-core-sync.sh`) and TripVerge context at [`7623ea8`](https://github.com/chingfhen/tripverge-context/blob/7623ea8e85c622c415cb21b548e359afba82573c/AGENTS.md); both tips were confirmed by native Git. TripVerge spells the old skill ID and requires an approved branch proposal and separate merge approval. Retaining the old ID was initially proposed for compatibility; the human chose `git-workflow` to match the expected direct invocation and broader job. Coordinate the rename while preserving those gates. Infra startup/refresh can defer; its helper cannot grant permission or guarantee a fresh agent. Native Git remote access worked; a `gh` binary did not establish API permissions, and the Sprite API gateway listed no GitHub connection. No live PR or Mobile trial was performed.
- YAGNI: a single larger skill would make review material compete with routine Git. A second skill that merely asks about missing permission would add the same friction in a different place. The pair earns its cost only with distinct triggers and routine work contained in Stewardship. Reuse a human's scoped Sync request instead of a new persistence mechanism or default task requirement. Keep the approved proactive, observable behavior and explicit invocations without new global instructions.
- Historical design: [before pairing](https://github.com/chingfhen/agent-core/blob/966ad88800342ab8fe99058f56c4d56dbffafce9/tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md) and [initial pair](https://github.com/chingfhen/agent-core/commit/87fceb9) preserve prior choices and the rejected one-skill/AGENTS.md-managed route. They are evidence, not current operating instructions.

## December 20 — local task edit followed by a GitHub-only writer

**Observed:** At `a5cbee6` the agent updated the [Workstream 6 brief](../agent-builder/2026-12-10--capability-oriented-agent-builder.md) and index locally, disclosed that they were unpublished and supplied a ChatGPT research prompt. GitHub still had the older tooling-only brief. ChatGPT completed the work and published the [developed brief](https://github.com/chingfhen/agent-core/commit/620ddd1) and [index](https://github.com/chingfhen/agent-core/commit/7a1458b). The same two dirty paths now obstructed a normal pull despite no local commit divergence. Disclosure alone left the human coordinating delivery and recovery.

**Resolution:** Compared both versions with their common base. The remote brief covered the local objectives and advanced the next action from research to independent review. Preserved the draft as a recovery patch, removed only that superseded diff and fast-forwarded to `7a1458b`. No Workstream 6 review or implementation performed.

**Observed failure → design requirement (now integrated in the framework):** When a requested edit feeds a remote reader, resolve delivery before handing off, including for task-only maintenance in a shared repo. Use a confirmed scoped route when authorized; otherwise ask the smallest publication question early. Verify the actual task and navigation at the intended remote ref and provide a clickable revision. If publication is unavailable or declined, make the prompt self-contained within transfer authority or identify the missing input and stop the dependent handoff. Never assume an attachment arrived, treat a local path as remote, or turn a bare handoff into a save or push.

**Recovery requirement (now integrated in the framework):** On return, compare actual local edits, base and fetched remote changes before updating. Preserve unique contributions from either side, including edits within a shared index; reconcile the authoritative task first and derive its entry from the resulting state. Preserve recovery material before removing superseded changes. If decisions conflict, ask only about the unresolved meaning. Recheck remote movement before publication. No automatic stash/reset, forced update, unrelated commits or automatic preference for the newer file.

## Supporting evidence

### December 13 stale checkout observation

Sprite migration agent reported clean Infra checkout `92e0e0c`, one commit behind GitHub `2ce6073`, inspected the newer commit remotely in Build mode and repeated its migration proposal rather than updating locally. The handoff was read-only and required proposal/approval; this does not prove a defect or pull requirement, and newer commit reportedly did not affect migration. Cause remains unverified (startup timing, protected skip, renewal plausible). ChatGPT uses direct GitHub API reads rather than local checkout; compare OpenCode instructions, permissions and skill activation before attributing differences to model ability. Prefer minimal changes grounded in representative behavior.

### Related evidence and historical inputs
- Main-only fetch caused an agent to miss a remote feature branch and ask the human to fetch; reconcile actual infrastructure progress rather than assuming the cause is still present.
- The human objected to being told to resume using an unmerged PR identifier they may not know. Discover pending work and preserve useful audit locators without burdening the human.
- [Original Sprite/Agent Builder initiative](../../2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md).
- [Infrastructure readiness handoff PR #4](https://github.com/chingfhen/agent-workspace-infra/pull/4) merged; [implementation PR #5](https://github.com/chingfhen/agent-workspace-infra/pull/5) merged.
- [Infrastructure Git workflow handoff](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-01--trusted-git-workflows.md) and [current workspace commands](https://github.com/chingfhen/agent-workspace-infra/blob/main/README.md#phone-workflows).
- [Archived git-branch-to-review](../../../archive/skills/2026-12-21--git-branch-to-review/SKILL.md) and [Commit Changes](../../../archive/skills/2026-12-12__commit-changes-SKILL.md) are historical evidence. The legacy managed workflow supported PR review and handoff, but did not start for ordinary engineering.

### Historical problem statement — December 6

The human uses OpenCode Mobile as a primary agent interface. Its Git controls feel limited; asking the human to type terminal commands, remember branches or locate PRs defeats the purpose of an autonomous development workspace. They want confidence that the agent knows where it is working, preserves local/unpublished work, discovers remote branches/PRs, and manages routine Git actions and conflict diagnosis with minimal supervision. The agent should make consequential publication, branch and review decisions within actual authorization rather than leaving the human to operate Git. At the time, one or more Mobile-specialized skills were candidates; superseded by the December 13 consolidated cross-harness direction and the December 21 approved paired-skill direction.

A concrete continuity failure occurred in this project: a documentation-only checkpoint PR #4 held the workspace readiness task and its planning updates off main. The human expected ordinary Agent Builder task maintenance on main, did not realize the context was on another branch, and could not readily discover it. Later authorized merge restored canonical visibility. The user also discovered three previously integrated leftover feature branches and had not known what branches existed. The problem is not merely branch creation: it includes discoverability, destination expectations, unmerged context versus canonical state, stale branch visibility, and appropriately communicating material Git decisions. This motivated separating context maintenance from implementation branches. At that time direct-to-main maintenance was a candidate; December 13 scoped persistence was a desired future workflow, now reconciled by the December 21 explicit compound delivery/save/publication design; never a blanket application-main or general Sync grant. This historical capture does not authorize production edits.

Workspace Infra now provides deterministic inventory-driven status/fetch/safe pull/eligible existing-commit push, Start/Stop and Sync Skills via phone workflows and shared local scripts. Startup only mutates clean eligible main checkouts when idle-session probe succeeds; uncertain activity means fetch only. Stop never automatically commits/pushes. Those helpers intentionally do not decide what to commit or publish, create/switch branches, resolve conflicts or merge PRs. Agent Core owns those judgments. Avoid duplicate infrastructure. This historical finding informed the later design: validate installed capabilities, shared checkout risks, recovery and human visibility in separate approved trials. The December 6 request was problem capture only, not implementation.
