# Workspace — setup, registration, guidance, persistence and recovery

Read applicable sections after Agent Builder Sync for workspace setup/registration, guidance maintenance, Git persistence or instruction loading/recovery. Explicit migration uses [migration.md](migration.md).

## Setup and registration

Setup is request-led, not an every-session preflight. Confirm the human-selected workspace, its canonical AGENTS.md and applicable ownership/confidentiality boundaries from the request and established guidance; never infer agent identity from cwd, Git root, model or harness. One agent per workspace by default. Do not initialize Git, configure backup, change harness settings, install skills or move resources incidentally as part of setup. Explicit persistence/recovery requests follow the separate contract below.

1. Inspect applicable guidance, configured locators, explicitly identified repositories and only relevant conventional locations. Use bounded directory metadata or exact remote locators; recognize .git directories/files (including worktrees), skip caches, build outputs, environment contents and unapproved symlink/junction traversal. Determine tool/skill availability from the actual session, not a manifest or file presence. Reuse relevant established external access knowledge; requested external connection setup uses Operations and applicable authority, including established Environment records when relevant.
2. Resolve each target independently: explicit one-operation destination, then confirmed routing. Resolve new relative paths from declaring guidance. Preserve existing local/remote roots, backend/ref, custom restrictions, cross-project task surfaces, index casing and legacy path bases. Confirm ownership and compatibility before adoption. An inaccessible configured target is a gap, not an invitation to substitute. A clear registration request confirms its named project and stated setup; ask once for missing material scope or initialization authority.
3. Reuse compatible resources and minimally repair affected cues within authorized scope. Choose conventional child paths without repeated naming prompts. Initialize only useful approved resources and required indexes through the owning reference. No empty collections, samples, purpose environments or archive months just for setup. Do not advertise missing entry points as saved. Setup alone does not authorize content capture or unrelated maintenance.
4. Save only authorized resources and affected pointers. Verify saved targets, links and resolution from the intended launch point. Distinguish configured, loaded and demonstrated use; report unavailable tools, inaccessible destinations, ownership conflicts and partial setup.

### Conventional destinations and routing

Use `projects/<project>/tasks/` (unfinished `index.md`) and `projects/<project>/docs/` from the first project. Choose recognizable lowercase kebab-case names. A second project adds a peer; never relocate existing flat, custom or code-coupled resources implicitly. Keep unfinished work project-scoped. Share applicable knowledge with qualifications via one workspace KB and relevant shared resources, including for non-code projects. No employer-to-personal transfer.

New shared locations as needed: `knowledge-base/`, `operations/`, `scripts/index.md`, `python/`, `archive/`. Preserve established Behaviors, Lessons and Environment owners; no default Behaviors or Lessons collection. Prefer existing human permission authority; only if needed and approved use `permissions.md` via [behaviors.md](behaviors.md). For managed skills establish approved scope, ownership and launch point via [workspace-skills.md](workspace-skills.md); prefer `.agents/skills/` there when supported. Never claim existing packages. Keep optional approved untracked runtime storage (`.agent-builder/`) separate.

Register project names/aliases, task/index and docs locators in AGENTS.md. Associate zero or more repositories by verified host/owner/repository or local-only identity, role and durable checkout paths. Verify identity independently of location. External checkouts, several worktrees and a shared repository are valid. Keep temporary paths, branches and review state with the work. Registration grants no access, cloning, repository changes, installation, publication or transfer.

For a shared checkout use the request, active task and confirmed associations; offer selectable projects if material ambiguity remains. Don't search every project's tasks. Prefer an explicitly established task checkout, then an unambiguous compatible location. Before dependent action verify actual root/common directory, worktree, branch/ref, revision, local changes and independent repository instructions.

## Managed guidance and utilization

For new or consolidated guidance, keep one Agent Builder-owned block in the canonical workspace AGENTS.md, bounded by the exact HTML comment markers below. Include verified workspace identity and scope, associations, resource locators and concise activation cues. Keep critical universal preferences and before-action constraints inline, including Operations access/authority and Python targeting, compatibility, no-fallback and maintenance checks where applicable. No task state, lessons, skill inventory, second registry or repeated procedures.

