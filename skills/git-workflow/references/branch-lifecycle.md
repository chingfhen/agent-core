# Branch lifecycle

Read before creating, adopting, switching to a different or retiring a branch,
or choosing a starting point for detached/unborn HEAD. The root owns route
approval and prohibits new worktrees. Do not use a branch change to discard
unrelated work or create a separate checkout for convenience.

## Create or resume

Inspect exact Git root, HEAD, index, working tree, unfinished operations,
relevant worktree registrations and live remote refs. Confirm no competing
writer; a clean tree is not exclusion. Validate approved branch names with
`git check-ref-format refs/heads/<branch>`; confirm no conflicting local/remote
branch and use the repository convention or a recognizable slug. Determine the
base from observed revision. A new branch needs human-approved scope, base,
destination and effects; another person's branch requires inspection of actual
history, ownership and an explicit adoption decision, not just its name.

- From an approved observed base: `git switch --no-track -c <branch> <base-sha>`.
- For an existing branch inspect history and working state before switching.
  For a remote-only branch inspect the exact remote/tracking ref, then create
  the approved tracking branch without overwriting an existing one. Check
  both histories and scoped changes; don't silently switch branches.
- Verify actual checkout/HEAD after switching. If the branch is checked out
  elsewhere or state is unsafe, preserve and report the blocker. Do not use
  `git worktree add`, force, stash/reset, a second writer or a new clone as an
  implicit workaround. New worktree creation and existing worktree retirement
  are deferred, not agent-owned cleanup.
- If same-branch divergence, target advance, dirty overlap or unfinished
  operation arises, read [reconcile and recover](reconcile-and-recover.md).
  A newer target alone does not require updating a feature branch.

## Retire

Branch retirement needs specific approval (may be agreed upfront), verified
integration for the actual merge strategy or otherwise approved durable
preservation, no active writer, no checked-out worktree using the branch, and
surviving continuation. Closing an unmerged PR is not deletion permission.
Preserve every needed commit and task link before deletion.

Confirm exact old ref and history; a squash/rebase merge may not establish
ordinary ancestry. Require a supported atomic compare-and-delete for the local
ref and provider expected-old-ref guard or permitted exact deletion lease for
the remote. No unguarded deletion, force deletion, automatic pruning, checkout
removal or rewrite. If a guard, authority or recovery condition is missing,
keep the branch and report the blocker. Verify the exact approved refs are
absent afterward; no broad cleanup.
