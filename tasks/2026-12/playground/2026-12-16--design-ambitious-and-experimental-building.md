# Task: Consolidate Ambitious Execution

**File:** tasks/2026-12/playground/2026-12-16--design-ambitious-and-experimental-building.md
**Created:** 2026-12-16
**Last Updated:** 2026-12-22

## Current

**Priority:** Next
**Status:** On Hold — source cutover verified; Mobile adoption and real-work validation await separate authorization.

**Goal:** Improve the chances that substantial TripVerge engineering work reaches its agreed quality and verified delivery, with fewer avoidable tokens and less human steering. Apply the skill to a goal, a draft, or an existing task when it can improve a consequential execution decision.

**Deliverables:** The [canonical design](../../../docs/ambitious-execution-design.md), the selected [Ambitious Execution skill](../../../skills/ambitious-execution/SKILL.md), both public lookup helpers and the canonical predecessor cutover are delivered. Mobile adoption and representative real-work validation remain.

**Success Bar:** The planner makes a useful decision that an ordinary task brief would leave to the executor: for example, names a verified-selectable route, chooses a worthwhile worker and bounded assignment with a usable starting condition and fallback, or makes a reasoned single-agent call. The executor can act without redoing the research or needing the human to supervise routine decisions. A substantial real task should reach a verified result or an honestly established blocker; easy tasks should get no extra work. Fewer tokens, worker launches and source delivery alone do not establish success.

**Chosen Direction (2026-12-22):** One model-discoverable, request-only planner skill for OpenCode Mobile/Sprite. The human selected explicit natural-language invocation or deliberate attachment, without automatic activation during large tasks, ordinary implementation or unrelated design. The author distills research; the planner makes the actual lead, worker, fallback and early-verification decisions; the executor retains final judgment and delivery accountability. An existing task is a normal input. Keep one living design doc and one skill; the dedicated resource profile and advisor are superseded. Ambitious Thinking and Experimental Building remain deferred.

