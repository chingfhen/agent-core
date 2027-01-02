# GitHub review operations

Read only for actual GitHub PR/MR operations after the [review and integration](../review-and-integration.md) preflight. Check the available product/version and current supported commands before mutating.

When `gh` is available, inspect its version, host authentication, and scoped repo
access. Useful operations (supply explicit `--repo` and exact identifiers):

- `gh pr view`: retrieve source/base refs and repositories, head SHA, draft/state,
  body, URL, required review/check information using supported JSON fields.
- `gh pr list --state open --head <branch>`: bounded candidate search; verify the
  source repository too, especially forks, and check pagination/limits as needed.
- `gh pr checks`: retrieve checks and tie evidence to the inspected head. Absence
  of reported checks is not proof all required checks passed.
- After an authorized explicit Git push, `gh pr create --repo <owner/repo>
  --base <target> --head <branch> --draft --title <title> --body-file <path>`.
  Explicit `--head` avoids implicit pushing/fork creation. `--dry-run` is NOT a
  safe read-only preflight: the CLI documents that it may push Git changes.
- `gh pr ready <number> --repo <owner/repo>` changes readiness, not merge approval.
- With explicit integration authorization for the reviewed scope and target,
  use the allowed strategy and
  `gh pr merge <number> --repo <owner/repo> --match-head-commit <reviewed-sha>`.
  Do not add `--admin`, `--auto`, or `--delete-branch` incidentally. Explicitly
  approved post-merge cleanup is a separate, guarded operation after merge readback.
  A required merge queue can change this command into queued/deferred integration,
  even without `--auto`; establish those semantics and authorization first.

The REST/GraphQL APIs can supply equivalent operations when already available
and authorized. Do not guess API parity or claim a CLI call was run when using
another tool. Verify the merged state and resulting revision after integration.

Sources: [create](https://cli.github.com/manual/gh_pr_create),
[view](https://cli.github.com/manual/gh_pr_view),
[checks](https://cli.github.com/manual/gh_pr_checks),
[ready](https://cli.github.com/manual/gh_pr_ready),
[merge](https://cli.github.com/manual/gh_pr_merge).
