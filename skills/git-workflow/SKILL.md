---
name: git-workflow
description: >
  Own Git stewardship from refresh through verified delivery. Use for explicit
  Git Workflow, routine status/pull/commit/push, live branch preparation,
  consequential code delivery decisions, branch lifecycle, PR/MR work or Git
  recovery. Adapt to the current stage; read specialist references only as needed.
disable-model-invocation: false
---

# Git Workflow

Briefly acknowledge the skill and references actually loaded. Own routine Git
mechanics; the human chooses consequential delivery terms. An invocation is not
a grant for unrelated edits, publication, integration or cleanup.

## Start with the actual stage

- A bare invocation requests active stewardship: inspect the intended checkout,
  resolve freshness, safely refresh the agreed live branch and act on known
  delivery/recovery needs within scope. Early-session refresh needs no delivery
  menu; an explicit pull/status request narrows the action. Status-only is
  non-mutating. Do not start implementation, capture context or open a PR just
  because the skill was invoked.
- When planning or starting substantial code implementation, establish the
  delivery route before risky edits. For an already agreed route, reuse it; when
  work is ready or an agreed checkpoint is due, deliver it. An unfinished task
  is not an instruction to publish before the agreed boundary. If evidence
  conflicts, recover state first.
- Resolve the actual repo, checkout, HEAD, branch/index/working state and
  unfinished operations. Code and context may be separate. Use exact task/PR/
  branch evidence and Agent Builder Retrieve only when needed. A remote-only
  agent has a repo/ref, not a checkout. Never infer authority from names, access,
  a task plan or PR comments.
- Check exact relevant live remote refs, not just cached tracking refs. Fetch
  and safely fast-forward an authorized agreed live branch where policy allows
  (e.g. `git merge --ff-only --no-autostash --no-overwrite-ignore <observed-sha>`);
  preserve other work and ignored files. No implicit branch switch, autostash,
  reset or rewrite. Fetch the exact needed ref if mappings omit it; don't change
  configuration. Fixed snapshots, unrelated work and local-only limits need no
  unsolicited remote probe. Reuse sufficiently current observations.
- Show cheap start/resume evidence: actual repo/branch, freshness (including
  fetched vs integrated), material incoming changes and known delivery target/
  merge boundary. Report uncertainty rather than claiming currentness. No
  separate whole-workspace inventory or report.

## Decide and remember delivery

Recommend the simplest permitted route before substantial code work, e.g. direct
to an exact ref, existing/new feature branch with or without PR/MR, or deliberate
local-only work. Inspect policy, scope, existing branch and host access; identify
the proposed branch/base, target, effects (including CI/deployment/cost), and
stopping point. **New branch creation or adoption needs explicit human approval.**
When undecided, present native selectable options with the recommendation first,
only credible alternatives and free response where supported; otherwise concise
plain-text choices. Take initiative: the human chooses preference/authority, not
Git commands. No repeated question for a current covering decision. Creation,
edit, commit, push, review, merge and branch deletion are distinct effects; make
the approved package clear. Merge and deletion require explicit authorization
and stricter project gates prevail. **Do not create new worktrees**, including
through harness features; lifecycle design is deferred. Preserve existing
worktrees; inspect unexpected state, but do not auto-retire or migrate it.

For an existing associated task, make a scoped route checkpoint part of the
proposed approval by default: record repo/ref, target, allowed effects, approval
provenance and stopping point in its ordinary prose using Agent Builder Sync.
Save only when the approved route is established or materially changes; respect
task-write/publish gates and opt-outs. No new task just for Git, no blanket
automatic capture or closure, no transient status in task prose. Reuse the actual
approval at resume and verify the live state independently. If the checkpoint
cannot publish, report the gap early; preserve safe work without inventing a
destination or permission.

Agent Builder Sync owns context selection, canonical routing and scoped context
publication authority. When invoked by Sync for already authorized personal
context, perform routine Git directly at its resolved destination without a new
code route or publication question; Sync consumes its own verifier. Do not run a
second delivery check. No implicit Sync on ordinary execution or bare handoff.

## Execute and verify

- Preserve other writers' work. Inspect actual scoped diffs, index and all
  outgoing commits (including first-push history); stage only authorized paths/
  hunks. Respect hooks, checks, protections and secrets. Use non-forced explicit
  source SHA → exact authorized push ref/endpoint, not implicit upstream or
  incidental refs (e.g. `git push --no-mirror --no-follow-tags --recurse-submodules=no <remote> <sha>:refs/heads/<branch>`).
  Exclude unintended configured push effects. Use a supported exact guard when required; stop if unavailable.
  Verify relevant acceptance checks against the intended revision; not every
  route requires a PR, ready state or merge.
- Resolve missing delivery decisions early. If the intended work is safely
  publishable but lacks authority, offer the specific scoped commit/push option
  and defer/local option; don't leave an unexplained local-only result or wait
  for the human to translate Git status into commands. Deliver automatically
  when covered. Explicit pull/read-only/local-only limits prevail. On uncertain
  operations inspect live state before retrying.
- At the agreed code delivery boundary, anchor the reviewed full commit and
  approved repo/ref/URL and scope, then run the bundled
  [verify-git-delivery.py](scripts/verify-git-delivery.py) once using an approved
  Python 3.10+ interpreter and absolute path relative to this skill:
  `--repo CHECKOUT --remote REMOTE --remote-url APPROVED_URL --ref refs/heads/BRANCH --commit FULL_SHA`.
  Default checks the whole selected checkout (tracked and nonignored untracked
  changes); repeat `--path` only for a genuinely bounded pre-established scope
  with protected unrelated work, which must be disclosed. For GitHub PR delivery
  add `--pr NUMBER --target-url APPROVED_TARGET_URL --target-ref refs/heads/BASE --pr-state open|draft|ready`;
  for verified integration use `--pr-state merged --integration-commit FULL_SHA`
  before cleanup. Select actual supported arguments via `--help`. The script
  performs final readback; no duplicate manual remote query or Delivery Contract
  load. Present actual generated receipt and versioned verifier source. Nonzero,
  unavailable runtime/provider or changed tip → reconcile/reverify or report
  incomplete with proven partial result; never invent proof. Exact live tip
  checks may require reconciliation after legitimate concurrent movement.
- For remote-only connectors or unsupported review providers, verify actual
  refs/content and provider state using the permitted tools, disclose executable
  and local-residue limitations; never claim a bundled contract passed when it
  did not run. The verifier proves declared Git delivery, not correctness,
  human acceptance, deployment, unrelated/ignored files or other checkouts.
  Reuse verified owner-specific proof (e.g. Sync); no receipt for trivial status
  or deliberately local-only work. Report actual destination and inspectable
  commit/review link, material residue and missing checks. Push, merge and
  deployment are distinct outcomes.

## Selective references

- [Branch lifecycle](references/branch-lifecycle.md): before creating/adopting,
  switching to a different or retiring a branch; mandatory for detached/unborn
  starting points. No load for routine same-branch refresh.
- [Reconcile and recover](references/reconcile-and-recover.md): divergence,
  dirty overlap, conflicting writers, interrupted/uncertain operations or
  unexpected checkout/ref state. Use on an explicit recovery/conflict request.
- [Review and integration](references/review-and-integration.md): when preparing,
  creating, reviewing, changing readiness or integrating a PR/MR. Before
  actual provider operations load only the matching provider reference:
  [GitHub](references/providers/github.md),
  [GitLab](references/providers/gitlab.md), or
  [Bitbucket](references/providers/bitbucket.md).
  Ordinary direct delivery does not need review procedures.
