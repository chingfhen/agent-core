# Task: Make delivery contract authoring reliably match the actual environment

**File:** tasks/2027-01/skill-design/2027-01-03--harden-delivery-contract-authoring.md
**Created:** 2027-01-03
**Last Updated:** 2027-01-03

## Current

**Priority:** Next — after the Improve Skill direction is established; coordinate the Python runtime workstream for verifier prerequisites.
**Status:** Active — real failure diagnosed from session evidence; skill and Infra corrections not implemented.

**Goal:** Prevent repeat false failures or false success when a reusable delivery contract is created. The human explicitly prioritizes correcting the skill/environment that produced avoidable defects before fixing the individual preview verifier. Deliver contracts that work on the target executor the first time they are shipped, with meaningful failure behavior and no repetitive human review.

**Deliverables:** Review and strengthen the existing Delivery Contract Create reference (not a new verification skill/engine); apply the improved authoring procedure to the Infra-owned `verify-preview.sh`; regression-test the actual native interface and readiness/authentication/identity checks; rerun the existing Playground contract with the original run ID and report the generated receipt or exact remaining blocker. Preserve the existing application and Git delivery.

**Success Bar:** An authoring contract verifies prerequisites and supported real interface, actual known-good outcome and meaningful counterexamples before delivery; the repaired preview verifier correctly accepts the intended running private app and rejects wrong target/marker, exposure, nonempty or missing grant/security evidence, unavailable application and malformed/unsupported response as applicable. Existing nested caller and exit/receipt contract work. Distinguish signed-in human acceptance from technical proof. No weakening safety to make the test green, no new prototype/run baseline to conceal failure, no extra verifier. Document limitations and only claim live verification after actual authorized execution.

**Chosen Direction:** Improve authoring before repairing its first case. The current Create reference already requires representative passing/failing cases and supported runtime tests; the review suggests explicit real native response/CLI observation and actual target runtime availability, positive lived outcome plus negative regression cases, and caller integration before calling a reusable verifier ready. Reuse fixture tests and existing functional checks, proportionately. The original verifier predates the January 2 consolidation, so do not attribute the defect solely to the latest skill. Apply newly established Improve Skill when available; do not delay necessary diagnosis of this case if it can proceed independently.

