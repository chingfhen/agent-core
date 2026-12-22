---
title: Git Workflow — Stewardship and Delivery Framework
description: Intended cross-harness framework for routine Git stewardship, human-controlled delivery, mobile-friendly observability, and authorized continuity.
updated: 2026-12-22
---

# Git Workflow — Stewardship and Delivery Framework

**Status: implemented in canonical source.** The
[Git Stewardship](../skills/git-stewardship/SKILL.md) and
[Git Workflow](../skills/git-workflow/SKILL.md) packages define actual behavior.
Source, harness publication and model behavior are separate. The
[older contract](git-workflow-design.md) is historical. This framework grants
no standing permission.

The agent owns routine Git from the first relevant freshness check through
verified delivery. The human should be able to tell from a phone what the agent
is working from, what reached the agreed destination, and what still needs a
decision, then continue elsewhere without looking up a branch or PR number.

## Ownership and activation

| Owner | Contract |
| --- | --- |
| **Git Stewardship** (`git-stewardship`, new) | Own task-relevant Git state and routine reconciliation, commits, pushes and evidence. Handle ordinary direct delivery end to end, including proactive selectable resolution of a straightforward missing permission. |
| **Git Workflow** (`git-workflow`) | Establish a consequential delivery arrangement, recover one when it materially changes, or manage a branch-to-review and integration lifecycle. Connect explicitly requested continuation to Agent Builder. |
| **Agent Builder Retrieve** | Resolve missing workspace, task and authority context for the next action. Reuse adequate context; an exact target with clear instructions needs no task search. |
| **Agent Builder Sync** | Own requested durable context and permission maintenance, including task meaning, navigation and guarded saves. Use at an explicit save boundary. Git delivery verifies publication at the separately authorized destination. |
| **Agent Workspace Infra** | Own inventory, lifecycle, and deterministic readiness/sync helpers. Its results are evidence scoped to checkouts, refs and time. It cannot decide what to commit, reconcile intent or grant publication permission. |

The skills are independent entry points, not a chain. Stewardship owns the
specialist Git mechanics; Workflow can use ordinary Git directly and consult
Stewardship only when those mechanics are needed. A PR-first request can start in
Workflow. A known route, or a routine question such as “May I push this docs
change to `main`?”, needs no Workflow, Retrieve, Sync, or Grilling load merely
to proceed. Reuse checks and task context already in the conversation. No
generic orchestration, shared agreement format, or rule requiring both loads.

Match the exact skill IDs to the human-facing names. On OpenCode V2, use
`@git-stewardship` and `@git-workflow` once the new packages are installed.
“Use Git Workflow” remains a natural-language cue. `git-branch-to-review`
is the existing skill ID until rollout. The broader skill needs a name
that covers direct and branch-only delivery as well as PR/MR review.
A bare Stewardship invocation requests active inspection and recovery of
outstanding intended delivery, not a passive status-only response. Complete
what is authorized or offer the concrete missing decision. A cue repairs
missed inspection, delivery or routing within existing authority; naming a
skill alone doesn't authorize Git/host writes or saving. Explicit read-only
and local-only boundaries remain binding.
Descriptions advertise jobs; they cannot guarantee selection. No new AGENTS.md
activation block, hook, or config change. Honor existing repository guidance,
including stricter explicit-invocation, task-write and merge requirements.

## Default delivery and authority

- Reuse a current instruction or applicable route and grant. Choose the simplest
  permitted outcome: direct for small work with a known safe target, review for
  changes needing review, branch-only when the branch is the requested result.
  Neither `main` nor a PR is a universal default. A plain edit request without
  publication authority can proceed locally on a suitable checkout; surface the
  delivery gap early if it matters. If a decision affects the base or where edits
  are safe, resolve it before editing. Local-only and read-only requests stay in
  that scope.
- When the delivery already authorizes commitment and publication, do both at
  completion and at useful, suitably scoped checkpoints. No second “push it”
  instruction. A push request for existing commits does not authorize committing
  dirty files; a commit request does not authorize a push. Verify the work to
  the standard of its destination; a draft checkpoint needn't be ready for
  direct delivery. Account for actual CI, previews, audience, cost and
  deployment effects; even a draft or private repository can have external
  effects. Applicable protections prevail.
