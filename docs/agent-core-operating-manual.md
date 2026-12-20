# Agent Core Human Operating Manual

**Last Updated:** 2026-12-14

**Status:** Current

**Source Of Truth:** Defines the commands the owner follows to install, sync, publish, verify, migrate, and troubleshoot private Agent Core skills.

**Update When:** Machine setup, the normal sync command, skill publication targets, or recovery steps change.

## Use This Command Normally

```cmd
agent-core sync
```

Run it from any directory. It refreshes `~/.agent-core` and publishes shared skills to **OpenCode only**. Choose another target when needed:

```cmd
agent-core sync --harness opencode
agent-core sync --harness codex
agent-core sync --harness claude
agent-core sync --harness devin
agent-core sync --harness pi
```

Every successful command lists the available harnesses, resolved destination, changes and warnings. On a checkout with the old Pi-default launcher, first run `agent-core sync --harness opencode` once to pull the new code and avoid an implicit Pi invocation during that upgrade. The next bare command defaults to OpenCode. New target names require the refreshed launcher.

Do not manually copy managed skills or use deprecated project-local apply for ordinary use. Settings, global guidance and independently maintained skills are outside sync's ownership.

## New Windows Computer Setup

### Prerequisites

Use CMD to confirm Git and Python 3.10 or newer are available:

```cmd
git --version
py -3 --version
```

If the Python launcher is unavailable, `python --version` is sufficient. Configure ordinary private-repository Git authentication separately; Agent Core does not store credentials.

### Install Agent Core

```cmd
git clone <private-repo-url> "%USERPROFILE%\.agent-core"
"%USERPROFILE%\.agent-core\scripts\install-agent-core.cmd"
```

The installer:

1. finds a supported interpreter through `py -3` or `python`;
2. creates `%LOCALAPPDATA%\AgentCore\bin\agent-core.cmd`;
3. adds that directory to the current user's PATH through the Windows user environment registry;
4. reports whether a new terminal is required.

It does not use PowerShell, `setx`, `uv`, `pip`, elevation, or downloaded Python packages.

If the installer changed PATH, close CMD and open a new one. Then run:

```cmd
agent-core sync
```

After setup, this is the normal update command, including when command-line Git cannot access the remote. A failed pull prints a warning and publishes the existing local commit only if the checkout remains valid, clean, unchanged, and free of unfinished Git operations. It explicitly reports that remote freshness is unverified. To skip the pull attempt entirely, optionally use:

```cmd
agent-core sync --no-pull
```

`--no-pull` skips only `git pull --ff-only`. It still requires the fixed checkout to be clean, validates committed source content, and publishes from its current checked-out commit. Sync reports that commit so the owner can verify what was installed.

## What Sync Installs

Each invocation publishes only to the selected target:

| Harness | Native skill directory |
| --- | --- |
| OpenCode (default) | `~/.config/opencode/skills/` |
| Codex | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |
| Devin (Windows) | `%APPDATA%/devin/skills/` |
| Pi | `~/.pi/agent/skills/` |

`personal-skills.toml` is the shared skill allowlist. Pi also publishes `personal-pi.toml` agents/prompts under `~/.pi/agent/`; Devin also publishes `personal-devin.toml` agents under `%APPDATA%/devin/agents/`. Native standard roots are supported; custom discovery paths and credentials/extensions remain user-managed.

Existing ownership versions 2–6 migrate to version 7. An explicit Codex sync can claim exact historical shared-root ownership; Claude sync can replace verified selected historical aliases. Pi still performs its existing verified historical migration only when Pi is chosen and ownership remains historical. See [distribution contract](consumer-repo-enrollment.md) for retirement and alias conflicts. OpenCode may discover Claude/Codex paths as well, but sync never publishes to those other targets implicitly.

### Global guidance

`AGENTS.md`, `CLAUDE.md`, OpenCode's `~/.config/opencode/AGENTS.md`, other harness settings and Pi's `settings.json` are not managed or inspected.

### Ownership

Machine-local tracking is retained at `~/.agent-core-state/ownership.json`, outside the repository. It records exact per-harness managed destinations and fingerprints so migration and updates can be verified and rolled back.

## Verify The Result

Successful output is intentionally brief. For example:

```text
agent-core sync: OK (abcdef012345)
Source commit: abcdef012345...
Harness: opencode (default)
Skills (2): agent-builder-sync, session-handoff
Installed (1): session-handoff
Updated (0)
Adopted (0)
Unchanged (1)
Retired (1): /home/example/.config/opencode/skills/commit-changes
Verified: ~/.config/opencode/skills (global guidance untouched)
Native destination: /home/example/.config/opencode/skills
No other harness synced; historical Pi migrations only when Pi is selected.
Supported harnesses: opencode, codex, claude, devin, pi (default: opencode); use --harness <name>
```

The migration line appears only on a run with legacy entries. For cheap manual verification on Windows:

```cmd
dir "%USERPROFILE%\.config\opencode\skills"
dir "%USERPROFILE%\.pi\agent\agents"
dir "%USERPROFILE%\.pi\agent\prompts"
```

Start a new Pi session or use `/reload` to discover changed Pi resources. Restart or reload Devin Desktop as appropriate after Devin sync. OpenCode V2 supports live resource reload and `/reload`; verify its exposed skills. File verification is not proof that Pi, Devin, or OpenCode loaded the files or obeyed the instructions.

For Devin filesystem inspection:

```cmd
dir "%APPDATA%\devin\skills"
dir "%APPDATA%\devin\agents"
```

For OpenCode skill inspection:

```cmd
dir "%USERPROFILE%\.config\opencode\skills"
```

## Publish A Personal Skill

A skill is published only when it is committed under `skills/` and listed in `personal-skills.toml`.

### Add or update the source

```text
%USERPROFILE%\.agent-core\skills\<skill-name>\SKILL.md
```

Include valid Agent Skills frontmatter and any committed supporting files. Edit only the canonical source, never an installed copy.

### Maintain the authoritative list

Edit:

```text
%USERPROFILE%\.agent-core\personal-skills.toml
```

The file intentionally contains only one string array:

```toml
skills = [
    "agent-builder-retrieve",
    "agent-builder-sync",
    "technical-design",
    "<skill-name>",
]
```

The list is manual. Not every repository skill is necessarily personal.

### Commit and publish

```cmd
cd /d "%USERPROFILE%\.agent-core"
git status --short
git add "skills\<skill-name>" personal-skills.toml
git commit -m "Publish <skill-name> as a personal skill"
git push origin main
agent-core sync
```

Agent Core refuses ignored, untracked, missing, linked, or uncommitted files inside configured sources.

Removing a shared skill from the manifest retires its unchanged recorded native copy on the next successful sync of that harness. Modified/unsafe copies and unknown unmanaged skills remain untouched, and known conflicts are reported. Declared agents/prompts retain their existing explicit contracts; guarded named migrations are documented in the [distribution contract](consumer-repo-enrollment.md). Update the shared manifest and catalogue; run maintainer checks before publishing. No separate prune command.

## Set Up Or Refresh A Workspace

1. Run `agent-core sync` (OpenCode) or select your actual harness with `--harness <name>`. Confirm the printed commit and selected skills; restart the session.
2. Open the normal workspace root and ask Agent Builder to inspect existing routing, read applicable guidance and confirm the current resources. Existing legacy blocks and paths stay authoritative. For an established workspace, say "Assess migration to Agent Builder and recommend only useful changes." The agent reads [migration.md](../skills/agent-builder-sync/references/migration.md), proposes a concise scope and obtains approval before migration. Prioritize broken live cues and missing Python utilization guidance; full block consolidation and extraction of behaviors/lessons are optional. Approved partial adoption is valid; retain usable legacy routes without competing authority.
3. Verify only affected capabilities and guidance after approved repairs. Try ordinary context discovery, a narrow maintenance cue or a fresh-session handoff as relevant; confirm the correct interpreter before Python execution. Distinguish static checks from actual behavior, and resume normal work without requiring a complete migration. Report real issues rather than treating skill installation as proof of compliance.

For new setups use one small managed AGENT BUILDER block with workspace/project aliases, task and doc pointers, repository roles, identities and durable checkout locations, shared roots and essential before-action rules. Start with `projects/<project>/{tasks,docs}` even for one project. Keep established layouts and independent instructions. Registration alone never clones or publishes. Keep employer data within approved work storage.

If sync reports a preserved obsolete copy, review the exact conflict before changing anything. Do not force-delete or hand-copy managed skills. To roll back a successful source revision, restore the previous approved manifest/source through an authorized Git operation and sync the selected harness; owned unchanged deselections are retired. Failed publication rolls back automatically; incomplete rollback preserves recovery files and blocks retry until safely reconciled.

