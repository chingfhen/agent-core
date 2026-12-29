# Personal Resource Distribution — Selected Harness

**Last Updated:** 2026-12-14

**Status:** Current

**Source Of Truth:** Defines global personal resource publication, ownership safety, and legacy project-copy retirement.

**Update When:** The `agent-core sync` contract, personal manifest, ownership model, or migration behavior changes.

### Read First

- The normal machine-level command is `agent-core sync` (OpenCode default), runnable from any directory. Use `--harness opencode|codex|claude|devin|pi` to choose one target. Normal output lists the available targets.
- Fixed checkout `~/.agent-core`; fast-forward refresh with warned clean-local fallback, or explicit `--no-pull`. Old Pi-default launcher: first run `agent-core sync --harness opencode` to refresh explicitly.
- `personal-skills.toml` is the shared desired skill set. Pi and Devin have additional resource allowlists. Only exact declared native destinations and ownership-proven retirement candidates are managed.
- Selected safe content is canonical, even when unmanaged or locally edited; the command identifies replacements. Deselected unchanged fingerprint-owned native skills are removed automatically, while modified/unsafe/unowned resources are preserved.
- Per-harness ownership and a guarded transaction protect unrelated resources. Global guidance, credentials, settings and extensions remain user-owned. Existing named migrations have narrower fail-closed safety.
- Human commands: [operating manual](agent-core-operating-manual.md).

## Planned extension: portable owned global guidance (December 29)

The human accepted extending Agent Core resource sync to publish a compact portable Agent Core context contribution alongside skills, so fresh sessions opened directly inside arbitrary project/code folders can discover shared workflows without repeated AGENTS.md boilerplate. This is **design direction, not the current publication contract**. Skills-only sync, exact ownership-state rules and unmanaged global guidance/settings still apply until separately approved implementation and adoption. Prior global/AGENTS.md publication was retired to avoid coupling office and personal instructions; do not reinstate it wholesale.

Agent Core owns content and safe selected-harness publication of only its explicitly approved portable contribution (identity, activation/role cues and selected skill discovery as applicable). Infra owns native OpenCode composition/readiness on Sprite, including environment-specific navigation and tool guidance. Other environments may intentionally adopt portable guidance without Infra, private workspace/KB paths, or personal/employer material. Each owner has a distinct source and destination; preserve user/harness guidance and permission/config settings. Prefer existing committed-source sync, exact fingerprint/ownership tracking and native mechanisms; no redundant full skill list, project-specific content, secrets, destructive overwrite or duplicate registry. Evaluate native support and explicit adoption/opt-in, including standalone registration without overriding user settings. Verify source, installed/reference state and actual fresh-session use separately.