- Route preferences live with project policy; standing permission lives at its
  [confirmed current owner](../skills/agent-builder-sync/references/behaviors.md).
  Recheck an applicable grant before reliance and stop on withdrawal or material
  uncertainty. A task can record a specific actual approval with provenance and
  scope; a plan, branch name, PR comment, technical access or past success cannot
  grant or restore authority. Do not promote an exception into a lasting default.
  A new lasting grant or permission store uses existing Agent Builder rules
  only on explicit request; nothing to initialize during ordinary Git work.
- Agent Core approved personal capability implementation is a project-specific
  example: its [steward contract](../AGENTS.md) owns canonical source, manifest,
  catalogue and distribution readiness; its [standing permission owner](../permissions.md)
  establishes the narrow approved route to `main`. Do not apply this grant to
  other repositories or to unapproved skill changes, live adoption or task saves.

## Git Stewardship — intended skill contract

**Description direction:** “Use when starting or resuming work that depends on
a live Git branch, when finishing repository changes, or for pull, branch
status, commit or push requests. Check freshness, handle authorized updates
and delivery, and show where the result actually landed.”

**Before meaningful work.** Identify the actual repository, checkout and
working ref and, where known, destination. Inspect the working tree, index and
unfinished operations as relevant. Check only the remote refs needed for this
work: the branch's own upstream, any relevant base, and the actual push target
when they differ. One relevant observation suffices for the same work until a
meaningful change, interruption or publication boundary warrants a recheck.
A fixed snapshot, local-only explanation or unrelated task needs no remote
probe. Cached tracking refs, a clean tree and generic Start success alone
cannot establish freshness. Reuse a recent verified result if it covers the
exact checkout/ref and still answers the question. Narrow fetch mappings can
hide feature branches: query or fetch the exact ref for this operation, without
rewriting persistent config. For inspection-only, do not change branch, files
or refs; use a remote read without fetch when current remote state is needed.

On an agreed live branch, fetching and safely fast-forwarding to its expected
upstream are routine preparation for authorized execution where policy allows;
no separate pull reminder. This does not authorize switching to a different
branch, updating a pinned snapshot, or stepping over unknown work. Use the
observed revision; prevent incidental autostash and overwriting ignored files.
A newer target does not by itself require merging it into a feature branch.
Refresh applicable instructions when changing checkout or revision if they
changed. Before substantial work, give a short update: actual repo/ref,
freshness and any material received change, and intended destination when
known. Say “fetched, not integrated,” “remote ref only,” or “freshness
unverified” when that is what the evidence supports. A scoped access failure
blocks only work depending on the missing state.

**When Git state conflicts.** Reuse [guarded Git
operations](../skills/git-stewardship/references/git-operations.md).
Compare the common base, both relevant histories and actual staged/working
changes. Distinguish working-tree overlap, divergence on the *same branch*,
and base-to-feature updates. Choose safe history-preserving reconciliation
where allowed; verify combined intent, even when Git finds no conflict
markers. If shared activity, unrelated staged changes or unknown ignored or
untracked files make the affected mutation unsafe, preserve them and narrow or
stop that action. A clean status, Infra lock or native worktree listing does
not establish writer exclusion. Preserve recovery material within approved
storage before removing any superseded edit. Resolve routine conflicts from
evidence; escalate unresolved meaning, ownership, or authority. No blind
stash/reset, history rewrite, force, or newest-file-wins. If authorized context
edits overlap, Sync resolves task meaning first and derives only that task's
index entry; use its existing recovery rules.