### Everyday Agent Builder cues

**Work** without automatic capture. **Retrieve** only missing context; [Retrieve](../skills/agent-builder-retrieve/SKILL.md) checks the next authorized action. **Sync** at your chosen checkpoint; [Sync](../skills/agent-builder-sync/SKILL.md) saves useful changes with a short receipt. “This might make a skill” invites assessment; “capture what we learned” requests a save. **Publish** approved changes separately; verify actual content at the intended remote ref. **Upgrade** tools and skills through authorized distribution; restart and check actual discovery before relying on changed defaults. **Recover** from verified sources, protecting local changes and rechecking current grants. Unpublished files and chat-only decisions may be unavailable elsewhere.

Use the [canonical capability nouns](../skills/agent-builder-sync/SKILL.md#activation-and-routing) to address or combine resources. Normal maintenance is the default; explicitly say "quick sync" for a faster, current-context-focused pass. Quick preserves essential checks and permissions.

| Say | Result |
| --- | --- |
| `/agent-builder-sync sync` | Normal maintenance of relevant core resources, including operational findings and explicitly approved standing grants when applicable. |
| `/system-operations` | Investigate, navigate or operate a system; retrieve operational context and authority, execute directly or provide paced copy-ready commands. No automatic persistent writes. |
| `/agent-builder-sync sync operations` | Reconcile durable operational knowledge; no new live investigations solely for sync. |
| `/agent-builder-sync quick sync tasks, docs and KB` | Fast pass with those named capabilities primary. |
| `/agent-builder-sync setup environment` | Establish or restore expected external access within approved scope; check existing connections first. |
| `/agent-builder-sync check environment` | Read-only comparison of expected and actual access. |
| `/agent-builder-sync sync environment` | Legacy access/setup subset of Operations maintenance; preserve existing record ownership. |
| `/agent-builder-sync update my todo` | Refresh the optional Human / Agent / Waiting Markdown action list. |
| `/session-handoff` | Readable next steps and copy-ready handoff prompt, without implicit persistence. |
| Sync, then `/session-handoff` (or request both together) | Maintain context first, then brief the human and provide the next-agent prompt. |

Todo and Session Handoff are opt-in, not automatic during general sync. Session Handoff is an independent selected skill; invoke both together when you want a final handoff after maintenance.

### Hand Work to the Next Session or Close It Out

“Hand this off” produces only a briefing and prompt, carrying any essential unsaved differences. “Let's stop” does neither. “Sync task only” saves the task and necessary navigation; “close this task” checks required outcomes before closing. New tasks use YYYY-MM/workstream/YYYY-MM-DD--description.md, Current then Resume context, and index.md; established filenames and uppercase INDEX.md stay intact. Use explicit read-only limits with older callers.

Withdraw an existing standing grant explicitly to stop reliance and request a narrow correction at its owner. Check the receipt for blocked or local-only updates: other readers may still see the old grant. Provider access controls are separate. A new standing grant needs durable intent and applicable maintenance authority.

### Offline workspace memory

Prefer direct Markdown reads for known sources. For local batching and discovery, check interpreter policy and the actual `agent-core memory capabilities` first. With a trusted fixed checkout and a permitted interpreter you can also use the script directly. Example on Linux, substituting verified absolute paths:

```sh
python3 -I -B -S "$HOME/.agent-core/agent_core/bootstrap.py" memory read --no-write <<'JSON'
{"workspace":"/work/team","project":"billing","roots":{"docs":"/work/team/projects/billing/docs"},"sources":["docs/recovery.md#restore"]}
JSON
```

On Windows the installed shim forwards arguments including `memory read --no-write`; pipe UTF-8 JSON on stdin. New shims suppress caller Python environment overrides, site hooks and bytecode on startup. Older shims and packaged entries may lack that isolation even after checkout refresh. Verify the launcher before probing. For strict no-write or an uncertain wrapper, start the recorded permitted interpreter with `-I -B -S "%USERPROFILE%\.agent-core\agent_core\bootstrap.py"` before `memory …` (CMD). An old bootstrap can reject `memory` before refresh. Use native reads if necessary; upgrade or regenerate the shim only when authorized. Never run publication to check availability.

See [local request examples](../skills/agent-builder-retrieve/references/memory.md) for `resume`, `search` and `read`. `memory validate` takes the same workspace, project and roots with `paths` (unique changed Markdown locators), optional `index` for one task, and `reserved` for known skill names from other owners. It checks basic structure, local links and affected navigation, not semantic consistency, authority, unknown caller collisions or adoption. Supply simple single-line skill metadata. Inspect JSON status and unresolved lines: nonzero includes usable incomplete results. For unsupported Markdown and GitHub-only work, read actual sources and apply [native guards](../skills/agent-builder-sync/references/remote.md). A failed guard requires reconciliation.

**Optional acceleration.** Omit `runtime` for live operation. Only after approval for the entire selected confidentiality boundary, supply the absolute path of an existing private workspace `.agent-builder` directory. Reserve it solely for disposable derived files. On Linux use owner-only mode 0700, with private files. On Windows use a private local directory owned by the user with restricted inherited access. Unverifiable permissions, unconfirmed effective Git exclusions, tracked entries, unavailable FTS5/trigram, corrupt data or contention can disable acceleration. No Git prerequisite outside Git. Never change access or Git settings just to make a probe pass.

`search` and unresolved `resume` refresh only selected roots in `search.sqlite3` lazily. Metadata checks include untracked files but can miss a rare replacement; selected candidates are reopened and ranked live. Short queries can stay live. Check `route`, `more`, `fallback`, `truncated` and `unresolved`. On suspicious misses repeat a targeted live read without runtime. Schema rebuilds are disposable; when safe recovery cannot be established, use live search. Old scopes, sidecars and deleted content can remain sensitive. Dispose only with explicit authority and no active users.

`memory summary` with the same scope and approved runtime returns aggregate counts and durations from up to 128 local observations. Operations with runtime may record timings, routes, result/output sizes and warning counts, not queries, text or paths. Counts can miss failures or native/remote work and cannot establish successful recall. `--no-write` skips runtime entirely, including diagnostics and summary; use for bare handoff.

**Assisted save.** On an authorized Sync, use [checkpoint input and recovery](../skills/agent-builder-sync/references/checkpoint.md) for one existing task and optional index. The helper checks actual working bytes and serializes cooperating writers under the task root. Select exact edits and judge permissions, completion and meaning yourself. Unsupported syntax or protections can block edits. Inspect per-file status and revisions; after interruption preserve successes and repair only missing effects against the latest files. Neither per-file replacement nor Git blob checks protect a whole pair from independent edits. No automatic publication or index refresh.

## Knowledge Base Workflow

Use [Agent Builder](../skills/agent-builder-sync/SKILL.md) and its [KB reference](../skills/agent-builder-sync/references/knowledge-base.md). "Sync to KB" captures reusable records; "capture these files" selects originals without moving them; legacy inbox cues explain the changed workflow without deleting inputs. Managed artifacts require explicit intent. Ask to "retire/deprecate these artifacts" to move approved files into searchable retired/ without losing their contents, or "restore this artifact" to return it to managed/. Retired artifacts stay available for recall but out of the active human list; discard is separate. Existing KB roots, archives, records and legacy knowledge pages remain in place. Ordinary recall is read-only and can occur without loading the maintenance skill. No new synthesis layer, automatic cleanup, remote transfer or backend substitution.

The former Drive workflow is not canonical. Remote use requires confirmed repository/ref/directory and scoped access. Publication does not configure connectors or migrate existing resources.

## Maintain Global Guidance Separately

`agent-core sync` does not copy `global/AGENTS.md` or manage global system guidance files. Existing `CLAUDE.md` and `AGENTS.md` files remain untouched, and you own their contents. Edit the prompt for the harness you use, then restart its session to load the change. Changes to one harness's global file are not distributed to the others by Agent Core.

## Retire Old Project-Local Copies

The former workflow installed copies into each project's `.agents/skills/`. Migrate one exact directory at a time:

```cmd
cd /d "<old-target-directory>"
agent-core retire-local --here
```

The command reads prior ownership state and preflights every recorded destination. It removes only unchanged managed copies, the exact obsolete ownership state, and exact Agent Core entries in Git's local exclude file. It preserves unrelated `.agents` content and unrelated exclusion rules.

It refuses the whole operation if a managed copy was modified, is tracked by Git, or cannot be safely identified. It never scans other repositories. After retiring desired old targets, use only global `agent-core sync`.

`agent-core apply [--here]` remains temporarily available only for compatibility and prints a deprecation warning. It still targets project-local `.agents/skills/`; it is not an alias for global sync.

## Safety And Recovery

### Canonical checkout is dirty

```cmd
git -C "%USERPROFILE%\.agent-core" status --short
```

Commit and push intended canonical changes or resolve unwanted changes manually. Agent Core never stashes, resets, or cleans the checkout.

### Pull, authentication, or certificate validation fails

```cmd
git -C "%USERPROFILE%\.agent-core" pull --ff-only
```

Normal `agent-core sync` for any supported target tolerates a failed refresh only when the unchanged local checkout remains safe; inspect its warning and commit ID. Fix ordinary Git credentials, connectivity, or certificate trust when convenient; never disable SSL verification. GitHub Desktop can update the checkout separately. To explicitly avoid another network attempt:

```cmd
git -C "%USERPROFILE%\.agent-core" status --short
agent-core sync --no-pull
```

The status command must print nothing. Both modes refuse dirty/invalid checkouts or unfinished Git operations. If a failed pull changed HEAD, sync stops rather than guessing which implementation to publish. The warning fallback applies only to `sync`, not deprecated `apply` or `retire-local`.

### An installed harness resource differs from the canonical source

For declared resources, safe native content is canonical; differing selected skills are replaced even if unowned or locally edited, and those replacements are reported. Unsafe file types or links are refused except exact historical alias migration. Unchanged copies are not rewritten. Unselected fingerprint-owned native skills are removed only when unchanged; modified or unsafe copies stay preserved.

### Previously installed Claude alias

Explicit Pi migration retires only exact verified registered historical links while ownership remains historical. Explicit Claude sync can replace a selected verified alias with a regular native copy. Unselected historical aliases are preserved, and Codex retains retired copies backing registered aliases. Review exact reported conflicts; never follow a link to delete its target.

### Existing installation rejects `sync`

A launcher installed before this migration cannot update itself because it rejects the new subcommand before pulling. After these repository changes are committed and pushed, run this one-time migration in CMD:

```cmd
git -C "%USERPROFILE%\.agent-core" pull --ff-only
"%USERPROFILE%\.agent-core\scripts\install-agent-core.cmd"
```

Open a new terminal if instructed, then run `agent-core sync`. Future syncs refresh themselves normally.

### Command is not found after installation

Open a new terminal. The installer reports the shim path, normally:

```text
%LOCALAPPDATA%\AgentCore\bin\agent-core.cmd
```

Run the installer again if the shim is missing. It updates the user PATH without `setx`.

### Ownership state is malformed or lost

Sync fails closed rather than adopting existing content. Keep installed files in place, inspect `%USERPROFILE%\.agent-core-state\ownership.json`, and restore a valid backup if available. If no trustworthy state exists, move the exact managed-looking destinations aside, remove the malformed state, and rerun sync so ownership can be established without overwriting unknown content.

### Sync interrupted or rollback incomplete

Sync automatically removes an empty, real transaction directory with a generated transaction name while holding the sync lock; no manual cleanup is needed for that case. If sync still reports an unresolved transaction, do not rerun blindly. Read the reported directory under `~/.agent-core-state/`, including `recovery.json`, `ownership-before.json` when present, and backups. Establish which moves completed and reconcile the actual paths/state without destroying independent edits. A stale `sync.lock` must only be removed after confirming no sync is running and recovering any transaction. Non-empty or unsafe transactions are never automatically deleted or replayed.

## Quick Reference

```cmd
:: Normal update
agent-core sync

:: Publish a clean checkout already updated through GitHub Desktop
agent-core sync --no-pull

:: Publish global Devin Desktop/CLI resources
agent-core sync --harness devin

:: Publish shared skills to OpenCode
agent-core sync --harness opencode

:: Verify OpenCode skills and ownership
dir "%USERPROFILE%\.pi\agent\skills"
type "%USERPROFILE%\.agent-core-state\ownership.json"

:: Verify Devin resources
dir "%APPDATA%\devin\skills"
dir "%APPDATA%\devin\agents"

:: Verify OpenCode skills
dir "%USERPROFILE%\.config\opencode\skills"

:: Inspect canonical checkout problems
git -C "%USERPROFILE%\.agent-core" status --short

:: Retire one old project-local installation
cd /d "<old-target-directory>"
agent-core retire-local --here
```
