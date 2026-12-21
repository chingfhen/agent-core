# Task: Design Ambitious Thinking and Ambitious Execution

**File:** tasks/2026-12/playground/2026-12-16--design-ambitious-and-experimental-building.md
**Created:** 2026-12-16
**Last Updated:** 2026-12-21

## Current

**Priority:** Next
**Status:** Active

**Goal:** Give the human an optional way to pursue more valuable outcomes and entrust agents with complete undertakings without changing the established collaborative workflow, increasing routine supervision or encouraging overbuilding.

**Deliverables:** Design two independent, composable portable Agent Core skills, provisionally named `ambitious-thinking` and `ambitious-execution`. Define concrete techniques, invocation and permission boundaries, how they use existing skills and task context, direct execution and copy-ready executor briefing, and proportionate validation before approved implementation. Preserve the existing file path for continuity.

**Success Bar:** Ambitious Thinking identifies credible opportunities beyond the initial request (including deeper quality and cross-disciplinary approaches) without silently changing consequential human decisions. Ambitious Execution owns an entire authorized outcome, not just individual steps, and works resource-consciously through obstacles, feedback, integration, verification and delivery. The human can invoke either independently or combine them, without drafting a long prompt each time or having to manage routine decisions. Ordinary small tasks and normal collaborative workflows remain efficient and unchanged.

**Chosen Direction:** Human explicitly approved two independent complementary ambition skills on December 21. Thinking and Execution may be designed together in this thread. Skill boundaries, instructions, integration and implementation remain to be agreed. Experimental Building as a third portable skill is not approved: the human questions its standalone value. Prefer rapid reversible prototyping guidance in the Playground workspace initially; revisit a portable skill only on concrete evidence of a recurring gap.

**Current State:** Conceptual exploration only; the user approved keeping both skills in one discussion/task and intends to start a fresh thread from this brief after prioritizing Git Workflow. The six-workstream Agent Builder revamp is closed at source delivery on main, so its current two-skill Retrieve/Sync model is the baseline. The user's successful delegation approach for that undertaking is a representative Ambitious Execution use case, not evidence of a new skill's effectiveness. No ambition skill source, manifest or harness configuration has been changed.

**Next Action:** Resume design with the current skill design guide, relevant existing skills and practitioner evidence; develop and challenge both candidate contracts, starting with execution or another human-selected focus. Compare explicit invocation, proactive opportunities, direct execution versus executor briefing, and optional native goal support. Present the smallest coherent design for human review before production edits.

**Blockers:** None for design. Production skill changes, live tests, publication and adoption require separate approval.

**Permission Boundary:** Task maintenance on canonical Agent Core main was requested. Design/read-only discussion does not authorize implementation, automatic Sync, worker launches, spending, deployments, production edits or live configuration. Actual human authority and stricter project rules prevail.

## Motivation from the prior discussions

The user already practices careful step-by-step engineering: collaborative intent and design, detailed task briefs, then implementation. This is useful for production, but can artificially limit what agents achieve and leave the human responsible for driving each iteration. In 'Explaining AI Agent Coaching' and the subsequent ambition discussion, the human wanted another optional collaboration posture rather than replacing that workflow. They see altitude, depth and range as easily missed during casual/vibe coding, and want concrete ways to elicit stronger outcomes without excessive tokens, unnecessary features or elaborate process. Two independently usable skills are approved in principle: the user may know the destination and only want the agent to execute ambitiously, or want help finding a higher-value goal without authorizing code. Their recent complete Agent Builder revamp mission demonstrates the former: extensive project-specific authority, outcome and constraints combined with reusable execution principles. The desired convenience is a short invocation, direct work or an executor-ready briefing where context must cross sessions; not a mandatory prompt-generation ritual. Native goals and feedback tooling are optional enablers, not the definition of ambition. Build intentionally more valuable outcomes, not merely more delegation.

Playground is a separate Infra-owned environment, which reduces the downside of creative experiments. The user explicitly retained Sprite/OpenCode Mobile and questioned the value of a third general Experimental Building skill; defer it and put rapid prototyping posture into Playground-local guidance. Provider-specific research tools belong to Infra and must not become dependencies of these two skills.

## Design to develop

### Ambitious Thinking
- Distinct job: discover better possibilities rather than simply completing the requested feature. Explore altitude (outcome behind the request), depth (specialist methods and exceptional quality), range (knowledge and methods from other domains), and speed/feasibility where relevant. Aim for higher value, not more features or complexity.
- Example: instead of only implementing a TripVerge voting feature, explore how groups can reach decisions effortlessly. Voting may not be the best mechanism.
- Collaborative exploration: propose compelling alternatives, let human decide material outcome changes; use Intent and Success, Technical Design and Grilling rather than duplicate their ownership.
- Autonomous exploration is an optional separately granted creative latitude, especially in reversible experiments. Within a stated experiment purpose, the agent may select unconventional solutions when the human grants that authority. Keep creative authority distinct from execution autonomy; neither authorizes unrelated production edits or spending.
- Outcome may be a stronger objective, enriched task brief or independently selected direction for authorized execution; not necessarily a prompt or artifact. Avoid mandatory checklists, gratuitous research and scope expansion.

