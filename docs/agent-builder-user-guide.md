---
title: Agent Builder User Guide
description: Set up a workspace, register projects, and decide when to resume, save, or share work.
updated: 2026-12-20
---

# Agent Builder User Guide

**Open the workspace that holds your context, tell the agent what you want to work on, and say “Sync” when you want to keep the results.** Agent Builder has two skills. [Retrieve](../skills/agent-builder-retrieve/SKILL.md) finds the task, decisions, or procedures needed to continue. [Sync](../skills/agent-builder-sync/SKILL.md) sets up the workspace and maintains useful context when you ask. You can use both in plain language.

## Set up a workspace or add a project

Use one context workspace for related projects that can share information. If you want that context available across machines or on GitHub, one context Git repository is the usual setup. Each code repository keeps its own Git history and instructions. A project can use several code repos, share a repo with another project, or have no code at all.

```text
workspace/                      # context root and usual launch point
  AGENTS.md                     # how the agent finds each project and repo
  projects/store/tasks/index.md
  projects/store/docs/
  repos/                        # excluded from context Git
    store-web/                  # independent Git repository
    store-api/                  # independent Git repository
```

1. Make the two skills available in your chosen harness. Follow the [installation or refresh instructions](agent-core-operating-manual.md#set-up-or-refresh-a-workspace), then start a fresh session. For an existing workspace, reuse its confirmed paths; you don’t need to reorganize it to adopt the update.
2. Open the context root. Tell the agent the project name, which existing repos it uses, their roles, and what it may create. For example:

   > Register **Store** in this workspace and initialize its task index and docs location. The frontend is at `repos/store-web` and the backend is at `repos/store-api`. Verify the repository identities, reuse those checkouts, and record the routing in the workspace `AGENTS.md`. Keep code repos outside context Git tracking. Don’t push anything.

   If there’s no workspace yet, tell the agent which directory to set up as its root. External checkout paths are fine. Ask separately to clone repos or set up Git persistence if you want those actions. Before the first context commit, check what will be tracked. Keep employer material in approved work storage.
3. Check the setup in a fresh session: “Where are Store’s tasks and docs, which checkout owns the API, and what would you do next on the current task?” Use a known task if one exists. If you normally launch from inside a code repo, try it there too. The useful check is whether the session actually finds the right guidance and task from where you work.

## Work, save, and share

| When you want to… | Say… | What happens |
| --- | --- | --- |
| Pick up a thread | “Continue Store’s checkout work.” | The agent finds the task and checks the current state and permissions before acting. |
| Save useful outcomes | “Sync.” | The agent chooses what’s worth saving within scope. It can update a task, preserve a decision, or improve a reusable procedure. |
| Save just progress | “Sync the task only.” | Only the task and necessary index entry are in scope. |
| Get a transfer prompt | “Hand this off.” | You get a briefing and a prompt. The handoff itself saves nothing. |
| Save before handing off | “Sync the task and hand it off.” | The agent verifies what was saved, then briefs from that result. |
| Close finished work | “Close this task.” | The agent checks completion, keeps the task file, and removes its entry from the unfinished-work index. |

Reaching a milestone, pausing, or finishing ordinary work doesn’t automatically save memory. At a useful stopping point, say “Sync” and check the receipt: what changed, where it was saved, and what’s still missing. “Quick Sync” prioritizes obvious essentials; “Sync the docs and task” tells the agent which owners matter for this pass.

Think of three separate states. **Chat** holds the current conversation. **Saved context** can be reopened by sessions with access to those files. **Published context** can be read at the approved remote ref by agents with access there. For established authorized personal context destinations, “Sync” includes routine scoped commit/push and verification. Say “Sync locally only” to keep the save local; new or restricted destinations still require authorization. For Git-backed Sync, check the generated receipt with published paths and verified commit link (remote-only access reports actual remote evidence and any local verification gap). The terminal command `agent-core sync` refreshes installed skills; it doesn’t publish your workspace notes.

## When you need more detail

- [Agent Core operating manual](agent-core-operating-manual.md) — installation, tool updates, verification, and recovery. The [offline memory helper](agent-core-operating-manual.md#offline-workspace-memory) is optional; ordinary Markdown works without it.
- [Workspace configuration](workspace-configuration.md) — established paths, shared or external repositories, and migration boundaries.
- [Agent Builder framework](agent-builder-design.md) — design rationale and links to the original workstream briefs. For evidence about what was verified and what wasn’t tried live, see the [revamp delivery record](../tasks/2026-12/agent-builder/2026-12-10--capability-oriented-agent-builder.md#delivery-verification).
