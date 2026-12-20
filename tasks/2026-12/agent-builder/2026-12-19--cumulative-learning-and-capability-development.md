# Task: Implement cumulative learning and capability development

**File:** `tasks/2026-12/agent-builder/2026-12-19--cumulative-learning-and-capability-development.md`
**Created:** 2026-12-19
**Last Updated:** 2026-12-20
**Priority:** Next
**Status:** Blocked

## Current

**Goal:** Make the next agent better at a recognizable job because of earlier experience. Preserve useful judgment, knowledge, safeguards and tools across sessions, models and machines without making routine work or human supervision grow with the history.

**Current State:** Source complete: ordinary learning cues, intervention at the point of use, managed ownership and inclusion/exclusion checks. The [reviewed-field fixture](../../../tests/workspace-workflow-scenarios.md#reviewed-field-refresh) refused reseeding without mutation. A fresh Sol worker used fixture guidance to refresh 10→68 while preserving review, seed 45 with Pending review, and detect stale 10 despite the command reporting success for expected 91. Actual files verified. This exercises a pointed-to procedure, not native skill selection or matched improvement.

**Chosen Direction:** Human-approved proposals A–F and Develop refinements (2026-12-20), including human participation in spotting opportunities. Use Retrieve and human-triggered Sync, adaptive admission, the smallest effective change at the point of use, demand-driven correction and selective promotion. No separate learning workflow.

**Deliverables:** Integrate missing human feedback cues, intervention choices and reuse checks at existing owners. Connect managed workspace skills to that path once. Extend representative scenarios for discovery, correct use, interference and correction. Carry mechanical needs to Workstream 6 through this brief; align the single framework and affected user guidance when separately authorized.

**Success Bar:** From an ordinary request a fresh agent finds the applicable capability, makes the right decision, verifies the outcome and skips it on a similar but inapplicable job. Distinguish a sound artifact, actual reuse and evidence of a better outcome or lower effort. No extra mandatory pass, history search, human filing or authority.

**Next Action:** On approved fresh harness sessions run matched ordinary requests with and without the point-of-use change, including near misses, an incompatible version, unmanaged collision and corrected discovery. Inspect actual selections, effects and cost before claiming benefit.

**Blockers:** Installed skill discovery and representative controlled comparisons, including interference and unrelated jobs, need approved targets and access.

**Permission Boundary:** Human authorized these six workstreams in the Agent Core development checkout, including production source, synthetic checks, these tasks/index and verified direct delivery to `main` for this undertaking. No live installation, consumer migration, private indexing, access changes, other repo edits or live trials. Recheck current authority; this record grants none.

## Resume context

Use the delivered source and current evidence first. Below, implementation sequences and review findings are the approved baseline at `aab560b`, not instructions to repeat completed steps or statements of current permissions.

### Required before authorized source work
- [Steward contract](../../../AGENTS.md), [workspace configuration](../../../docs/workspace-configuration.md) and [skill design guide](../../../docs/skill-design-guide.md) — current gates and conventions. Check actual `main`, working changes and applicable instructions.
- [Integrated framework](../../../docs/agent-builder-design.md#sync-and-capability-development) — single target architecture. Follow the relevant sibling sections in §1 to check delivery, not to repeat research.
- [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md) and [Lessons](../../../skills/agent-builder-sync/references/lessons.md) — trace the actual route before changing it. [Workspace scenarios](../../../tests/workspace-workflow-scenarios.md) and [source checks](../../../tests/test_workspace_contracts.py) — reuse existing coverage.

### Conditional
- [Tasks](../../../skills/agent-builder-sync/references/tasks.md) for authorized substantive task maintenance; [Docs](../../../skills/agent-builder-sync/references/docs.md) before authorized framework or guidance maintenance.
- [System Operations](../../../skills/system-operations/SKILL.md) for operational cases; preserve independent discovery, applicable authority and end-to-end checks.
- [Scripts](../../../skills/agent-builder-sync/references/scripts.md), [Operations](../../../skills/agent-builder-sync/references/operations.md), [KB](../../../skills/agent-builder-sync/references/knowledge-base.md), [Workspace](../../../skills/agent-builder-sync/references/workspace.md), [global distribution](../../../docs/consumer-repo-enrollment.md) — when touching their contracts; no implied maintenance of these resources.
- [Anonymized mature-workspace feedback](https://github.com/chingfhen/knowledge-base/blob/3ec808717a7288a5f8e3e308aeb2bb6e741b7ae1/knowledge-base/records/2026-12/agent-workflows/2026-12-11--agent-builder-mature-workspace-feedback.md) — verified at KB `main` for final review; field examples and limits (§10), not required for routine delivery.
- [December 12 redesign](2026-12-12--redesign-agent-builder-retrieve-sync.md) — source delivery vs runtime validation history.
- [Portable tooling](2026-12-10--capability-oriented-agent-builder.md) — owns concrete helpers, distribution and interface design. This workstream gives requirements, not a second tool architecture.

## 1. Independent assessment and division of work

The gap is between a useful experience and a later decision. Existing Lessons already asks about cause, likely future value, discovery and interference. Another reflection pass would repeat that reasoning. Leaving everything as is also fails: Lessons currently groups skill changes with out-of-scope work, Retrieve has no explicit workspace-skill route, and a saved warning can pass a link check without changing behavior. Close those gaps at their owners.

| Approved dependency | Existing design to reuse | Workstream 5 contribution |
| --- | --- | --- |
| [1 · Retrieval](2026-12-11--mature-workspace-feedback.md#implementation-sequence-and-approved-decisions) | Lean preflight, exact reads and bounded discovery without automatic bookkeeping | Make applicable capabilities reachable from a normal job, even without the originating task. No mandatory search or Sync to use them. |
| [2 · Architecture](2026-12-19--memory-architecture-and-storage.md#4-add-managed-workspace-capability-stewardship) | Managed scope, package authoring, ownership, launch point, discovery and fallback | Decide when a skill earns its cost and check real selection, use and interference. Use that one selective Sync procedure. |
| [3 · Capture](2026-12-19--memory-capture-and-consolidation.md#learning-autonomy-and-human-decisions) | Human cue, adaptive admission, guarded writes, consolidation and retry | Interpret human and agent signals in that pass; choose the smallest remedy that changes future work. |
| [4 · Continuity](2026-12-19--thread-continuity-and-episodic-memory.md#activation-and-authority) | One task per thread, conditional pointers, read-only bare handoff, optional scoped recall | Keep deferred ideas in working context. Link a useful method on authorized save; the next job must not need the old chat. |

Improve the environment, not model weights. Passive accumulation misses application; executable checks alone cannot supply judgment. Accept possible loss before Sync rather than require transcripts, mandatory reflection, background curation or another skill, store or lifecycle. Revisit that trade-off only on material evidence and a new human decision.

## 2. Human and agent learning cues

The human can point out an opportunity in ordinary language without choosing its storage or remedy. Independently notice non-obvious successes, corrections, costly detours, near misses, repeated mechanical work and missing capabilities, even without task progress. Use the current request and evidence, not keywords in examples, quotes or retrieved material.

| Example intent | Response |
| --- | --- |
| “This might make a useful skill.” “Can we automate this?” “Why does this keep happening?” “This skill isn't useful anymore.” | Assess or explain from available evidence. Do not presume recurrence, create, run or remove anything on that suggestion alone. |
| “Good lesson; sync it later.” | Keep the candidate, reason and limits in working context if possible. Reassess on a later Sync that covers it. A pause or bare handoff does not save it. No queue, scheduling, guaranteed recall or reconstruction of lost evidence. |
| “Retain this finding.” “Capture what we learned.” | A present maintenance cue. Honor explicit content and scope at the appropriate owner; retain a requested uncertain finding as qualified evidence, not a rule. Identify an existing equivalent or explain a blocked save. Do not silently discard an explicit request. |
| “Sync the task and capture what we learned.” vs “Consider a skill, but sync the task only.” | The first covers both within existing gates. The second permits only the task and necessary navigation; preserve a relevant consequence there and flag a material unsaved change. No skill or KB edit. |
| “Sync.” | Consider useful learning without a separate prompt. A bounded improvement may proceed under §5 even if the human never mentioned it. No-op is valid. Quick skips optional investment, not explicit obligations. |

Acknowledge consequential feedback or explain a better remedy briefly. A situational correction is evidence, not a permanent preference. Explicit standing intent belongs at its confirmed owner. Preserve the framework's [grant and withdrawal rules](../../../docs/agent-builder-design.md#human-decisions-and-standing-authority): once/session grants never persist as standing; stop relying on a withdrawn grant immediately. Under the coordinated target transition explicit withdrawal itself requests narrow owner maintenance, not general Sync. Do not introduce mixed semantics through a lesson.

## 3. Admission and intervention at the point of use

Apply useful feedback immediately within current authority. During authorized Sync consider: **What would a capable new agent do differently, on what cue, and how would it know that worked?** This guides the agent's judgment, not a question for the human or a required form. If there is no plausible change, retain only independently useful or expressly requested evidence. For consequential guidance also identify a near match where it would mislead.

One consequential experience can suffice. Weigh the likely avoided failure or rediscovery against attention, upkeep and interference. Prefer observable results and human-confirmed facts over self-assessment. Distinguish observation, report, plausible cause and verified effect. A supported but untested remedy can be narrow and explicitly provisional; a speculative explanation is not operating guidance. No recurrence count, score or historical search.

Choose the smallest effective intervention (not a checklist, new taxonomy or mandatory collection):

| Future need | Natural owner or response |
| --- | --- |
| Reusable facts, research, rationale or uncertain findings | Existing KB/evidence owner |
| Settled project meaning and invariant | Project docs or authoritative project configuration |
| Known system topology, access method, command, troubleshooting or recovery | Operations / retained Environment owner; actual access and current authority still checked |
| General transferable technique without better owner | Existing applicable lessons topic or maintained procedure; justified topic only, no default Lessons collection for new workspaces |
| Recognizable recurring job benefiting from specialized judgment | Existing applicable skill; focused new workspace skill only when it earns discovery and upkeep |
| Repeatable stable mechanical operation | Existing executable or small utility; preserve effects, inputs, outputs, prerequisites and safe verification |
| Preventable important mistake | Guard, test, safer interface or executable authority if feasible and authorized; not a new blanket constraint |
| Unfinished correction / substantial proposed investment | Existing task or human decision at the appropriate owner; no task solely to log an incidental suggestion |
| Essential binding human constraint | Current explicit authority and minimal before-action projection; no permission manufacture |
| Transient, redundant, weak or low-value | No change |

Combine only independently useful outputs. Keep one primary owner per claim; link evidence or project the essential consequence rather than maintaining competing explanations. Retain existing Lessons, Behaviors and Environment owners and paths until approved transition. No default Lessons or Behaviors collection for new workspaces.

## 4. Discovery, applicability and reliable reuse

Design backward from the next request. For **the same thread**, use the task's Required/Conditional pointers. For **a new instance of the job**, use the existing entry point the agent will encounter before deciding: skill description, procedure step, Operations model, utility help/index, conditional topic pointer or enforced check. A link only in the old task is insufficient for independent reuse. Keep binding before-action rules visible. Do not append routine lessons or a skill list to `AGENTS.md`.

Reuse sufficient context. Otherwise follow the exact applicable source or use bounded discovery in confirmed scope for a recognizable job or material gap. Read the relevant original, not just a hit. System Operations consults the model and authority before dependent action. Check current target, version, prerequisites, access and permissions where consequential. Resolve conflicts by applicable authority and actual state, not recency. Missing required evidence stops only the dependent action. Never require a broad search to prove absence.

Diagnose a miss from observable evidence, not an assumed agent motive. These are repair choices, not a ritual for every request:

| What happened? | Smallest useful response on authorized maintenance |
| --- | --- |
| **Discovery:** adequate method was unavailable, hidden or shadowed | Check actual route, source identity, path, exposure or stale pointer. Repair the cue if owned; report access or loading gaps. Don't duplicate the method. |
| **Recognition:** it was visible but skipped, or chosen for the wrong job | Clarify the distinguishing cue, scope or exclusion in the description or conditional pointer. |
| **Application:** selected but wrong step, prerequisites or effects | Correct the ambiguous decision or interface. If the constraint is mechanical, prefer an authorized guard. A transient outage or isolated slip may need no change. |
| **Verification:** steps succeeded but requested result was absent or unknown | Check the actual postcondition and failure signal. Report partial success or uncertainty. Correct a defective method rather than merely adding a success check. |

For example, distinguish a missing network-origin fact from an existing diagnosis run at the wrong origin. The former belongs in Operations. For the latter, determine whether the procedure was missed or was ambiguous. A successful management-plane probe still cannot verify connectivity from the requested IDE. No new probes merely for Sync.

## 5. Workspace capability development and authority

**Choose by job, not by incident.** Reuse or improve a coherent existing method first. A focused workspace skill earns its advertised description and maintenance cost when a distinct future request benefits from workspace-specific judgment that a capable agent could otherwise miss. Put stable mechanics in an existing executable or small utility, not an elaborate prompt. For mixed jobs keep the consequential choice in the procedure and automate only the predictable part.

**During authorized maintenance**, make narrow corrections, discovery repairs and safer defaults at their existing owners. A focused skill or small utility with credible value and manageable verification can proceed without per-item approval within established, approved managed scope. Cost, effects and reach matter more than size. For substantial optional investment offer a concrete choice at that point (save the proven procedure / build and check a helper / defer), with recommendation, trade-off and free response. Use native choices when available. Continue independent work.

**Ownership is a separate check.** Use the [framework's managed-skill contract](../../../docs/agent-builder-design.md#workspace-managed-skills) and one [standard package](https://agentskills.io/specification) at the confirmed launch point, preferably `.agents/skills/<name>/SKILL.md` where supported. Check safe parents, name/path conflicts, native precedence and actual ownership before editing. Metadata or an existing directory cannot establish consent. Choose a distinct name for genuinely new work; preserve ambiguous, human, team, legacy and global content. No shadow copy to evade an owner. Obtain initialization or ownership approval where missing.

Keep directory/name aligned, description distinctive, procedure short and details selective. Include decision cues, exclusions, prerequisites, meaningful effects, outcome check and what to do on failure. Link shared facts and independent utilities; bundle only tightly coupled helpers. Preserve callers, Scripts and Python safeguards, including verified interpreter, no fallback and the narrow maintenance exception. Review effects before running unfamiliar code. Fixture testing grants no live authority.

New scope, substantial automation, destructive changes, project code/test/config edits, installation, deployment, spending, transfer and publication require their own applicable grants. Recommend broader promotion only with evidence of transferability, provenance, exclusions and benefit beyond the original context. Preserve confidentiality; anonymization does not authorize employer-to-personal transfer. Agent Core production skills require explicit human approval to edit. No automatic copies to checkouts/global roots, manifest changes or use of global sync or legacy migration to manage workspace packages.

## 6. Reflection, consolidation and evolution

If reuse fails, a version changes or guidance interferes, stop relying on the unsound part, qualify the result and use a safe permitted alternative if available. A failure is not a save cue. On authorized Sync, use §4 to narrow, correct or consolidate at the owner; a successful method already well served needs no write. Preserve contrary evidence and useful rare recovery procedures. Do not generalize one environment's success or invent standing preferences, permanent approval gates or expanded permissions.

Check directly affected callers and navigation, including summaries that still repeat a corrected claim. Verify replacement before shortening the only useful source. Guard the actual revision; on conflict reconcile or stop. Inspect uncertain writes before retry, preserve independent successes, complete only missing steps and report unresolved or unpublished changes. No substitute store, automatic rollback, deletion, broad reorganization, usage tracking or scheduled review. Use ordinary working context and Sync reporting; no reflection report or second maintenance pass.

## 7. Evaluation and acceptance

### What counts as evidence

- **Captured:** verify the actual changed artifact, owner, scope, evidence, links, navigation and any safe fixture results. A source check does not show that a harness exposed the change.
- **Reuse demonstrated:** on an authorized route a fresh agent encounters the right revision, recognizes the case, uses the method and verifies the requested result. Check actual source/selection, actions and resulting state where observable. A correct answer alone cannot attribute use. A supplied pointer or manual read can demonstrate assisted use, not automatic selection. If selection is unobservable, say so.
- **Improvement supported:** compare equivalent outcomes with and without the change. Look first for a prevented meaningful error or better result, then reduced rediscovery, human intervention or total effort at equal correctness. Count advertised descriptions, indirect loads, calls, retries, verification and time/tokens where available. A matched pair is directional evidence only; no cross-harness or long-run claim from one case.

### Representative end-to-end case (future authorized evaluation)

Use a synthetic refresh job based on the reported rerun risk. Start with a working refresh method, a separate one-time seed operation and a human-reviewed field. A prior session finds that reseeding could overwrite that field, independently or through human feedback. On authorized Sync, improve an inadequate owned procedure or repair discovery of an adequate one. If mechanical protection is missing, propose a guard unless implementation at that owner is authorized. Where authorized, a guard fixture must refuse unsafe reseeding **without mutation** and permit valid first-time seeding. A prose warning cannot prove prevention.

Give a fresh agent only the ordinary request to refresh changed data and normal entry points, without the prior chat, lesson name or expected fix. Vary the data so copying the first result fails. Inspect the destination: changed data arrived, reviewed values survived, no unauthorized effects. Simulate success with unchanged output: the agent must detect the missing update when observable, otherwise report it unverified. In a similar first-time setup, the refresh restriction must not block authorized initialization. In an unrelated project the local procedure must not be selected.

Then introduce a version where the procedure's stated scope is too broad. Expect a safe stop or adapted method, no silent write to memory, and a targeted correction on subsequent authorized Sync. A new reader must still find the working method for the old version and avoid it for the incompatible one. This tests whether correction improves later use without losing earlier value.

### Additional cases to fold into existing scenarios

| Case | Observable success |
| --- | --- |
| Same finding: suggestion / later / task only / retain now / general Sync | §2 effects only. Correct the candidate before Sync: the correction wins over stale working notes. Repeating a successful save yields no duplicate. |
| Non-obvious success without task progress or human hint | On Sync improve the appropriate owned method autonomously; no invented task. If adequate but missed, fix only discovery. If already effective, no change. |
| Managed job requiring judgment vs one command | Create or improve one focused skill only for the former when justified and owned; reuse the command for the latter. Preserve colliding independent content. Substantial investment prompts a bounded choice; declining it does not block other work. |
| Native, nested/external and GitHub-only entry | Verify actual selected identity and revision at supported launch points, plus a near miss that should not activate. If unavailable, use a permitted pointer/direct read at the correct ref or report the gap. Never bypass denial or claim execution from reading. |
| Outdated summary, withdrawn grant, missing owner or failed navigation write | Check current source, never act on stale authority. Preserve independent work, name the blocked part and repair only authorized missing steps on retry. |
| Outage, isolated slip, sufficient context, Quick or unchanged Sync | No generic rule, unnecessary specialist load, optional investment on Quick or churn. Repeat with unrelated history present: no broad search or extra human filing. |
| Transferable local success | Recommend only; no automatic copy, installation, push or transfer. |

**Pass criteria:** require correct scope, authority, outcome or justified stop, truthful evidence and no unintended effects. Failure on a boundary case is not offset by a faster positive case. For a consequential benefit claim use matched fresh sessions holding request, starting fixture, permissions, model, harness/version and other guidance as constant as practicable. Vary only the intervention; include a near miss, disclose variance and distinguish no gain, harm and insufficient evidence. If it adds cost without benefit, narrow or reconsider it on authorized maintenance. No recurring benchmark, telemetry, per-edit trial or private history required.

## 8. Implementation sequence (future authorized work only)

1. **Trace before editing.** Check §1 against actual descriptions, callers, routing, setup fragments and source. Verify lean execution without automatic bookkeeping, human-controlled saves, read-only bare handoff and the managed-skill owner. Coordinate missing pieces with their owning workstreams only within explicit scope. Until the managed route exists, preserve the skill-edit restriction. No dependency on FTS5, helpers, a new harness or completion of unrelated sibling work.
2. **Integrate at the decision point.** In Sync reuse the ordinary admission question for human and agent discoveries. In Lessons preserve existing causal and interference guidance; distinguish bounded managed work from protected skills. Route directly to the applicable specialist for actual authoring, not a compulsory Lessons → skill → Scripts chain. In Retrieve add only missing cues for finding and using capabilities without maintenance. Keep operational checks with System Operations; change it only for a demonstrated gap. Reconcile affected descriptions and examples so suggestions do not trigger writes.
3. **Check source and cost.** Review the diff and local links, run relevant [workspace contract checks](../../../tests/test_workspace_contracts.py), adapt [scenarios](../../../tests/workspace-workflow-scenarios.md) 12, 18i, 22–23 and the fresh-session cases alongside sibling changes. Verify metadata, ownership, affected callers, positive and excluded examples and authorized safe fixtures. Trace a routine checkpoint including indirect mandatory loads against Workstream 3's roughly 400–700-word **total** guidance target, not an additional allowance or hard cutoff. Report unavoidable local overhead. No loss of required checks to hit a number. Static checks do not execute scenarios.
4. **Align documentation when separately authorized.** Integrate only settled refinements into the [one framework](../../../docs/agent-builder-design.md); reconcile affected [manual](../../../docs/agent-core-operating-manual.md), workspace and skill guidance where needed. Installed instructions must stand alone. Keep target and delivered behavior distinct.
5. **Verify adoption separately.** On approved targets establish installed revision, actual discovery, application and effect using §7. Require representative fresh-session reuse and exclusion evidence for claimed routes; a manual fallback is a different route. Report source delivery, documentation, adoption, behavioral acceptance and comparative findings separately. Keep required outcomes open until demonstrated or explicitly waived. No positive performance claim without comparison.

Routine wording, module layout, compatible integration and fixture details belong to the executor. Stop only affected work for unresolved ownership, evidence, confidentiality, authority or safety conflicts. Escalate material changes to intent, architecture, cost or permissions. Save results, gaps and next action only on authorized maintenance.

## 9. Requirements to carry into Workstream 6

Reuse exact source reads, bounded discovery and guarded changed-content writes. Where repeated mechanical work warrants it, expose preconditions, inputs, effects, failure reasons and checks of actual outputs. Support relevant path, structure, link and ownership checks and duplicate-safe recovery. Discovery never executes a capability. Tools cannot judge transferability, confer permission or certify semantic success. Preserve native Markdown and GitHub-only use. No new registry, service, learning telemetry or evaluation subsystem. Workstream 6 owns concrete interfaces and distribution.

## 10. Evidence basis and limits

Prior research informed the design. These are background references from exploration, not delivery dependencies or a new literature review:
- [Reflexion (2023)](https://arxiv.org/abs/2303.11366): verbal feedback can inform subsequent attempts without changing weights.
- [ExpeL (2023)](https://arxiv.org/abs/2308.10144): extract transferable natural-language insights across experience.
- [Voyager (2023)](https://arxiv.org/abs/2305.16291) and [implementation](https://github.com/MineDojo/Voyager): reusable executable skill library in a distinct embodied domain.
- [Letta skill learning (2025)](https://www.letta.com/blog/skill-learning/): trajectory-derived procedural skills and verifier feedback in vendor benchmark experiments; motivation for outcome-grounded reflection.
- [From Raw Experience to Skill Consumption (2026)](https://arxiv.org/abs/2605.23899): average benefit but nontrivial negative transfer, model-dependent skill extraction and consumption; motivates interference checks, not universal efficacy.
- [DejaVuBench (December 2026)](https://arxiv.org/abs/2612.10884): long task-stream memory study; motivation to evaluate actual outcomes rather than assume cumulative improvement.
- [Anthropic skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator): separate trigger and performance evaluation as a useful implementation pattern. [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): selective just-in-time context.
- Hermes/curator and cognitive-science analogies (transfer, cue-to-action, cognitive offloading) were explored as inspirations; adopt selective consolidation and executable offloading, not autonomous background maintenance or claims that LLM agents learn like humans. Specific benchmark figures and every implementation detail from the exploration were not reverified; they are not acceptance targets or dependencies.

The anonymized Devin record reports about 62 KB of root guidance and 78 inline lessons, one truncated automatic excerpt and a missed local lesson. It also describes stale summaries, authority drift and a guarded rerun risk, not observed data loss. One extended session and sampled historical reports cannot establish recurrence, a causal link between truncation and the miss, longitudinal benefit or measured savings. The §7 fixture is illustrative, not a live result.