**Current State:** The finalized design at `a92eb3f` was implemented in [1e84148](https://github.com/chingfhen/agent-core/commit/1e84148c5062a3428c8dbf4e27ec995544f3b9ae). Direct readback of `chingfhen/agent-core` `refs/heads/main` verified the selected package and both byte-identical predecessor archives. Maintainer checks and the public lookup smoke checks passed. The TripVerge case was reviewed against the pinned brief and source as a planning scenario. [Adaptive Delegation's rollout](../delegation/2026-12-10--adaptive-implementation-delegation.md) is superseded.

**Next Action:** On separate authorization for OpenCode adoption, verify the installed replacement, exact retirement or preservation of both predecessors, and request-only activation in a fresh Mobile session. Observe a substantial TripVerge task only when separately authorized to execute it.

**Blockers:** Adoption and real-work authority are pending. Mobile invocation, exact worker override in the target session, observed Go child use, actual remaining quota and effects on real work remain unverified.

**Permission Boundary:** The human authorized the scoped canonical implementation, source verification and direct delivery under [standing permissions](../../../permissions.md), plus this task, the Adaptive Delegation task and their index reconciliation. The request expressly excluded live sync/installation, provider or harness configuration, worker launches, inference probes and TripVerge execution. This record does not authorize those actions, spending or KB maintenance.

## Evidence already gathered on 2026-12-22

| Evidence | Observed | Limit |
| --- | --- | --- |
| User's setup | Human reported subscribing to OpenCode Go for S$13.50 and keeping ChatGPT Plus. | A purchase does not authorize provider setup, extra spending, or unrelated transfers. |
| OpenCode V2.4.2 on Sprite | Native discovery and the read-only model list for both TripVerge Locations showed `opencode-go/deepseek-v4.1-flash`, `opencode-go/deepseek-v4.1-flash-fast`, `opencode-go/muse-ember-1.1`, `openai/gpt-6.2-sol`, `openai/gpt-6.1-terra` and `openai/gpt-6-luna`. Both Flash routes exposed `low`, `high`, `max`. The exact selectable ID distinguishes aliases that share a model ID. The agent list showed unbound `general` and `explore` in both Locations; the native usage endpoint returned no limits data for the workspace. | [V2 docs](https://opencode.ai/docs/agents/#model) specify configured model or parent inheritance; a tool surface may expose an explicit override subject to permission. This design session exposed one, but actual Mobile dispatch and billing were not tested. The predecessor records one historical Luna worker result, not evidence for Go. |
| [Public Go catalog](https://opencode.ai/inference/go/v1/models) | Standard `opencode-go/deepseek-v4.1-flash` and `opencode-go/deepseek-v4.1-flash-fast` map to the same `deepseek/deepseek-v4.1-flash-1214`. Basic Go monthly usage values were 100 (standard), 20 (Fast), 60 (Muse). Base USD input/output rates per million were 0.15/0.60, 0.30/1.20, 0.07/0.35. Both Flash rows published a conditional 2× price multiplier for specified UTC periods. | These values compare routes into a shared allowance, not subscription fees, independent meters or remaining quota. At the same multiplier and billable mix, Fast would draw about 10× the allowance share if the listed rates determine the draw. No measured latency or usage. Go balance fallback is separately configurable; unknown billing is not permission to spend. |
| [LiveBench release 2026-12-16](https://livebench.ai/data/20261216/table.csv) | Coding / Long Agentic / Research: Flash 1214 **67.3 / 45.8 / 82.4**; Muse **56.8 / 40.1 / 90.9**; Luna **58.1 / 24.7 / 48.5**; Sol **77.8 / 63.6 / 90.1**. December 16 was the newest confirmed on the board; the versioned frontend bundle exposed the date list. | This single dated comparison generally uses highest supported effort. No separate Fast result or reliable release-discovery API established. Favor standard Flash for bounded tested coding here, Muse when focused public research independently earns an assignment, and Plus Luna for appropriate repeatable work when its shared meter makes sense. These are candidates, not a fixed ranking. |
| Research verified at primary sources | The [design anchor's research basis](../../../docs/ambitious-execution-design.md#research-basis) distills coding subagent and scaling studies, context research, billed compression evidence and end-to-end verification practice. | Supports opportunity heuristics and avoiding duplicated or lossy context. The research does not validate this planner-first contract, current model choices or quota savings. |

## TripVerge pressure test — source acceptance only

The review used the [actual TripVerge integration brief](https://github.com/chingfhen/tripverge-context/blob/7103f4563c5cbff9dd67f396c311fa1a1f22584d/tasks/2026-11/tripverge-first-slice/2026-11-10__connect-preferred-assistant.md) and app snapshot [`4968c0f`](https://github.com/chingfhen/tripverge/tree/4968c0fd2a4ec09392c33c5853804402dc3e00bd) as evidence. The original brief requires an intentional change through an interactive itinerary in real ChatGPT and the same persisted state in the website. It deferred delegation. `backend/tests/test_workspace.py` and `web/tests/workspace.spec.ts` already cover domain and standalone UI behavior; the useful worker would cover the missing widget-to-adapter behavior only after the contract settles. The table records an illustrative allocation, not a dispatch instruction or outcome.

| Decision | Expected addition to the original brief |
|---|---|
| **Lead and early proof** | `openai/gpt-6.2-sol` on the established Plus route owns the scoped actor and intentional acceptance contract, revision handling, application integration, and host proof. Before polishing, exercise one local synthetic day through read → propose → explicit accept and verify the resulting revision in the website. |
| **Named worker and deliverable** | One native `general` worker, **`opencode-go/deepseek-v4.1-flash`** (standard). Return one test-only diff and reproducible evidence for the widget-to-adapter path: an intervening web edit makes the pending approval stale; the widget shows conflict without another write or a false save. A repeat acceptance after a later edit presents the current day without a second write. Give the worker the fixed revision, accepted bridge result contract, synthetic fixture and relevant test references. The lead can continue notes rendering or layout. |
| **Trigger and fallback** | The local round trip passes; the bridge contract is stable; the existing local test path can isolate the synthetic fixture; and that coverage is still missing. Verify authority for the exact route and project context, target-session override or binding, and permitted billing path. If a condition fails, use any existing valid evidence and the lead covers the remaining gap directly. No shared-demo edits by the worker, unapproved route substitution, retry cascade or new test infrastructure just to delegate. |
| **Integrated proof** | Lead inspects the artifact and runs the check against the integrated build. Under separate host approval, observe the real ChatGPT card, explicit acceptance, one saved revision change, website readback, and a later web edit visible in a fresh assistant fetch. Preserve the original coverage for stale/retry, restart persistence and safe failure. If the host is inaccessible, provide local proof and the exact clearing action; completion still requires the host journey. |

**Single-agent and no-op cases:** Keep the changing actor/approval/revision contract with one lead; splitting adapter and widget ownership there would duplicate context and multiply negotiation. If the worker check already exists, remove the assignment. A wording fix with an existing assertion gets no added plan, lookup, or worker.

**Changed-session and blocked-route cases:** The skill directs the executor to recheck the exact selectable route, variant and permitted binding or override once if the session, Location or route changes. An unbound child or a public Fast alias does not establish selection of standard Flash. If the route, data authority or billing path cannot be verified, the lead handles the scoped gap directly. Local proof remains partial if separately approved host access is blocked.

## Verified source delivery

- The request-only, model-discoverable package holds planner decisions in `SKILL.md` and selectively loads native route and lookup guidance. The selected manifest and catalogue agree, predecessor packages were archived byte-for-byte, and the prior framework is historical. Normal executor judgment and selected-harness retirement behavior still apply.
- `python -m unittest discover -s tests -v` on Sprite/Python 3.13.17 reported 238 tests: 233 passed, five Windows-only skips. Coverage includes Python 3.10 parsing, exact route aliases, missing versus zero, multipliers, malformed/duplicate data, explicit LiveBench release failure, activation metadata, relative links and isolated package inclusion.
- The public Go lookup returned standard Flash, Fast and Muse with dated provenance. The two Flash records shared a canonical ID but kept distinct price and included-usage rows and published UTC multiplier conditions. The LiveBench smoke check returned four matching Coding / Long Agentic rows for the 2026-12-16 release with no warnings. These demonstrate public lookup behavior, not native dispatch or billing.
- Source review covered the useful-worker, tightly coupled, no-op, changed-session and blocked-route cases above. No TripVerge implementation, tests or runtime were launched.

## Deferred Mobile adoption and validation

With separate authority, use the normal selected OpenCode sync. Inspect the receipt for retirement or preservation of each predecessor and distinguish modified or unowned copies from removal. In a fresh Mobile session verify explicit natural-language discovery or deliberate attachment and ordinary-work nonactivation.

Observe one separately authorized substantial TripVerge task without a stand-alone proof worker. Compare the planned allocation or direct fallback with the verified contribution, integrated outcome or exact blocker, avoidable rework and human steering. Record actual route/effort and usage only where exposed and under authorized maintenance. A defensible direct decision counts; one success is not a savings claim.

## Resume Context

### Required before separately authorized adoption
- [Ambitious Execution design](../../../docs/ambitious-execution-design.md) and [skill source](../../../skills/ambitious-execution/SKILL.md) — activation, planner decisions and executor boundary.
- [Manifest](../../../personal-skills.toml), [catalogue](../../../docs/skills-catalog.md) and [distribution contract](../../../docs/consumer-repo-enrollment.md) — selected package and owned retirement.
- [Steward contract](../../../AGENTS.md) and [standing permissions](../../../permissions.md) — canonical delivery and its limit at live adoption.

### Conditional
- [Archived Adaptive Delegation source](../../../archive/skills/2026-12-22--adaptive-delegation/SKILL.md), [closed adoption task](../delegation/2026-12-10--adaptive-implementation-delegation.md) and [Resource-Aware Execution framework](../../../docs/resource-aware-execution-framework.md) — predecessor rationale and dated evidence.
- [Routes and lookups](../../../skills/ambitious-execution/references/routes-and-lookups.md) — if native selectability or evidence can change a later allocation.
- [Agent Builder design](../../../docs/agent-builder-design.md) and [Session Handoff](../../../skills/session-handoff/SKILL.md) — when addressing continuation or the brief's boundary. [Agent-led verification](../../2026-11/verification-design/2026-11-11__evaluate-agent-led-verification.md) — capability-first feedback, no compulsory evaluator.

**Resume cue:** Apply Agent Builder Retrieve and resume Consolidate Ambitious Execution on `chingfhen/agent-core` `main`. Source cutover is verified. Resume Mobile adoption only if authorized, and keep representative TripVerge execution under its own task authority.
