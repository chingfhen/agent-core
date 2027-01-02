# Reconcile and recover

Read for divergence, overlapping changes, a failed or ambiguous Git operation,
unresolved merge/rebase/cherry-pick, unexpected checkout/ref/worktree or an
explicit request to resolve conflicts. Preserve unique work; own safe recovery
mechanics and ask only about unresolved intent, scope or authority. No new
worktrees or worktree cleanup.

## Establish actual state

```text
git rev-parse --show-toplevel
git status --short --branch
git branch --show-current
git rev-parse HEAD
git remote get-url <remote>
git remote get-url --push --all <remote>
git worktree list --porcelain
git diff
git diff --cached
git log --oneline <target-ref>..HEAD
```

Resolve the actual Git root/worktree and remote identity, not merely the name
`origin`. Inspect relevant config when multiple push URLs, refspecs, hooks or
submodules could change the operation.
Resolve or safely preserve any unfinished Git operation before new mutation.
An unborn/detached HEAD needs an explicit starting-point decision. A clean status
does not prove exclusive access: honor known concurrent writers and recheck HEAD
and changes before mutation. Do not invent a global locking system.

Use `git ls-remote --exit-code <remote> refs/heads/<branch>` to inspect the exact
remote head without changing local refs. With permission to fetch and when commit
objects are needed, use an explicit branch refspec if the tracking mapping omits
it, e.g. `git fetch --no-tags --no-recurse-submodules <remote> refs/heads/<branch>`.
Fetch does not update the working branch. Use the observed SHA rather than a
cached tracking ref or assuming `FETCH_HEAD` still belongs to your fetch. Do not
change tracking configuration just to inspect a missing branch.
Local-only work on another machine cannot be found by searching this machine.


Compare the common base, both histories and actual staged/working changes
(`git rev-list --left-right --count <remote>...<local>`, logs each way, diffs).
Distinguish same-branch divergence from updating a feature with its target.
A safe authorized fast-forward may use
`git merge --ff-only --no-autostash --no-overwrite-ignore <observed-sha>`.
When an approved target update is necessary, use a permitted history-preserving
strategy, verify combined intent and relevant checks. Do not assume a textual
conflict-free merge preserves meaning. Preserve recovery material in approved
storage before retiring superseded edits; compare actual task meaning first and
derive the index via Sync if authorized.

Never blind stash/reset, rebase, force-push, overwrite ignored material, choose
ours/theirs or switch destinations for convenience. If actual intent, ownership,
writer exclusion or authority is uncertain, stop affected mutation and ask the
smallest meaningful question. Protect other staged changes; don't restage or
commit them. A detached checkout/worktree is not disposable. Inspect relevant
existing worktree state only; no automatic removal or pruning.

## Failed or ambiguous publication

Inspect the index before staging. Use `git add -- <scoped-paths>` or selected
hunks, then inspect `git diff --cached` and `git diff --cached --check`. If unrelated
staged content cannot be safely excluded without disturbing someone else's work,
stop the commit and ask. Do not bypass hooks or create empty commits.

Before push, compare the target diff (`git diff <target-ref>...HEAD`) and outgoing
commits. If the remote branch exists, inspect everything in `<remote-branch>..HEAD`,
not just the last commit. For a first push, inspect all history newly published
relative to the approved base/target; check for unintended secrets/artifacts.

Use the verified source SHA and exact ref. For a remote with one verified push
destination, an example scoped non-forced update and readback are:

```text
git push --no-mirror --no-follow-tags --recurse-submodules=no <remote> <reviewed-sha>:refs/heads/<approved-branch>
git ls-remote --exit-code <verified-push-destination> refs/heads/<approved-branch>
```

Recheck the local branch/HEAD immediately before push. Never rely on implicit
upstream configuration to select the write destination. Read back the actual push
destination, not the remote name's potentially different fetch URL. If multiple
push URLs exist, each destination needs authorization and independent readback;
do not silently publish to additional repositories. Use secure existing transport
configuration without exposing credential-bearing URLs. Prevent configured
effects outside scope, including unintended push options. Check readback against
the intended SHA or confirm ancestry if the remote has advanced. An ordinary
fast-forward check does not enforce exact expected-head equality or expected
absence on branch creation. Use a supported exact guard if required, or defer
the write. On a rejected or uncertain push, inspect remote state before
retrying; don't retry with force or change the destination.

If a push or PR creation/readiness operation failed or timed out, inspect live
destination/request before retrying. A request may have succeeded despite the
error. Preserve valid commits and report the exact unresolved step; do not
repeat a mutation blindly, force or bypass protections. For branch deletion
read [branch lifecycle](branch-lifecycle.md); for host operations use
[review and integration](review-and-integration.md).