Example, adapt to actual paths and permissions; never paste placeholders into live guidance:

    # Product workspace
    <!-- BEGIN AGENT BUILDER -->
    ## Workspace
    Identity: Product; root and launch point: directory of this AGENTS.md.
    Scope: Product and its associated repositories; no unrelated workspace context.
    ## Projects and repositories
    Product (Store): projects/product/tasks/index.md, projects/product/docs/
      Application: git.example.org/team/store at repos/product/
      API: git.example.org/team/api at repos/api/
    ## Shared resources
    KB: knowledge-base/
    Operations: operations/; consult the relevant model before dependent work.
    Verify execution origin, target, access and authority independently.
    Check permissions.md before relying on standing grants. Explicit withdrawal
    stops use immediately and requests only permission-owner maintenance.
    Workspace skills: .agents/skills/ for approved managed packages.
    Use applicable methods; verify source, scope and effects before action.
    ## Context management
    Use agent-builder-retrieve for needed context and saved-work preflight.
    Execution and completion do not trigger bookkeeping. Bare pause or handoff
    is read-only. Use agent-builder-sync for human-requested maintenance.
    Preserve independent repo instructions and applicable permission gates.
    <!-- END AGENT BUILDER -->

Omit absent resources. Add necessary before-action constraints, including workplace restrictions and the actionable [Python fragment](python.md) when applicable. Adapt module fragments selectively. Avoid mandatory maintenance loads for execution or routine checkpoint specialist loads; retain stricter local gates.

Refresh only affected owned cues; skip equivalents. Reread immediately before mutation; refuse ambiguous, duplicate, incomplete or nested markers and unsafe paths. Reconcile concurrent edits or stop. Verify supporting content before replacing it with a pointer. Reconcile affected inline projections, indexes and discovery cues together; check scoped diff, readback and locators. Report partial mismatches without weakening gates.

Preserve human text, repository instructions, legacy BEGIN/END MANAGED WORKSPACE and independent PROJECT TASKS, PROJECT DOCS, KNOWLEDGE BASE, PYTHON ENVIRONMENTS, AGENT LESSONS and other owners. Retain custom Use for/Behavior text, annotations, Learning Notebook and Git Workflow ownership. Never add competing routes. Approved partial migration may replace only selected sections and remove their superseded routing together, preserving bases and resources. If legacy Python guidance lacks actionable checks, read python.md before dependent execution, report the gap and offer a minimal repair; no unsafe fallback or forced migration.

## Persistence and recovery

Git is optional; the agent's workspace identity and resource ownership do not depend on Git, a remote or a harness. Ordinary setup, retrieval, maintenance and continuation do not initialize, reconfigure or migrate Git or backups. On an explicit request to help establish persistence, repair instruction loading or recover an agent, inspect and propose only the relevant changes. Assistance can stop at a recommendation or a ready-to-use configuration; apply approved changes when authorized. Obtain one scoped approval for the proposed Git boundary/initialization, tracking policy, instruction materialization or harness configuration and recovery changes as applicable (an exact approved request counts). Staging, committing, pushing, external transfer, history repair, destructive actions, backup configuration and skill installation retain their separate permissions.

