# Task: Provision an on-demand OpenCode Sprite and harden Agent Builder

**File:** `tasks/2026-11/sprite-workspace/2026-11-29--provision-opencode-sprite-and-harden-agent-builder.md`
**Created:** 2026-11-29
**Last Updated:** 2026-12-06
**Priority:** Later
**Status:** On Hold

**Goal:** Enable the human to develop personal projects (first pilot: TripVerge) from Android and laptop against one persistent remote agent workspace, with the laptop switched off when desired, minimal supervision, reproducible setup, and scale-to-zero idle compute.

**Deliverables (exactly two):**
1. Working OpenCode + Sprite personal cloud development setup, with a small private Git-backed provisioning repository, reproducible scripts/configuration, secure remote access, documented recovery, and demonstrated end-to-end use.
2. Evidence-driven improvements to canonical Agent Builder addressing weaknesses that prevent effective operation in such environments with limited human supervision. Preserve portable, harness-independent behavior; don't bake Sprite or TripVerge into the skill.

**Success Bar:** Secure mobile access with laptop off; manually wake on demand (automatic optional); no idle always-on compute; work continues safely when client disconnects; persistent workspace/session recovery; laptop can access same sessions and frontend previews; actual authenticated project tooling works; provisioning is repeatable and non-destructive; observed Agent Builder gaps are evaluated, scoped fixes approved, implemented and verified, or explicitly deferred with rationale.

