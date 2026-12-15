# Task: Design ambitious and experimental building skills

**File:** tasks/2026-12/playground/2026-12-16--design-ambitious-and-experimental-building.md
**Created:** 2026-12-16
**Last Updated:** 2026-12-16
**Priority:** Next
**Status:** Active

**Goal:** Help the human and agents pursue substantially more valuable, ambitious outcomes when justified, and discover possibilities through working experiments, without changing the human's established skills-based collaboration workflow or increasing routine supervision, unnecessary scope, token consumption, or process.

**Deliverables:** A reviewable proposal for the smallest coherent portable skill set (candidate names `ambitious-building` and `experimental-building`), including concrete invocation triggers, distinct responsibilities, scope and permission boundaries, interaction with existing skills, short example transformations of real requests and proportionate adoption checks. Recommend one, two, an existing-skill extension, or no new skill if evidence warrants it. Subsequent approved skill implementation must reconcile the canonical manifest/catalogue, live references and tests under the steward contract; installation/adoption is separate.

**Success Bar:** A fresh agent can identify when creative expansion has meaningful marginal value, help the human formulate a stronger desired outcome, and then deliver appropriately ambitious authorized work without excessive requirements interrogation, task decomposition, unnecessary features, forced evaluations or wasted tokens. An experimental request produces an interactable working artifact where appropriate rather than a merely plausible design, while ordinary production and small engineering tasks remain efficient and unchanged. The human does not have to remember a special workflow to benefit.

**Chosen Direction:** Human supports exploring multiple complementary portable skills, and specifically likes separating ambition from experimental building. Names, exact division, activation and final skill text are not approved for production. Existing Agent Core workflow remains the default; C (a separate adaptive planning workflow) is dropped because Sync/Tasks already reconcile plans against evidence.

**Current State:** Multi-turn design conversation established the motivation, examples and principles below. No skill source, manifest, harness configuration or code has been changed.

**Next Action:** Resume with the current skill design guide, relevant skill files and practitioner sources. Develop candidate contracts and compare the boundaries against existing skills; present a concise recommendation for human review before any production edits.

**Blockers:** None for design. Production skill changes, tests involving new environments, publication and live harness adoption need their own approval.

## Permission boundary
- This saved task is explicitly authorized on Agent Core main. Future work is design/read-only until implementation approval. No permission expansion, automatic sync, worker launch, spending, deployments or unrelated edits.
- Human retains meaningful outcome/scope decisions; routine implementation details remain agent-owned. Respect existing Grilling constraint against interruptions during authorized autonomous execution.

## Design to develop
The human observes that strong agents may be capable of far more than they ask, but cannot be expected to know what is possible or review every technical detail. They want the agent to proactively propose opportunities and take on meaningful authorized outcomes. The human is productive and avoids overbuilding in ordinary engineering; this remains a strength. Playground should permit creative latitude and cheap reversible experiments, not unlimited spending or arbitrary complexity.

Candidate 1 — Ambitious Building:
- Portable across production, Playground and other suitable work. Find opportunity where the initial request undershoots achievable user value, quality, completeness or insight. Ambition may be deeper polish, speed, usefulness, or an entire coherent experience, not more features or a larger stack.
- In collaboration, surface a compelling alternative or ask a small number of high-value selectable questions via Grilling only where preferences/authority matter. Existing Intent and Success owns refining human-owned goals; do not duplicate it or silently modify accepted scope.
- During authorized execution, exercise initiative within the agreed outcome, permissions and cost bounds; no autonomous general scope expansion, unnecessary broad audits or mandatory extra worker/model calls. Propose consequential expansions separately.
- Establish an appropriate stopping point and demonstrate material claims. For simple fixes, exact instructions, urgent tasks, routine maintenance, regulated/work constraints or already-sufficient scope, direct execution/no activation is valid. Resource-aware means consider total token use, retries and human interruption cost, not just output size.

Candidate 2 — Experimental Building:
- Portable experimental posture for reversible prototypes, divergent discovery (find possibilities) and convergent discovery (compare candidate experiences). Prioritize learning and working behavior; prefer representative synthetic data, isolated state and interactive artifacts when they help resolve uncertainty.
- Build a convincing end-to-end slice or larger experiment when worthwhile; let the model choose how to build it, iterate and verify. Do not impose a mandatory plan, prototype, variants, phases, evaluator, demo recording or discard. Reuse suitable code or replace it when cheaper; preserve findings and decisions via existing authorized Agent Builder maintenance.
- Use the same Grilling, Intent and Success, Technical Design, Adaptive Delegation, Agent Builder, frontend/code skills and ordinary execution. Different priorities, not a parallel workflow. Distinguish experiment from maintained production system, real from simulated integrations and actual evidence from claims.
- Workspace-specific rules/tools belong in Playground guidance and Workspace Infra, not the portable skill.

## Compare and validate
Use realistic cases: trivial production typo (no expansion), real TripVerge feature (offer one high-value opportunity, respect authorization), open-ended mobile game (ambitious autonomous build within environment), interactive voting design with uncertain taste (artifact beats long discussion), cost-sensitive low-risk fix (stop after adequate evidence). Compare ordinary agent, one combined skill, two independently triggered jobs, and existing-skill refinement. Explain actual distinct jobs rather than preferring skill count. Evaluate representative fresh sessions when separately authorized; observe unwanted scope, human prompts, useful outcome, token/time burden and fit with current guidance. No permanent evaluation system or numerical budget invented.

## Resume context
- [Skill design guide](../../../docs/skill-design-guide.md#guiding-principles) and [steward contract](../../../AGENTS.md) — canonical design and permission rules.
- [Intent and Success](../../../skills/intent-and-success/SKILL.md), [Grilling](../../../skills/grilling/SKILL.md), [Technical Design](../../../skills/technical-design/SKILL.md), [Adaptive Delegation](../../../skills/adaptive-delegation/SKILL.md) — existing responsibilities, read as needed.
- [Playground workspace design](2026-12-16--design-playground-workspace.md) — approved local architecture; [shared agent capabilities](2026-12-16--equip-shared-agent-workspace.md) — tool/environment ownership.
- [Existing agent-led verification](../../2026-11/verification-design/2026-11-11__evaluate-agent-led-verification.md) — no compulsory evaluator; capability-first direction.
- Research inputs: https://x.com/addyosmani/status/2132737146096353512 (Addy's Dec 15 article supplied by human: ambitious outcomes, self-play, interactive artifacts, minimal orchestration, repeatable checks, ask what was missing); https://openai.com/index/harness-engineering/ ; https://www.anthropic.com/research/harness-design-long-running-apps ; https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/ . Practitioner evidence is design input, not proof of skill effectiveness. Refresh material claims if necessary.

**Resume cue:** Resume the Playground skill-design task in Agent Core; develop and challenge the candidate ambition/experimentation skills before implementation.
