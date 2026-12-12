---
name: action-clarity
description: >-
  Restore clarity about the current situation, what needs to happen next, and
  who needs to act. Use on request at any point in a conversation, task,
  project or workspace, especially when the human is unsure of their next
  action, the agent's responsibilities, other parties' actions or blockers.
  Single-turn, read-only briefing; not execution or task maintenance.
disable-model-invocation: false
---

# Action Clarity

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

## Job and boundary

Make the next decision and division of work obvious without making the human
reconstruct the underlying work. A bare invocation addresses the current
conversation or undertaking; a named task, project, workspace or responsibility
narrows or broadens the briefing accordingly. Use whenever requested, not only
when returning to work. No motivational coaching, standing communication mode,
backlog dump or compulsory commitment.

This is a read-only, request-scoped helper. It authorizes relevant information
retrieval and bounded read-only inspection, not task edits, new records,
reprioritization, implementation, tests, external actions or other execution.
Preserve existing permissions; suggesting an action neither authorizes it nor
revokes prior approval. Stop after the briefing. Subsequent execution or
maintenance belongs to the appropriate workflow.

## Reconstruct what matters

Use the current conversation first: the objective, recent developments, decisions,
evidence and constraints may already be sufficient. When material context is
missing, follow applicable AGENTS.md routing and selectively consume relevant
tasks (execution state), docs (settled meaning), KB (reusable knowledge),
Operations (system context) and actual code, PRs or live read-only evidence.
Read the underlying relevant records, not just index summaries; ordinary
retrieval does not require Agent Builder or its maintenance references.
Do not scan every source, redo research or run an exhaustive preflight.

Reconcile claims by their authority and evidence, not timestamp alone.
Distinguish intended from actual state, proposed from approved decisions,
reported completion from verified outcomes, and current evidence from stale
records. Locate the immediate issue within the outcome it serves. Surface
material conflicts, access gaps or unknowns rather than invent progress or
silently resolving a human-owned decision. Verify selectively only when it
changes the briefing; otherwise qualify the limitation.

## Clarify actions and ownership

Identify the next consequential move, blockers and dependencies; distinguish
what is ready now, what can proceed independently, and what must wait. Prefer
progress toward the actual outcome over merely repeating task priority or
enumerating the backlog. Preserve approved priorities and constraints; label
suggested changes rather than treating them as accepted.

Assign actions to the human, agent or relevant other party based on actual
responsibility, capability, authorization and readiness. Identify uncertain
ownership as proposed or unknown. Do not make the human coordinate or perform
work the agent can legitimately handle. Separate human decisions, permissions
or inaccessible actions from agent-owned investigation, routine judgment and
execution. Distinguish required actions from recommendations and optional work;
where another party is blocking progress, explain who or what clears it and
what can happen in parallel. If no human intervention is needed, say so.
An agent-owned action in the briefing is not a claim of execution or a promise
of background work.

## Communicate for immediate use

Lead with the bottom line: where things stand relative to the goal and what
matters next. Make the division of work easy to scan, normally grouping actions
by owner (You, Agent, relevant other parties) or using a compact equivalent.
Make the immediate recommended move, human decision or explicit no-action-needed
outcome unmistakable. For consequential decisions explain enough of the reason
and trade-off to support judgment; include dependencies, permission gates,
uncertainty and evidence pointers where they change the next move.

These are information priorities, not required headings or a fixed template.
Use plain language, short prose, bullets, tables or native presentation features
as useful; omit empty sections, irrelevant history, duplicated status and low-value
detail. Keep essential meaning accessible without relying on color or a specific
renderer. Match depth to the situation; a simple answer may be only a few lines.
The briefing itself makes consequential choices and their grounded reasons visible;
no extra receipt or decision log.

**Success:** Can the human understand the situation, tell what genuinely requires
their involvement versus what the agent or others should do, and confidently
decide how to proceed without reconstructing the underlying work? If not,
resolve a material gap or make it explicit rather than filling space.

Nearby jobs: human-understanding repairs communication; resolve-human-blockers
helps the human clear a specific execution-time obstacle; intent-and-success and
technical-design develop consequential decisions; Agent Builder maintains durable
context. Action Clarity consumes context and clarifies coordination without
taking over those jobs.

## Design basis

Situational awareness (Endsley, 1995, [Toward a Theory of Situation Awareness
in Dynamic Systems](https://doi.org/10.1518/001872095779049543)) motivates
understanding state, meaning and likely next developments. Structured handoffs
such as I-PASS ([Starmer et al., 2014](https://doi.org/10.1056/NEJMsa1405556))
inform explicit action lists and contingencies; the [CDC Clear Communication
Index](https://www.cdc.gov/ccindex/) informs putting the main message and action
up front. Adopt the useful principles, not the full methodologies or a mandatory
research step. Skill effectiveness remains unvalidated.
