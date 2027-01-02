# Bitbucket review operations

Read only for actual Bitbucket PR/MR operations after the [review and integration](../review-and-integration.md) preflight. Check the available product/version and current supported commands before mutating.

First identify **Cloud versus Data Center and its version**; they have different
API/authentication contracts. No universal Bitbucket CLI or draft feature is assumed.
Confirm employer authorization before exposing repository data to tools.

For Cloud, the documented `/2.0/repositories/{workspace}/{repo_slug}/pullrequests`
collection supports scoped listing and creation. `/{id}` supports reading and
updating; `/{id}/statuses` exposes commit statuses; `/{id}/merge` requests integration.
Set source repository/branch and destination branch explicitly; defaulting the
destination silently chooses the repository main branch. The documented Cloud
create/update contract includes `draft`; verify live support and read back its
state. `close_source_branch` is a separate side effect, not an automatic default.

Read the source commit hash, destination, draft/state, reviewers, statuses and
mergeability requirements. Confirm the actual merge endpoint's concurrency guard:
do not invent GitHub's `sha` or GitLab's guard here. If the available tool/API
cannot bind integration to the reviewed revision, stop automated merge and offer
a human-controlled host action after explaining the race. An asynchronous merge
response requires subsequent status/readback; acceptance is not completion.

For Data Center, consult the installed version's REST docs. Paths commonly start
with `/rest/api/.../projects/{projectKey}/repos/{repositorySlug}/pull-requests`;
verify request `version`, concurrency checks, draft/readiness support and merge
strategy for that installation. Cloud examples are not Data Center instructions.

Sources: [Cloud PR API](https://developer.atlassian.com/cloud/bitbucket/rest/api-group-pullrequests/),
[Data Center REST](https://developer.atlassian.com/server/bitbucket/rest/).