**Chosen Direction:** Accepted design constraints and separation below. Exact connection and lifecycle implementation remain experimental.
**Current State:** Workspace infrastructure delivery now lives in [agent-workspace-infra](https://github.com/chingfhen/agent-workspace-infra); [PR #5](https://github.com/chingfhen/agent-workspace-infra/pull/5) merged and regression CI passed. Human reports working prior Mobile reconnection and explicitly closes the infrastructure implementation initiative; new rollout and residual runtime validation remain tracked in that repository. Agent Core Git trust and context-continuity problem now owned by the [existing trustworthy Git task](../../2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md). Broader Agent Builder improvement is not claimed complete.
**Next Action:** On human request, resume only genuinely remaining Agent Builder-specific improvement from actual workspace evidence; use the linked Git-trust task for Git/continuation concerns, and infra tasks for runtime rollout. Do not repeat old provisioning or create a new Sprite merely to resume this historical task.
**Blockers:** New live rollout, security/billing/recovery evidence are owned by infra; any further Agent Builder changes need concrete observations and explicit skill-edit approval.

## Permission boundary

The human approved the direction, two deliverables, small Git-backed provisioning codebase, scale-to-zero requirement, manual wake-up and preference for private Sprite + on-demand secure tunnel if direct private access fails. This task save is authorized. No authorization yet to create a repository or branch, incur cloud charges, deploy a Sprite, provision resources, change security settings, move private context, launch delegated workers, publish code, or edit production skills. Present one scoped implementation/experiment proposal and obtain required approvals; don't repeatedly ask for already-settled design decisions. Respect Agent Core steward and Git Workflow gates. No employer resources or credentials in this personal cloud workspace. Never store secrets, tokens, secret-bearing URLs or raw auth output in Git, task files, logs or chat. Use scoped access and secure login mechanisms. Treat prior documentation claims as hypotheses until current interfaces and runtime evidence establish them.

## Accepted design and rationale

- One personal Sprite as a canonical active cloud development workspace for multiple personal projects; phone and laptop are clients of the same agent environment. Git remains portable source of truth for approved durable context and project code. Avoid separate competing live checkouts, automatic sync and unapproved overwrites; preserve local uncommitted work before any move.
- Persistent storage and compute lifecycle are separate. Idle compute must scale to zero; residual storage charges are acceptable in principle but budget/cost must be established with the human. Manual wake from Android is explicitly acceptable. Always-on compute/tunnel is not acceptable. Active work is allowed to consume compute, including after phone disconnect, within approved scope/budget.
- Prior custom execution platform remains retired/deferred: no queue, dispatcher, KB synthesis worker, orchestration service, scheduler, custom agent dashboard or broad background executor. Managed offerings such as Dots may supersede hosting later; don't wait for them or design for hypothetical migration. This initiative is a direct interactive developer workspace.
- Use native Sprite CLI/API/services and OpenCode server/mobile/web first. Prefer simple scripts/config over Terraform or CI/CD for one workspace. A manually invoked GitHub Actions workflow may be useful for wake-up; no automatic deployment on each push. No custom gateway, Azure Function or lifecycle plugin unless a demonstrated need justifies it.
- Private Sprite is the approved fallback security boundary. First test native authenticated HTTPS with OpenCode custom URL pairing. If incompatible, use a simple separately authenticated wake-up action and on-demand secure tunnel. Do not make endpoint public, disable authentication or broaden access to solve integration friction without separate human security decision.
- Maximize automated, idempotent provisioning and minimize human involvement. Human handles necessary approvals/authentication; agent diagnoses, initiates permitted repair, preserves progress and continues unaffected work.
- Infrastructure and agent/project context have distinct owners; improve Agent Builder through actual setup/use evidence, not speculative redesign.

## Deliverable 1 — provisioning and workspace

### Proposed repository and ownership

Tentative private repository name `agent-workspace-infra` (confirm identity/location with human before creation). Illustrative minimum files: README, provision.sh (local entry point/create-or-find Sprite), bootstrap.sh (inside Sprite), verify.sh, non-secret OpenCode configuration, conditional start/stop helpers. Executor owns routine layout details; do not create placeholder files or layers without need. Keep commands/version requirements explicit, preserve existing configuration and pin/test versions when beneficial. Re-running provisioning must repair missing components safely; never silently delete/recreate Sprite, overwrite unknown user files, reset repository state, revoke credentials or install over working incompatible versions. Distinguish provision, repair/update and destructive rebuild; test repeat run and failure recovery. Keep secrets separate from versioned files.

| Generic provisioning owns | Agent Builder / project owners own |
| --- | --- |
| Create/discover Sprite, baseline OS/runtime/tools, OpenCode installation and non-secret baseline server settings, secure access and service lifecycle | Human-selected workspace identity, canonical AGENTS.md, approved durable context restoration and project registration |
| Common Git, CLI/runtime utilities, Node/Python/uv, Docker engine where feasible, common browser/test prerequisites as justified | Project-declared dependencies, lockfiles, build/test/deployment procedures, expected capabilities and account/project scope |
| Agent Core installation and selected OpenCode sync bootstrap (not hand-copying skills) | Actual skill use, resource routing, Python purpose environments, approved environment access setup/repair knowledge, project MCP connections |
| Deterministic generic smoke tests, documented setup and recovery | Authenticated access to intended GitHub/Azure/Supabase/Vercel/model accounts, practical task verification, project-specific configs and secrets via approved methods |

Generic CLI installation can be in provisioning if useful across projects; tenant/project selection and credentials belong to agent/project onboarding. Use actual existing tools and official supported methods; no global mandatory inventory or duplicate ownership. Project-specific setup belongs in TripVerge docs/code or Agent Builder environment records, not hardcoded into generic infrastructure.

### Phase A: bounded connectivity/lifecycle proof (before investing in full automation)

1. Inspect existing Sprite account/workspace and current Sprite CLI/API, pricing/idle policies, native HTTPS authentication, services and task holds. Confirm actual OpenCode version, official Android client and compatible pairing/server interfaces; do not assume earlier version-specific claims or syntax. If reusing existing Sprite, inspect state and protect files; no deletion/reset.
2. With scoped approval, create or reuse one minimal Sprite via native CLI/API. Authenticate locally with supported methods; install the smallest compatible OpenCode server. Use least privilege, authenticated remote access and no broad public exposure.
3. Test direct private HTTPS first: can Android client supply required Sprite gateway authentication and OpenCode authentication without leaking credentials? Confirm native URL routing/port binding, TLS, reconnect and pairing expiry. Test actual Android app, not just curl. A successful HTTP request alone is not proof of mobile pairing. If private auth incompatible, document evidence and move to approved fallback.
4. Fallback: manual authenticated wake via provider-native API/CLI, preferably phone shortcut (Termux/Tasker if suitable) or manually triggered GitHub Actions using scoped secure secrets. Start native OpenCode service and on-demand secure tunnel, verify mobile pairing/address after restart, and shut down access when safe so no idle keepalive prevents sleep. Human can perform a separate start action; explicit stop is acceptable to investigate, but should minimize friction and never interrupt active work inadvertently. Azure Function/serverless gateway only if native routes fail and separately approved; no permanent wake service. Verify credentials aren't placed in URLs/chat/command logs.
5. Test lifecycle using representative workloads: cold wake with laptop off; session/file continuity after hibernation; phone disconnect during a harmless bounded agent task; actual completion; idle return to provider-reported sleeping state and no idle compute billing; repeated wake/reconnect; clean service restart. Check whether persistent HTTP/SSE/WebSocket connections, tunnel or development services inhibit hibernation. Don't infer idle billing from process state alone. Observe actual provider state/usage, recording elapsed idle behavior and charges when accessible.
6. Investigate native Sprite Tasks/hold API only if background tasks otherwise sleep prematurely. First test unmodified OpenCode. If necessary, propose smallest integration that holds compute during actual work, refreshes with bounded expiry, releases on completion/error/cancellation, and recovers after crashes without indefinite holds. Protect concurrent work; no custom scheduler. If idle scale-to-zero cannot be met securely/reliably, stop and present alternative hosts or revised approach; do not accept always-on by default.

### Phase B: reproducible provisioning

After Phase A proves a viable route, implement scripts around demonstrated commands (not speculative IaC). Install only missing baseline tools, validate versions and service configuration, document provider-specific prerequisites and user steps, and use native lifecycle facilities. Check Docker with an actual benign container run, daemon lifecycle and security requirements; if unavailable, assess project-approved alternatives such as remote builds without claiming parity. Confirm generic health, repeated provisioning safety, partial failure recovery and no credential leakage. Verify existing state survives updates.

### Phase C: Agent Builder recovery and TripVerge pilot

- Restore only approved personal workspace/context sources with their actual Git boundaries, canonical instruction source and path bases. Inspect existing local and remote state before moving anything; do not assume every file is remotely backed up. Agent Core fixed checkout is `~/.agent-core`; use `agent-core sync --harness opencode` after establishing a supported Linux launcher/install method. Current operating manual is Windows-oriented; inspect canonical implementation before deciding whether Linux support needs a separate approved fix. No manual copies of managed skills.
- Verify OpenCode actually discovers Agent Builder and canonical AGENTS.md in a fresh session, including a representative nested project repo. Use a harmless context-discovery/next-action probe without manually reminding agent of the instructions. Preserve repository-specific guidance and human permission gates.
- Register/restore TripVerge and expected capabilities from its actual docs, configuration and environment records. Relevant likely baseline: Git/GitHub, Azure CLI/MCP (FastAPI/Azure Container Apps), Supabase CLI/MCP, Vercel CLI (Next.js), Docker if needed, Python/uv, Node package tooling, Playwright, web research and model providers. Discover actual requirements; do not hardcode obsolete stack assumptions. Verify intended account/tenant/subscription/project and least-invasive read operations. Test actual tool use, not just installations. No production deploy or database write without scoped authority.
- Headless auth: prefer supported device-code/browser/OAuth or secure scoped service credentials as appropriate; verify current vendor support. Agent can initiate supported login and give human precise action, then verify and resume. Azure CLI presence or `az account show` alone does not prove intended resource access; check the selected target with safe read. Consider native Sprite connectors only if compatible/necessary; no secret migration by default.
- Laptop: connect to same OpenCode session and remote workspace; test native port forwarding (prior proposed command `sprite proxy 3000`, recheck syntax) for real TripVerge frontend and browser DevTools. Ensure remote dev server lifecycle doesn't keep idle compute running. Phone: test real feature discussion/implementation and approval workflow with laptop off. Use an authorized real small TripVerge task for end-to-end development, tests and review; deployment capability can be demonstrated read-only or via approved nonproduction deployment.
- Recovery: document how to reconnect after failure, re-run provisioning, restore authorized context, reauthenticate and resume durable task; distinguish session storage from Git-backed recovery. Do not promise recovery of uncommitted/unbacked state.

### Verification ownership

Use deterministic scripts for installed versions, server health, Docker run, safe connectivity and scoped account/resource probes; agent tasks for actual MCP discoverability/use, instruction loading, context navigation, correct permissions and autonomous diagnosis. Script success is not agent compliance; tool presence is not authorization. Record actual results and costs versus expected outcomes. Human participates in real Android/laptop and authentication checks.

## Deliverable 2 — Agent Builder effectiveness with limited supervision

Current source `skills/agent-builder/SKILL.md` and `references/environment.md` already cover expected external access, safe discovery, repair, authentication and durable setup/use knowledge; environment explicitly does not provision general runtime. Existing root owns setup/recovery and fresh-session instruction verification; Python and scripts have separate owners. Preserve these contracts unless explicit approved design change. Do not create replacement module, generic mandatory preflight, health dashboard, parallel task tracker or secret vault.

During Phase A–C and actual usage, identify concrete friction, evidence and ownership:
- Missing generic runtime dependencies versus project-specific tools: where to install, discover and safely repair; avoid repeating transient setup.
- Missing or expired auth: distinguish absent tool/config/auth/permission/wrong target/connectivity/harness; initiate authorized supported login, request only specific human step, checkpoint and resume interrupted work; continue independent tasks.
- Insufficient autonomy: scoped routine setup/repair permissions, independent checks, avoid redundant requests while preserving human gates on cost, grants, security, publication and production changes.
- Interrupted task or service restart: durable task/context recovery, actual session state, no duplicate execution or stale imperatives.
- Fresh session skill/guidance discovery and capability routing on Linux, nested repos and mobile-driven usage.
- Deterministic verification versus agent-level behavioral verification and meaningful receipts.
- Portability: generalize useful lessons across laptop, Sprite and future managed harnesses; don't turn one provider's setup into universal behavior.

Classify each observed weakness as provisioning code, project-owned setup/docs, workspace context/environment knowledge, Agent Core bootstrap/distribution, or actual Agent Builder skill defect. Fix at the appropriate owner rather than adding a skill rule for every failure. Propose minimal targeted skill improvements with evidence, success scenarios, regressions to avoid and explicit human approval before editing production skills. Read current Skill Design Guide and affected references. Verify source changes, selected-harness publication and fresh-session adoption separately. Record meaningful no-change outcomes and any deferred gaps with rationale. No redesign for its own sake.

## Acceptance checklist

- [ ] Private secure connection established on actual Android client, laptop off; documented phone wake procedure.
- [ ] Provider reports sleeping/zero compute usage when idle (storage cost separately recorded); repeated wake/reconnect works and no indefinite tunnel/hold.
- [ ] Disconnected active agent task finishes safely; sessions/files persist through sleep/wake, and failure/cancellation doesn't leave permanent compute holds.
- [ ] Small approved private Git-backed provisioning repo implements reproducible native setup; rerun and partial repair verified without destructive changes, secrets or unnecessary installs.
- [ ] Generic runtime/dev tools verified including actual Docker use or explicitly approved alternative; authorized intended project access demonstrated, not merely CLI presence.
- [ ] Agent Core OpenCode publication and Agent Builder fresh-session instruction/context use verified, including nested repo where applicable.
- [ ] Real TripVerge workflow from phone and laptop; same workspace/session, remote frontend preview and tests; actual project capability/permission evidence.
- [ ] Documented setup/recovery, human auth steps and observed costs; portability and personal/employer boundary preserved.
- [ ] Evidence-based Agent Builder gap assessment and approved fixes verified, or explicit reason for no change/defer; no unrelated skill changes.
- [ ] Task and index reconciled at checkpoints; close only after required outcomes verified or explicitly waived.

## Resume context

Read before next action:
- `AGENTS.md` — steward rules, explicit task/skill edits and distribution boundaries.
- `skills/agent-builder/SKILL.md`, `references/tasks.md` and `references/environment.md` under that skill — task continuation, environment, scope and permissions.
- `docs/agent-builder-design.md` and `docs/workspace-configuration.md` — accepted agent context architecture; preserve existing ownership.
- `docs/agent-core-operating-manual.md` — fixed checkout and explicit OpenCode sync; check actual Linux support.
- `skills/technical-design/SKILL.md` and its Explore reference — compare only materially unresolved connectivity/lifecycle options.
- Prior deferred task `tasks/2026-11/task-execution-service/2026-11-05__design-trustworthy-cross-project-executor.md` — historical context only; do not resume its queue/dispatch/KB synthesis design.

Conditional: read actual relevant TripVerge docs/KB and approved work-context locators before onboarding; read `docs/skill-design-guide.md` and applicable current references before proposing skill changes; use current Git Workflow for branch/publication gates. Check official Sprite and OpenCode documentation (start from https://sprites.dev/ and https://opencode.ai/) and actual versions for API, services, sleep semantics, mobile pairing/auth and pricing. Previous conversational commands/capabilities are candidates, not runtime-verified evidence. Keep required source access explicit; do not substitute guessed private context.

**Delegation decision:** Defer until connectivity/security proof and implementation scope are settled. Initial planning/probe is cohesive main-agent work. No worker approval recorded. If later preparing substantial separable implementation, use current delegate-implementation skill and obtain required approval.

## Continuation guidance

Begin by explaining the exact minimal experiment and human prerequisites in plain language, including what runs on laptop versus Sprite, where authentication happens, how manual wake and safe shutdown work, and what observations distinguish candidate routes. Human wants confidence to execute the plan. Don't repeat general design discussion or ask whether manual wake is acceptable. Do not provision until necessary authorization is confirmed. Checkpoint this single task as evidence accumulates rather than creating separate speculative initiatives.