**Current State:** January 2 genuine TripVerge V1 Playground run published code [a70e95f](https://github.com/chingfhen/playground-codebase/commit/a70e95f2046d2a408f8497085783bf206a3c13e1) and context [554c6d3](https://github.com/chingfhen/playground-context/commit/554c6d3f64a090b3a796407f1f56cd8fc63394b8), with clean scoped Git state observed and both remote tips verified in that session. Scope-only verifier and app checks passed; Playwright 390px/1440px test passed. The founder confirmed opening the authenticated preview. Full contract failed twice at nested Infra private-preview proof. No live infrastructure was inspected by the reviewing ChatGPT agent; source of evidence was the exported session and a current Infra script read.

**Next Action:** Retrieve the relevant sources and original evidence below; review authoring improvements first with the human using Improve Skill when available. Confirm exact skill/source and Infra delivery route/authority before changes. Use approved representative tests/fixtures and actual native read-only evidence to validate the repaired verifier; after authorized live adoption and if the original run/preview is still available, rerun the original Playground contract. Preserve partially proven outcomes and explain real blocking conditions rather than reinitialize.

**Blockers:** Current actual installed Sprite response/preview/run checkpoint and supported runtime not independently rechecked; source changes, Infra feature/main route, live deployment/readiness checks and any bounded workspace operation need applicable authority. The Python/runtime thread owns shared verifier interpreter provisioning, not this task.

**Permission Boundary:** January 3 human explicitly requested a separate durable task/handoff and prioritizes skill/environment improvement first. This is not production implementation or live operation approval. Agent Core standing permissions cover scoped canonical delivery after approved skill change. Infra review/merge or direct-main approval, deployment, Sprite operations, costs, provider/auth changes and unrelated changes require their existing owner gates. No TripVerge product changes or Playground revamp.

## Captured failure and evidence

- Native `sprite-env services get preview` returned a top-level `.service` envelope; existing script recognizes only a direct object or `.data` envelope. The observed service had `endpoint.port=8081`, `protocol=http`, `desired_state=running`, `exposure=authenticated`, `grants=[]`, `runtime=null`, expected public URL and an internal host with `--default.sprite.internal`. The script requires runtime.running/ready booleans and expects an internal hostname without `--default`. The first metadata jq predicate rejects before HTTP checks; hostname is a further likely rejection after normalization. Treat literal field/path assumptions as compatibility issues; confirm versioned actual shapes before design.
- Independent session checks: loopback HTTP 200 with marker `data-prototype-id="tripverge-prototype-v1"`; unsigned external HTTP 401, native service metadata authenticated/no grants, correct app path. Founder said app visible. This supports working private preview but is not the missing executable-generated passing receipt or formal signed-in-browser test performed by verifier.
- Actual receipt: `PREVIEW NOT VERIFIED — Expected running, ready, authenticated preview:8081 with no grants.` Then `PROTOTYPE NOT VERIFIED — Infra private preview proof failed or unavailable (exit 1).` No fabricated success. Test exact privacy/target binding and establish readiness through supported runtime observations; absent optional readiness fields should not be equated with readiness without reliable substitute proof. Fail closed for unknown mandatory security/identity evidence.
- Original run ID (immutable checkpoint; ignored local storage): `da8ceef6cf29fc37028621cf16da4eb30de2a765316a49ab66382fc447cbc3ae`. Original command from Playground context root:
  `node repos/playground/scripts/verify-prototype.mjs tripverge-prototype-v1 --run da8ceef6cf29fc37028621cf16da4eb30de2a765316a49ab66382fc447cbc3ae --preview sprites2 agent-workspace-v2 -- node tests/verify.mjs`.
- Prototype source test and full scope proof are distinct from Git and human acceptance; preserve them. Verify present run evidence before attempting rerun (preview slot may change in later real work). If unavailable, report limitation and select an authorized representative current proof without pretending to recover that original run.

## Resume Context

### Required before design/source work
- [Current Delivery Contract](../../../skills/delivery-contract/SKILL.md), [Create reference](../../../skills/delivery-contract/references/create.md), [design](../../../docs/delivery-contract-design.md) — existing authoring/runtime split, proof and receipt contract.
- [Improve Skill thread](2027-01-03--improve-skill.md) — prior step; use current installed/published capability if available, not an assumed completed dependency.
- [Infra verifier](https://github.com/chingfhen/agent-workspace-infra/blob/main/scripts/verify-preview.sh) — actual owner source and native assumptions; [Infra AGENTS](https://github.com/chingfhen/agent-workspace-infra/blob/main/AGENTS.md) — stricter source and live gates.
- [Playground verifier (original caller revision)](https://github.com/chingfhen/playground-codebase/blob/619862b73be232bf6ae6376a51d66a040d3004fe/scripts/verify-prototype.mjs) — existing composed proof, source and original invocation.
- [Skill Design Guide](../../../docs/skill-design-guide.md), [standing permissions](../../../permissions.md) — design and canonical delivery scope.

### Conditional
- [Closed initial contract-design task](../../2026-12/skill-design/2026-12-31--design-executable-delivery-contracts.md) — historical source work, not reopened.
- [Python/uv verifier runtime](../agent-builder/2027-01-03--separate-python-uv-and-provision-verifiers.md) — operational prerequisite work.
- [Infra shared capabilities task](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-16--equip-shared-agent-workspace.md) — existing owner registry/health checks; no new health framework.
- Original session export `Empty message.md`, 2027-01-02, OpenCode `ses_d29de89faffe1YgAlIELyw5VAh` if the founder's authorized Library copy is accessible. No raw export required; essential evidence above.