**Preferred layout:** use a dedicated human-selected context workspace independent of managed codebases. Where Git is approved, the workspace root itself is the context Git repository, with tracked AGENTS.md and approved root-level context directories; no extra .work-context/ wrapper. Use repos/ for new managed checkouts by default, never track those repositories or gitlinks in context Git. External registered checkouts are supported. Separate unrelated products by workspace by default; employer-approved storage only. Folder separation is not a security sandbox. Keep context on its own shared ref (normally main), verify freshness/publication independently of application branch and reconcile concurrent edits; local-only changes are not available remotely. Preserve established layouts until specifically approved migration. Use a default-deny allowlist for approved durable resources. Independent nested or external project repositories retain their own Git roots, histories and instructions. Never stage a managed checkout in the context repository, even outside repos/. Verify actual eligible/index paths including nested overrides; a broad allowlist is not sufficient. Never infer context identity from application cwd or Git root. Never assume the workspace Git root is the intended project repo; check the actual root/common directory and branch/worktree before dependent Git actions. If root Git is inappropriate, use an existing local-only or separately tracked context boundary. A separately tracked instruction source with a root pointer, symlink or materialized copy is conditional on actual platform/harness support and approval, not a second default. Preserve the logical declaring workspace path base; verify resolution from the exposed entry point. Maintain one canonical editable instruction source, one managed block, and no independently edited projection. If a copy is necessary, compare content before authorized refresh, protect unintegrated edits, verify readback and report stale/conflicting copies before dependent use; do not silently overwrite, reconcile by timestamp, or add automatic synchronization.

**Explicit Git allowlist assistance:** confirm workspace ownership, confidentiality, existing Git root/index, nested repositories/worktrees, existing ignore rules (including nested overrides) and intended tracked paths using bounded inspection. Default to ignoring new content and re-including only reviewed paths. Illustrative starting rules, not a universal template:

    /*
    !/.gitignore
    !/AGENTS.md
    /repos/
    /.agent-builder/

Adapt to approved resources; unignore required parents and constrain descendants separately. Check legacy `.agents/` exclusions and actual eligible files before claiming package coverage. Allowlist only reviewed durable context, skills, scripts and recipes/pins/locks. Exclude independent checkouts, credentials, secrets, sensitive runtime state, virtual environments, caches, logs and generated outputs; exclude raw originals and archive material by default. Local retention, Git history and remote transfer are distinct decisions; confidentiality restrictions govern each, including guidance and derived records. Private remotes are not automatic authorization.

Before applying an approved change, reread and preserve compatible ignore rules and unrelated settings. Check existing tracked/staged paths with `git ls-files` and status; inspect representative permitted and denied paths with `git check-ignore -v` (use `--no-index` when diagnosing tracked paths) and preview candidates using `git status --short --untracked-files=all` / `git add --dry-run` within the confirmed root. Verify nested repositories remain independent and excluded from parent tracking. Ignore rules do not untrack files, prevent forced staging, or enforce access control. Do not use forced staging or destructive clean/reset, implicitly remove tracked paths, rewrite history or expose sensitive contents in output; report already-tracked or historically exposed material and obtain separate remediation authorization. Review exact staged paths/content before any separately authorized commit or transfer. See [Git ignore rules](https://git-scm.com/docs/gitignore) and [check-ignore](https://git-scm.com/docs/git-check-ignore).

**Instruction loading and recovery:** confirm the actual installed harness/version and intended launch directory; use native workspace AGENTS.md discovery first. Launch from the selected workspace root when appropriate; do not assume ancestor discovery crosses nested Git roots or that existing sessions reload. If the harness cannot load the canonical entry point from the intended location, propose a supported explicit instruction reference or a minimal approved launch cue, preserving independent repository/harness instructions and trust controls; no duplicate full guidance, global overwrite or mandatory startup report. Verify actual fresh-session loading using available harness evidence and a representative harmless context-use probe (e.g. discover an existing task and its next permitted action without loading maintenance). Test relevant nested/external checkout entry if used; a printed path or manual read alone is not evidence of automatic loading or behavioral compliance.

On explicit recovery, verify workspace and approved local/remote source and revision. Protect unsaved or conflicting edits. Reconcile intervening changes and withdrawals before use; a backup cannot reinstate permission. Restore only authorized durable resources via native Git or approved storage. Re-establish workspace and external locators with original path bases. Verify access, authority, markers, links and actual entry-point use, including managed skill selection where relevant. Restore tools, access, checkouts and Python environments only through authorized owners; consult Operations or retained Environment records without transferring credentials or assuming configuration survives. No cache/transcript restoration or automatic backup. Report verified state, missing or unrecoverable content, permissions, untested routes and next safe repair; preserve independent successes and retry only gaps.