Follow [portable global context task](https://github.com/chingfhen/agent-core/blob/main/tasks/2026-12/skill-design/2026-12-29--portable-global-context-distribution.md) and [Infra architecture](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-23--workspace-context-architecture.md). Not a Sprites 2 cutover dependency; no source, runtime or skill changes authorized by this documentation.

## Scope and publication layout

Canonical source is selected by `personal-skills.toml` (`skills/<name>/SKILL.md` plus its supporting files), `personal-pi.toml` (Pi agents/templates) and `personal-devin.toml` (Devin agents).

| Target | Standard global shared-skill root | Additional declared resources |
| --- | --- | --- |
| opencode (default) | `~/.config/opencode/skills/` | None |
| codex | `~/.agents/skills/` | None |
| claude | `~/.claude/skills/` | None |
| devin (Windows) | `%APPDATA%/devin/skills/` | `%APPDATA%/devin/agents/` |
| pi | `~/.pi/agent/skills/` | `~/.pi/agent/agents/`, `~/.pi/agent/prompts/` |

Each is a directory containing one native copy per selected skill. Windows home paths use the user profile; Devin requires APPDATA. Standard native roots are the contract, not arbitrary environment/configuration overrides. No harness settings, custom agents outside declared Pi/Devin sources, OpenCode commands, Codex/Claude plugins, credentials, project-local skills, active workspace state or memory are managed. Devin requires its native platform/configuration; Pi/Devin subagent extensions and credentials are separate.

Native discovery evidence: [OpenCode skills](https://opencode.ai/docs/skills/), [Codex installation roots](https://developers.openai.com/api/reference/cli), [Claude Code skills](https://code.claude.com/docs/en/skills). Existing Pi/Devin documented native paths are retained. OpenCode also discovers Claude-compatible and agent-compatible roots. Other harnesses may have overlapping discovery; selected-target publication does not change settings or other installations to suppress duplicates. File verification is not a live harness compliance test.

### Global Guidance

Sync no longer manages `~/.pi/agent/AGENTS.md`, `~/.codex/AGENTS.md`, `~/.config/opencode/AGENTS.md`, or `~/.claude/CLAUDE.md`. Existing files remain unchanged, including local edits; absent files stay absent. Their contents and availability are now the user's responsibility.

The sync validates historical guidance ownership metadata and clears former records without ever inspecting the guidance files. It does not inspect the current prompt contents. `global/AGENTS.md` remains in the checkout but is not required or published by sync.

### Machine-Local Ownership

`~/.agent-core-state/ownership.json` is outside the checkout. Version 7 adds independent Codex/Claude native records to existing Pi/Devin/OpenCode collections. Each managed skill records its exact native destination, source commit and deterministic directory fingerprint; Pi's old shared paths and registered Claude aliases remain recognized historical records. Versions 2–6 migrate automatically after validation. Malformed, duplicate, case-colliding or ambiguous authority fails closed. Other-harness records are retained; no scanning arbitrary installations.

For explicit Codex sync, transfer exact historical shared-root ownership to Codex before reconciliation (metadata, not an extra copy). Explicit Claude sync can replace a verified selected historical alias with a native directory, never modifying the alias target. Unselected historical aliases are preserved and reported; a deselected Codex skill backing a registered alias is preserved to avoid silently orphaning it. Resolve that exact historical dependency if necessary. Later Pi sync cannot retire newly claimed Codex/Claude copies. Explicit Pi retains its prior verified historical migration of records still owned as old Pi resources, including exact registered aliases; never inspect/delete unrelated native Codex/Claude copies. This is the bounded legacy exception to target isolation.

## Launcher Contract

`agent-core memory` is separate offline dispatch. Both the packaged launcher and fixed script use the approved running interpreter and fixed checkout's memory module, without publishing, loading manifests or checking Git cleanliness. No new installer or skill payload. The console package can lag the checkout; probe `memory capabilities` and follow the [manual](agent-core-operating-manual.md#offline-workspace-memory). Its implementation digest identifies local helper bytes, not a Git commit. Caller-supplied absolute roots are independent of the launch directory. The refresh and clean-source requirements below concern publication and legacy commands.

The generated Windows shim invokes `~/.agent-core/agent_core/bootstrap.py` with the selected Python interpreter, `-E -B -S` and the original arguments. This excludes caller Python environment overrides, bytecode writes and site hooks during bootstrap while keeping the trusted script directory available to legacy launchers. Updating the checkout alone does not regenerate an old shim. For `agent-core sync`, the launcher:

1. confirms `~/.agent-core` is the canonical Git worktree root and contains required sources;
2. refuses staged, unstaged, or untracked checkout changes;
3. runs `git -C ~/.agent-core pull --ff-only` with ordinary Git authentication;
4. validates the refreshed checkout again;
5. starts `agent_core.sync` in a fresh Python process from the checkout.

For `sync`, a failed pull warns and continues from the existing local commit only after checking the checkout is still valid, clean, at the same HEAD, and free of unfinished Git operations/locks. The warning includes the Git failure and full local commit and explicitly says remote freshness is unverified. Dirty, changed-HEAD, or incomplete-operation failures remain fatal. Deprecated `apply` and `retire-local` retain fatal pull failures. The optional `agent-core sync --no-pull` skips step 3 only; both modes validate committed sources and cross the fresh-process boundary. The launcher and sync implementation use only Python 3.10+ standard-library APIs.

The Windows CMD installer locates `py -3` or `python`, creates `%LOCALAPPDATA%\AgentCore\bin\agent-core.cmd`, and updates the user PATH through `HKCU\Environment`. It does not invoke PowerShell, `setx`, `uv`, `pip`, elevation, or a package download.

## Source Contract

The manifests use narrow, dependency-free TOML string arrays: `skills = [...]` in `personal-skills.toml`, `agents = [...]` plus `prompts = [...]` in `personal-pi.toml`, and `agents = [...]` in `personal-devin.toml`. All names must be safe, distinct under case-folding within their resource category, and manually selected.

Before publication, Agent Core requires:

- the manifest to be tracked and match `HEAD`;
- every configured skill to be a real directory with `SKILL.md`, and every harness-specific source to be a regular Markdown file;
- every regular source file to be tracked;
- no missing tracked file, untracked file, symlink, reparse point, or unsupported entry in the source;
- source content and permissions to match committed content;
- a full canonical commit ID.

The launcher's clean-checkout check and the sync engine's committed-source checks are separate defenses.

Pi and Devin agent definitions intentionally remain separate. Pi uses `tools`, `advertise`, provider-qualified model IDs, and optional `thinking`; Devin custom agents use `allowed-tools`, Devin model aliases/IDs, and optional `max-nesting`. The current Devin `commit-agent` sets `model: codex`, so it does not inherit the parent model. Its associated skill does not override the model and therefore uses the custom-agent profile's selection.

## Destination and transaction contract

Preflight validates committed sources, versioned ownership, actual safe native parents and exact destinations. Selected regular directories/files are canonical: identical targets are adopted or unchanged; differing safe targets are replaced and unmanaged or locally modified selected skills identified. Symlinks/reparse points and unsupported types are refused rather than traversed, except exact verified historical Claude link migration.

Retirement candidates are the selected harness's fingerprint-owned native shared skill records minus selected manifest names. Exact unchanged copies are removed; absent copies clear only ownership metadata. Modified or unsafe copies retain their files and ownership, with path warnings; unknown unmanaged folders are neither scanned nor deleted. Re-selection reinstalls or updates the skill. General skill retirement does not apply to agents/prompts. The earlier Agent Builder and Python named migrations still preflight exact known predecessors for Pi, Devin and OpenCode; modified, unowned or unsafe named predecessors block rather than be removed. Verified legacy Pi resources/aliases and the named retired Pi prompt retain guarded migration. New Codex/Claude use general native reconciliation, not new hard-coded lists.

One common transaction stages changed payloads only, repeats preflight at mutation boundaries, verifies publication and removals, and writes ownership atomically last. A machine-local lock serializes sync state writers; a changed source HEAD or destination aborts safely. Ordinary no-op sync does not copy payloads or rewrite unchanged state. Failed publication rolls back earlier changes. On incomplete rollback/interruption, preserve transaction backups and recovery.json, report the path and refuse new sync until the human inspects/reconciles that state. Under that lock, sync automatically removes only real, empty directories with generated transaction names using non-recursive removal. Non-empty, unsafe or unremovable transactions remain blocked for explicit recovery; there is no automatic replay or forced deletion. Don't remove a stale lock until no sync is running and recovery is complete.

## Authoring and observability

Add/retire shared skills in the one shared manifest and reconcile the existing Skills Catalogue and active references. Maintainer tests validate publication decisions, names, local references and existing behavior; CI runs the regression suite on Linux/Windows, not on consumer sync. Do not add per-harness retirement lists for normal retirement.

The receipt reports actual commit, Git refresh status, selected/default target and root, selected skills, installed/updated/adopted/unchanged counts, actual retirement paths, metadata-only clearance and preservation/replacement notices. Other harnesses are not synced. Explicit named historical migrations can remove only verified old resources, never newly managed copies of another harness. Filesystem verification does not prove a running harness loaded or obeyed the skills.

## Legacy Project-Local Compatibility

`agent-core apply [--here]` remains deprecated during migration. It still copies the current personal manifest into a project-local `.agents/skills/` and preserves the former version-1 ownership and Git local-exclusion behavior. It prints a deprecation warning and is never silently redirected to global targets.

Use this explicit migration command in each old target:

```text
agent-core retire-local --here
```

Retirement:

1. selects only the exact current directory, with a narrow fallback for prior plain-apply state when that directory is the Git worktree root;
2. reads version-1 Agent Core ownership records;
3. preflights every record before mutation;
4. refuses tracked, locally modified, malformed, or unsupported managed targets;
5. moves only fingerprint-matching managed copies through a rollback area;
6. removes only the exact obsolete ownership file and exact matching entries in Agent Core's Git local-exclusion block;
7. preserves unrelated `.agents` content and unrelated exclusion rules;
8. never scans other repositories.

Missing managed copies do not block exact metadata cleanup. Any unsafe remaining copy blocks the whole retirement rather than producing a partial guess.

## Compatibility Evidence

- Runtime syntax is constrained to Python 3.10 and the suite includes a Python 3.10 parser check.
- The 76-test standard-library suite passed directly on Python 3.13.14 on 2026-10-13, including a Python 3.10 parser-compatibility check. The earlier suite also passed directly on Python 3.10.18 on 2026-10-08.
- Python 3.9 was rejected as the minimum because the existing implementation uses maintainable Python 3.10 typing syntax; supporting 3.9 would add conversion work without improving the target Windows setup. Python 3.11's `tomllib` dependency was removed through the narrow manifest parser, so 3.10 requires no package.
- Pi 1.0.4, Codex CLI 0.145.0, and Claude Code 2.1.285 paths were checked against installed documentation or discovery tools on 2026-10-08; Devin's Windows global skill/agent paths and custom-agent frontmatter were checked against current official documentation on 2026-10-13. OpenCode's native global skill path was rechecked against its official documentation on 2026-10-28. Runtime discovery and model compliance remain harness-level manual checks.

### Related Surfaces

| Surface | Path | Why It Matters |
| ------- | ---- | -------------- |
| Personal skill list | `personal-skills.toml` | Authoritative shared skill publication set. |
| Pi resource list | `personal-pi.toml` | Authoritative Pi agent and prompt set. |
| Devin resource list | `personal-devin.toml` | Authoritative Devin custom-agent set. |
| Stable launcher | `agent_core/bootstrap.py` | Refresh and fresh-process handoff. |
| Sync implementation | `agent_core/sync.py` | Global ownership, copying, aliases, and rollback. |
| Legacy apply | `agent_core/apply.py` | Deprecated project-local compatibility. |
| Legacy retirement | `agent_core/retire.py` | Exact safe migration cleanup. |
| Windows installer | `scripts/install-agent-core.cmd` | CMD-first setup entry point. |
| Installer helper | `scripts/install_agent_core.py` | Shim creation and safe user-PATH update. |
| Human manual | `docs/agent-core-operating-manual.md` | Owner-facing commands and recovery. |
| Repository architecture | `README.md` | Canonical and installed boundaries. |
| Steward contract | `AGENTS.md` | Stable maintenance and safety rules. |

### Decisions

| Date | Decision | Rationale |
| ---- | -------- | --------- |
| 2026-10-08 | Replace normal per-project apply with machine-level global sync. | Personal workflows should remain current across projects without duplicate managed copies. |
| 2026-10-08 | Keep one real installed copy under `~/.agents/skills/` and alias it for Claude. | This serves the portable harnesses and Claude without independent content authorities. |
| 2026-10-08 | Store ownership under `~/.agent-core-state/`. | Runtime state must not dirty the canonical checkout. |
| 2026-10-08 | Initialize only absent or empty unowned guidance destinations (superseded). | Complete-file publication avoided overwriting personal content while guidance was managed. |
| 2026-10-09 | Stop publishing global guidance and release its ownership on the next sync. | Global prompt files remain untouched and can be maintained independently of personal skills. |
| 2026-10-11 | Default to Pi native resource locations. | Avoid extra discovery configuration, preserve opt-in manifests and safely migrate verified previous installations. |
| 2026-10-13 | Add an explicit Devin harness target while retaining Pi as default. | Devin Desktop/CLI can load global skills and model-pinned custom agents from `%APPDATA%\devin\`; its different frontmatter requires separate agent definitions. |
| 2026-10-28 | Add an explicit OpenCode target for shared skills only. | OpenCode's native skills path supports the existing shared-skill source; its agent and command formats are not included without dedicated canonical sources. |
| 2026-12-13 | OpenCode default, five selected targets, automatic native skill retirement. | One command reconciles the shared manifest while preserving unrelated and modified copies. |
| 2026-10-08 | Set the minimum runtime to Python 3.10. | Removing `tomllib` is small and dependency-free; lowering further is unnecessary. |