**Proactive decision resolution.** An actionable ahead/dirty status is not a
satisfactory handoff when intended delivery remains unfinished. Recover the
applicable grant and finish scoped delivery automatically if authorized. If
an otherwise safe action needs permission, inspect and summarize the exact
outgoing work, repo/ref and relevant effects, and offer a native selectable
choice with a recommended action and a defer/local option. For example, on
bare Stewardship invocation with a clean main one reviewed commit ahead and
no covering grant, offer to push the identified commit to the verified main
or keep it local. Respect explicit read-only requests. Discover the supported
question tool; fall back to concise plain-text choices when needed. Do not
load Grilling or Workflow merely to ask this question, ask again after a
covering decision, or promote a choice into standing authority. For unclear
scope or consequences, resolve the meaningful ambiguity before offering an
unsafe write. See the shared [skill design preference](skill-design-guide.md#human-interaction-selectable-questions).

**At delivery.** Inspect the scoped index and all outgoing changes before
publishing, including earlier local commits. Keep unrelated work and
incidental refs or submodule pushes out; respect hooks and protections. Target
the verified push repository and exact ref, with the reviewed source commit,
even if fetch points elsewhere. For multiple push destinations, scope and
verify each separately or stop the affected push. Use non-forced updates;
where exact expected-head or expected-absent semantics are required, use a
supported guard or stop. A fresh read followed by an ancestry check is not an
exact guard against a rewind or branch creation race. After rejection,
timeout, or movement, inspect the destination before retrying. Read back the
actual ref: the intended commit must be its tip or verifiably reachable there.
For context, also verify the intended content and navigation at the effective
ref; ancestry alone doesn't prove a later edit kept them.

Use a host-provided link or the known host's canonical commit URL for the
verified revision. Report the agreed outcome, clickable evidence and any
material uncommitted/unpublished work or missing checks once, in the normal
response. If a link or verification is unavailable, say what is known.
Branch push, merge, deployment and passing checks are different facts.
Gather only evidence needed for the action; no per-command narration.

**Remote-only operation.** Use the actual repo/ref and supported trusted
connector; do not describe a remote write as a local pull or checkout. When an
authorized provider write combines save and publication, use the current source
and relevant guards, then read back the result. For context writes,
[Sync's remote procedure](../skills/agent-builder-sync/references/remote.md)
owns sequencing and guards, including task/index partial failure. A blob guard
does not protect the branch or a second file. If the available tool cannot
guarantee what the operation requires, return the precise gap; don't switch
destinations or claim equivalence.

## Git Workflow — intended skill contract

**Description direction:** “Use for an explicit Git Workflow request, a
consequential change to where or how work will be delivered, or to start,
resume, review, or integrate managed PR/MR work. Settle the delivery scope,
review boundary and any explicitly requested cross-session save.”

### Settle the route only when needed

Resolve the exact target and intended outcome from the request, applicable
policy and actual state. Use task-first or exact PR-first discovery as
appropriate; consult the other only as needed. A branch name, suffix, or
existing PR is a locator, not adoption authority. Prefer repository naming
conventions (otherwise a recognizable descriptive slug) and keep existing
names on resume. External branch adoption and worktrees retain their
explicit approval and recovery requirements; worktrees still require a
task-backed lifecycle. Native tool availability is not authorization.

A clear scoped request can settle the route in one turn. Ask only for the
remaining consequential choice: recommend the best permitted route, identify
destinations and effects, and use the client's selectable question with a
free-text option where supported. Offer only alternatives that change the
outcome. For example, offer **draft PR and publish the scoped continuation
task to context `main`**, **draft PR only** if allowed, or another response.
State the exact code repo/target and context repo/ref, and that review alone
does not merge. Never make a routine naming or Git-command decision a menu.

### Explicit saves through Agent Builder

An explicit compound request can ask for both Git delivery and a targeted
save, e.g. “Open a draft PR; update our existing task with this agreement and
publish that task and its affected index entry to context main.” A selection
with those terms is the same as clear free text. Use existing Sync and local
gates; no new Agent Builder trigger wording or production change is needed for
v1. Code permission, context editing and context publication are separate
effects even if the user authorizes them together.

- Save the agreement promptly when requested for meaningful continuation.
  Use existing task prose for objective, exact repo/ref/target, allowed
  effects, approval provenance, review/merge boundary and next action. A
  small standalone PR can rely on its review surface; propose a task for
  substantial cross-session work. Honor any existing task requirement.
- Update later evidence only on a current request or as an explicitly named
  remaining deliverable (e.g. record and publish the final PR link), after
  rechecking its scope and permission at that boundary. A vague “keep it
  synced,” task completion, pause, or bare handoff is no general save cue.
  No automatic task closure or grant creation.
- Keep context and app targets independent, even when they share a checkout.
  In a combined same-repo save, use one authorized scoped commit where safe;
  elsewhere verify each outcome independently. Perform the requested save and
  publication in dependency order, with no recursive route negotiation for
  the context commit. A protected or unavailable context ref does not redirect
  work to the app branch. Preserve partial results; use a permitted
  self-contained brief or declare a blocked remote handoff when the receiver
  cannot read needed content. On resume, Retrieve locates that content; Git
  verifies live state and the agent rechecks applicable authority.

### Managed review and integration

Reuse the [provider](../skills/git-workflow/references/providers.md)
and [review](../skills/git-workflow/references/review-presentation.md)
references. Use the PR/MR as the primary review surface; give purpose, scope,
material effects and checks/gaps tied to the revision. Link permitted
continuation context when useful. Draft a useful safe checkpoint for substantial
work if authorized; a small finished change can go straight to review. A title
prefix is not a provider-enforced draft. Review-only does not post, edit or
merge without the respective authority. Check for existing requests and read
back host state before retrying uncertain operations.

Review is the default stopping point. Integration needs explicit authorization
of the target, scope and conditions; that instruction can be upfront or
separate later, subject to stricter project rules. Review the actual head and
current target, require applicable checks/reviews and a provider expected-head
guard, and reassess approval when scope or effect materially changes. If the
target must be exact, a head guard alone is insufficient. No assumption of
queue/auto-merge or deployment authority. Verify actual merged state and
resulting revision. Branch cleanup remains explicitly scoped and conditional
on verified integration (including squash/rebase semantics), guarded refs,
no competing writer and surviving continuation. Preserve branches when a
guard or recovery condition is missing.

## Tooling and rollout boundaries

- Reuse native Git, existing provider/connector access and the existing
  Agent Core distribution. Local Git access, provider review permissions and
  client UI capabilities are independent. No new adapter, script, registry,
  task schema, telemetry, background workflow or automatic skill installation.
- On Sprite, renewal can skip maintenance, fresh Start can defer to fetch-only,
  and even a successful run can preserve a dirty/ahead/non-main checkout. The
  helper's manual push covers eligible **existing** feature commits; it does
  not replace authorized scoped publication or proof of the destination.
  Target the intended checkout, not a second copy with the same remote.
- New roots must be usable from their installed packages; no required reads
  from the source checkout, relative cross-skill imports or dependence on the
  optional memory CLI. Keep authority and success criteria near the trigger;
  put exceptional mechanics behind selective references. Preserve existing
  worktree, delete, provider and integration safeguards when refactoring.
- Coordinate the rename with existing exact-ID references, including
  TripVerge's. Reconcile those references through their owners with explicit
  approval, preserving their policy. If a shared installation would strand
  an affected workspace, defer that cutover. Account for Infra's Start-driven
  skill refresh before changing the shared manifest on main. Use the existing
  selected-harness retirement rules; no duplicate skill or assumed `@` alias.
- Validate a routine positive, an unrelated near miss, a managed review and
  a recovery/authority failure before claiming improvement. In OpenCode V2,
  native discovery, explicit `@ID`, correct installed source and actual outcome
  are separate checks. Mobile questions depend on client support; use plain
  text if unavailable. Don't add guidance or automation to compensate for a
  hypothetical selection failure. Reconsider the split only if representative
  use shows repeated joint loading or duplicate behavior.

See the [implementation task](../tasks/2026-12/agent-observability/2026-12-03--trustworthy-git-and-continuation.md)
for source changes, acceptance cases and evidence. Related contracts:
[Skill Design Guide](skill-design-guide.md), [Agent Builder](agent-builder-design.md),
[Workspace Infra](https://github.com/chingfhen/agent-workspace-infra/blob/main/README.md#phone-workflows),
[OpenCode skills](https://opencode.ai/docs/skills) and
[OpenCode tools](https://opencode.ai/docs/tools).
