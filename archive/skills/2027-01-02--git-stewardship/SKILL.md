---
name: git-stewardship
description: >
  Use when starting or resuming work that depends on a live Git branch,
  when finishing repository changes, or for pull, branch status, commit,
  or push requests. Check freshness, handle authorized Git updates and
  delivery, resolve missing delivery decisions, and verify where the result landed.
disable-model-invocation: false
---

# Git Stewardship

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

Own routine Git from the first relevant freshness check through verified
delivery. Use `git-workflow` for consequential delivery choices or managed
review, not for ordinary mechanics or a straightforward permission question.
A bare invocation requests active stewardship, including recovery of missed
routine delivery, not merely a status report. Inspect the intended checkout,
finish what is authorized, or offer the specific next decision needed. Honor
an explicit status-only or local-only request; bare invocation is not a write
grant.

## Before meaningful work

- Identify the intended repository, checkout and working ref. Check actual
  HEAD, working/index state and unfinished operations as relevant. Context and
  code may be separate repositories; resolve them independently. Use Agent
  Builder Retrieve only when relevant project, task or authority context is
  missing.
- Check the exact relevant remote ref(s) when work depends on current state.
  Reuse sufficiently current evidence for that checkout and ref. Cached
  tracking refs, a clean tree or generic startup success alone do not establish
  freshness. If the tracking mapping omits a needed branch, query or fetch the
  exact ref without changing configuration. A fixed snapshot or unrelated task
  needs no remote probe. For read-only status, use a non-mutating remote read
  if needed and leave local files, branch and refs alone.
- On an agreed live branch, fetch and safely fast-forward to the expected
  upstream as routine preparation where authorized and policy allows. Preserve
  local work and ignored files; no implicit autostash, branch change or
  revision rewrite. A newer base alone is not a reason to update a feature
  branch. Recheck material changes to applicable instructions after moving.
- Before substantial work, tell the human the actual repo/ref, relevant
  freshness or incoming changes, and known delivery target. Distinguish
  fetched from integrated, and stale or unverified from current. A remote-only
  reader/writer has a repo/ref, not a local checkout.

## Reconcile and deliver

Preserve other writers' work. For dirty overlap or divergence, compare the
base, actual staged/working changes and live remote. Preserve unique intent
and verify the combined result. Resolve routine issues from evidence and ask
only about unresolved meaning, ownership or authority. Read [Git
operations](references/git-operations.md) for awkward checkout or ref state,
guarded publication, authorized worktrees or branch cleanup.

Scope comes from the current request or an applicable, verified grant.
Editing, committing, pushing and integrating are distinct effects. A commit
request doesn't grant push; a push request for existing commits doesn't grant
staging or committing dirty files. Recover the applicable approval or current
standing grant when delivery is expected. Resolve a missing delivery decision
at the earliest useful point; do safe independent work while blocked. When
the route already authorizes commit and push, handle both without a reminder.
Verify the work to the standard of its destination.

## Make the next action easy

Own actionable findings through resolution, not just disclosure. If intended
work is unpublished and delivery is safe but needs an approval, identify the
outgoing commits or scoped changes, exact repo/ref, relevant effects and the
recommended next action. Ask for the missing authority rather than waiting for
the human to translate an ahead/dirty status into a Git command. For example,
a clean `main` one reviewed commit ahead can offer **Push this commit to
origin/main (recommended)** or **Keep it local for now**. If the target,
contents or effects are uncertain, resolve the consequential ambiguity first.

Prefer a native selectable question when a finite choice would save the human
work. Discover available interactive question tools, use their actual schema,
allow free response where supported, and give a concise plain-text choice if
no suitable tool works. Do not load Grilling just to ask a routine permission
question. Ask only about the unresolved decision, recommend the safest useful
route, and avoid redundant questions or reconfirmation of already granted
scope. A declined, deferred or explicitly read-only outcome stays unchanged;
finish the authorized action and verify its result once the choice is made.

## Verify publication

Before publishing, inspect the scope in the index and **all** outgoing
changes. Keep unrelated work and secrets out, respect hooks and protections, and
account for CI, cost, visibility and deployment effects. Push the reviewed
commit to the exact authorized ref at the verified push destination; exclude
other refs and incidental pushes. Use a non-forced update and an exact ref
guard if required. If rejected, interrupted or uncertain, check the destination
before retrying. Confirm the commit is the live tip or verified reachable there.

For remote-only writes, use a supported connector and the guard the operation
requires; verify the actual ref after writing. When context is involved, the
existing Agent Builder Sync procedure owns requested edits, task/index
reconciliation and guarded saves. Neither delivery nor handoff triggers
context maintenance. Verify intended content at the context ref if its
publication was authorized.

At useful checkpoints and finish, give the actual destination and an
inspectable host commit or review link, or clearly say why verification or
publication is missing. Report material local residue and verification gaps.
Local commit, remote push, merge and deployment are separate outcomes.
