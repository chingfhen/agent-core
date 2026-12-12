# Task: Redesign YAGNI around total simplicity

**File:** `tasks/2026-12/skill-design/2026-12-10--redesign-yagni.md`
**Created:** 2026-12-10
**Last Updated:** 2026-12-12
**Priority:** Next
**Status:** Active

**Goal:** Preserve deliberate minimalism while making YAGNI naturally useful within the human's existing workflows, without additional supervision or sacrificing agent judgment.

**Deliverables:** Refine the existing principle-first skill's activation, decision ownership and visibility; reconcile its catalogue entry and task state. Retain a small representative comparison plan.

**Success Bar:** Choose the least burdensome adequate solution over its useful lifetime, retaining correctness, maintainability, security, explicit requirements and necessary verification. Proactively recognize potential overengineering, assess rather than assume it, contribute meaningful alternatives in collaborative exploration, independently select approaches within delegated scope, and make selected YAGNI alternatives visible without unnecessary approval or interruption.

**Chosen Direction:** Keep YAGNI as an independent, composable, proactive challenger of potentially unjustified complexity in technical solutions, execution plans and implementations. The human approved the behavioral design discussed below and delegated description wording and routine authoring decisions to the steward. No mandatory selectable questions, new modes, fixed ladders or additional workflows.

