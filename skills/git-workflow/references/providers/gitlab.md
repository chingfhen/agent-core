# GitLab review operations

Read only for actual GitLab PR/MR operations after the [review and integration](../review-and-integration.md) preflight. Check the available product/version and current supported commands before mutating.

Identify GitLab.com versus the actual self-managed host/version. `glab` is optional;
inspect installed help for `mr view/list/create/update/merge` rather than assuming
flags. The versioned REST API offers these operation shapes under `/api/v4`:

- `GET /projects/:id/merge_requests/:merge_request_iid`: exact request. Use the
  project-local IID, not the global MR ID; URL-encode a namespaced project path.
- `GET /projects/:id/merge_requests?state=opened&source_branch=...`: scoped search;
  corroborate `source_project_id`, `target_project_id`, branch and pagination.
- `POST /projects/:id/merge_requests`: explicit source/target, title/description;
  use the host's documented draft creation mechanism and read back `draft`.
- `PUT /projects/:id/merge_requests/:iid`: bounded description/readiness update;
  verify supported fields or title-based draft transition for that version.
- `PUT /projects/:id/merge_requests/:iid/merge`: explicit integration only; pass
  the reviewed `sha` guard and the permitted strategy. No incidental auto-merge
  or source-branch deletion; approved cleanup follows guarded merge verification.
  Account for enforced project merge/deletion settings
  before seeking approval rather than claiming a flag overrides them.

Inspect `sha`, `draft`, state, target, current pipeline, required approvals and
unresolved discussions. `detailed_merge_status` is more informative than the
deprecated `merge_status`; calculating/checking states are not success. A merge
status recheck is asynchronous, not proof of mergeability. Verify check SHA/context
for merged-result pipelines; inspect approvals/pipeline APIs if the MR response is
insufficient. Read back merged state and merge/squash SHA.

Sources: [MR API](https://docs.gitlab.com/api/merge_requests/),
[drafts](https://docs.gitlab.com/user/project/merge_requests/drafts/),
[CLI](https://docs.gitlab.com/cli/).