### Ambitious Execution
- Distinct job: deliberately entrust a lead agent with owning a substantial coherent outcome across its implementation, iteration, integration, verification and delivery. It may use adaptive delegation, YAGNI, relevant technical/review skills, existing context retrieval and authorized continuity mechanisms, but subagents are neither necessary nor proof of ambition.
- The Agent Builder revamp case: the human had already finalized six workstreams, entrusted Astra with their entire integrated implementation, authorized scoped publication and checkpoints, required actual verification and review, and forbade reopening settled design. This is ambitious execution without expanded creative authority.
- Offer direct execution in the same session when context and authority suffice, or prepare a concise copy-ready mission for another executor when requested. Combine the reusable behavior with authoritative task context and actual user-specific constraints instead of generating a long generic prompt by default. Preserve precise delivery and exclusion boundaries; never manufacture authority.
- Own routine decisions, resolve obstacles and continue to the agreed success bar when practical; ask only for genuine consequential unresolved human-owned decisions. Use feedback and appropriate tools; stop at diminishing returns, resource constraints or real blockers. Distinguish verified delivery from progress, and hand off safely when continuity is necessary. Honor human-triggered Sync and repository-specific gates; do not introduce automatic bookkeeping or a new project manager.
- Investigate native harness goal support as a possible execution persistence aid. Verify actual available implementation, stop/budget behavior and fit; no dependency on `/goal`, no separate goal.md or custom orchestration unless evidence warrants. Task files retain objectives and decisions; they do not themselves cause execution to continue.

### Boundaries and validation
- Preserve separate creative and execution authority; examples include collaborative thinking + autonomous execution, fixed vision + autonomous execution, and explicitly delegated creative exploration + autonomous execution. Save meaningful choices in existing tasks only through authorized maintenance.
- Compare against existing Intent and Success, Technical Design, Grilling, Adaptive Delegation, YAGNI and ordinary execution. Avoid redundant skills, forced worker use, evaluation systems, task decomposition and generic slogans.
- Representative cases: trivial production typo (no extra work); TripVerge feature (valuable opportunity without unauthorized expansion); complete approved Agent Builder revamp (execution ownership); open-ended Playground app (creative autonomy only when granted); uncertain interaction design (build a reversible experiment where useful). Evaluate actual useful outcome, human supervision, correctness, unnecessary scope and total resource use when separately authorized.
- Playground guidelines and shared tools are separately owned: [Playground workspace](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-16--design-playground-workspace.md) and [shared tooling](https://github.com/chingfhen/agent-workspace-infra/blob/main/tasks/2026-12/terra/2026-12-16--equip-shared-agent-workspace.md). Do not turn project-specific stack/provider/preview guidance into global portable skills. An experimental posture is useful, but a third skill is deferred pending evidence.

## Resume Context
### Required before developing the skill contracts
- [Skill design guide](../../../docs/skill-design-guide.md) and [steward contract](../../../AGENTS.md) — canonical skill ownership/design and permission rules.
- [Agent Builder design](../../../docs/agent-builder-design.md), [Retrieve](../../../skills/agent-builder-retrieve/SKILL.md), [Sync](../../../skills/agent-builder-sync/SKILL.md) — current continuity and human-controlled maintenance contract.
- [Intent and Success](../../../skills/intent-and-success/SKILL.md), [Technical Design](../../../skills/technical-design/SKILL.md), [Grilling](../../../skills/grilling/SKILL.md), [Adaptive Delegation](../../../skills/adaptive-delegation/SKILL.md) — adjacent responsibilities, avoid duplication.
### Conditional
- [Agent-led verification](../../2026-11/verification-design/2026-11-11__evaluate-agent-led-verification.md) — capability-first direction; no compulsory evaluator.
- Practitioner inputs: https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/ ; https://x.com/addyosmani/status/2132737146096353512 ; https://openai.com/index/harness-engineering/ ; https://www.anthropic.com/research/harness-design-long-running-apps ; https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/ . These are research inputs, not proof of proposed skill effectiveness; verify material claims when needed.

**Resume cue:** Resume Ambitious Thinking and Ambitious Execution in `chingfhen/agent-core`. Apply Intent and Success and Technical Design Explore if requested; continue design before implementation, using the completed revamp as a concrete execution example. No need to retrieve old chats for already captured decisions.