**Current State:** The initial principle-first rewrite and catalogue update were published in commit [536467c](https://github.com/chingfhen/agent-core/commit/536467c6137a66b20389e8b8a34f16422ffa2f37). The fixed ladder, one-line/shortest-diff preference, mandatory comments, output ceiling, arbitrary test quota, intensity levels and automatic session persistence were removed. The approved runtime-behavior refinements were implemented in the canonical skill and catalogue in the 2026-12-12 implementation change. Source review against the approved design and scoped publication checks are the verification for this phase. Behavioral effectiveness, fresh-session discovery and installed copies remain unverified.

**Next Action:** Observe activation, decision quality and visibility during normal use after authorized harness adoption. On separate human authorization, conduct the representative comparison below if useful. Do not reopen agreed decisions or introduce unrelated workflows.

**Blockers:** No source implementation blocker. Separate harness adoption and behavioral experiments require applicable authorization.

## Approved behavioral design (2026-12-12)

YAGNI's distinctive job is to contribute a materially simpler alternative to an ongoing technical or execution workflow, not to own exploration, planning or execution. The human normally uses Intent and Success to clarify the outcome, sometimes uses Technical Design to explore or develop solutions, and often delegates implementation directly after settling intent. YAGNI should be useful without manual invocation in those workflows.

### Activation and assessment

- Proactively invoke on credible suspicion of disproportionate or unjustified complexity in a proposed technical solution, execution plan or implementation, including speculative capabilities, premature abstractions, unnecessary infrastructure, avoidable work or overlooked existing capabilities. Manual invocation remains available.
- Invocation is a hypothesis, not a finding: assess whether the complexity is justified by actual requirements, constraints, foreseeable change and total lifetime burden. Do not equate complexity itself with overengineering.
- If a credible materially simpler approach exists, consider it fairly against the current approach; identify an existing option rather than inventing duplicates. If none exists, or complexity is justified, continue normally. Do not force a YAGNI option or an exhaustive exploration.
- Focus on means to achieve intended outcomes, not independent intent or scope discovery (owned by Intent and Success). No indiscriminate activation for unrelated work or merely because options exist.

### Decision ownership and visibility

| Context | Agreed behavior |
| --- | --- |
| Collaborative solution exploration (especially Technical Design Explore; also relevant Develop discussions) | Explicitly present the meaningful **YAGNI alternative** and its benefits/trade-offs as a contribution to the primary workflow. Other options remain owned by that workflow; do not force a YAGNI choice. |
| Intent established; plan/implementation details delegated or undecided | Independently evaluate the YAGNI alternative and choose the best approach. "Execute", "proceed", "implement" or equivalent is not a reason to ask again about routine choices already delegated. |
| Plan or requirements already agreed, execution not yet begun | Preserve settled choices. If YAGNI identifies a materially better alternative that would change an agreed decision, offer to discuss it with the human; explain the advantage if invited. Do not silently substitute or automatically reopen settled work. |
| Execution authorized and plan agreed | Honor the plan; autonomously simplify only undecided details within authorized discretion. Do not silently alter settled choices. Existing material safety, feasibility, permission and scope gates remain; stop or escalate when those genuinely require it, not merely to present an alternative. |
| YAGNI alternative selected, including autonomous work | Explicitly communicate what was simplified and the reason in ordinary conversation, e.g. "YAGNI applied: reused the existing scheduler instead of creating a separate service." Never silently apply a selected YAGNI alternative. No mandatory format or duplicate receipt. |
| No worthwhile alternative | Continue normally after the universal skill-load acknowledgement; no additional no-op report or invented alternative. |

Observability is not approval. Preserve the universal grouped skill/reference-load acknowledgement. Do not add special selectable-question rules (unlike Grilling), mandatory questions, new approval gates or a separate reporting workflow. Host interaction choices remain discretionary when useful. Apply to the relevant task by default; explicit ongoing session use remains available until stopped.

### Authoring scope

The steward owns concise description wording and the skill's discoverability. Candidate description from the discussion (refine wording if needed without changing the approved trigger):

> Proactively assess potentially unnecessary complexity in technical solutions, execution plans and implementations. Use when there is reason to suspect overengineering, speculative work or a disproportionately burdensome approach, or when explicitly asked to apply YAGNI. Contribute materially simpler alternatives where justified, respecting established intent, decisions and delegated authority.

Keep the existing lifetime-burden principles and safeguards: correctness, reliability, security, privacy, accessibility, explicit requirements, actual operational/physical constraints, necessary verification, reversibility and evidence-based judgment. Do not optimize for lines or files. Preserve communication flexibility. Update only YAGNI and directly affected catalogue/task/index metadata; no changes to Intent and Success, Technical Design, Grilling, other skills, global guidance, harnesses or consumer projects. Initially rely on model-discoverable description rather than adding cross-skill routing rules; reassess from real activation evidence if necessary.

## Representative comparison plan

For a separately authorized comparison, use identical representative scenarios and context for no skill, the pre-redesign skill (Git history), and the refined skill. Blind review where practical; no benchmark framework or compulsory evaluation during ordinary work. Test both activation and downstream behavior, not merely source wording.

- Collaborative Explore: meaningful simpler alternative is clearly identified without owning the whole comparison; a non-YAGNI option can win.
- Delegated implementation with intent only: choose the better route without a redundant question; explicitly report a selected YAGNI alternative.
- Locked plan before execution: offer a materially better alternative without replacing the agreed plan; during execution respect settled choices and simplify undecided details only.
- Necessary complexity (e.g. payment verification, reliability or required infrastructure): assess and retain justified complexity without manufacturing an alternative.
- Existing capabilities, repeated validation, dependencies and operational automation: evaluate total burden rather than fewer lines or components.
- Unrelated routine work: no unnecessary activation or reporting.

Compare activation relevance, decision quality, correctness, maintainability, verification, adherence to approved scope, avoidable human interruptions and visibility of selected alternatives. Source inspection is not evidence of behavioral compliance; fresh-session/harness discovery and normal usage remain to be observed.

## Permission boundary

The 2026-12-10 authorization covered the first rewrite. The 2026-12-12 audit-only sync preserved the agreed refinement, followed by the human's explicit instruction to implement YAGNI into main. That instruction authorizes the scoped source, catalogue and task/index reconciliation and publication to main. No workers, experiments, spending, harness installation, consumer migration or other external changes are authorized. Preserve narrower repository and workplace rules.

## Resume context

Read [Agent Core steward guidance](../../../AGENTS.md), [approved guiding principles](../../../docs/skill-design-guide.md#guiding-principles), [current YAGNI](../../../skills/yagni/SKILL.md), and [skills catalogue](../../../docs/skills-catalog.md). Relevant ownership contracts: [Intent and Success](../../../skills/intent-and-success/SKILL.md) and [Technical Design](../../../skills/technical-design/SKILL.md). Load Agent Builder and tasks.md for authorized execution/maintenance, and docs.md if updating the catalogue. The preceding source versions are recoverable from Git history.

**Resume cue:** Resume the YAGNI redesign task to review observed behavior or perform separately authorized representative validation.
