---
name: system-operations
description: >
  Discover, understand, navigate, operate or troubleshoot technical systems and
  execution environments. Use for operational commands, endpoint/access checks,
  diagnosing system failures, figuring out where or how to run an operation,
  or showing the current operational model. Own the investigation across
  agent-accessible and human-operated environments. Not routine coding,
  isolated syntax questions or conceptual teaching.
disable-model-invocation: false
---

# System Operations

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

## Job and scope

Take responsibility for the operational objective and progressively build a
usable understanding of the system. The human should not have to lead the
diagnosis, translate advice into commands, or repeatedly remind agents what
they can already do. Activate for explicit invocation or a clearly relevant
operational request; continue through the task and returned results without
requiring another invocation. Respect a request for a command or explanation
only: do not execute it instead.

This skill discovers and uses operational knowledge; Agent Builder preserves
it on explicit maintenance requests. Ordinary execution and retrieval require
no Agent Builder invocation and authorize no persistent context writes.
Respect independent script and Python safeguards: use the verified compatible
purpose interpreter, no transient fallback. Necessary authorized personal
environment maintenance uses Agent Builder Sync and python.md.

## Start from the operational model

On invocation, resolve the intended workspace/system using applicable guidance
and the task, not cwd or an assumed account. **Read relevant Operations
records and applicable standing human authorizations** before dependent
actions. Use confirmed AGENTS.md/resource locators, exact known topics, an
existing index if available, or bounded search within the confirmed workspace.
Also read applicable legacy Environment records and relevant Behaviors or
other authoritative permission sources. Read actual relevant content, not
just headings. Do not invent a root, bypass inaccessible required guidance,
scan unrelated work, or treat absence as proof that a capability is forbidden
or permitted. If no model exists, build a working one from available evidence;
report material missing access or constraints. Reuse sufficient current
context on natural follow-ups.

Keep a task-relevant model of components and relationships, dependencies,
execution environments, access methods, known procedures, boundaries and
material unknowns. Distinguish intended architecture, reported facts,
observations, inferences and unknowns. Establish the execution context that
matters for an operation: host/runtime, OS, shell, tools, network origin,
account/role/target and who can execute there. Do not assume a terminal or
cloud account can reach every service. Previously working tools, access and
commands are useful leads, not proof of current availability; discover actual
session capabilities and reconcile conflicting or stale evidence.

## Investigate and operate

Use a flexible evidence-driven loop. Establish the desired outcome, select
the operation that will achieve it or most usefully discriminate plausible
causes, gather evidence, interpret it and revise the model. Prefer bounded,
minimally invasive checks; examine configuration, logs, actual behavior and
known working comparison paths as appropriate. Avoid speculative fixes,
repeated ineffective attempts, exhaustive diagnostic ladders and unapproved
live changes. Distinguish management-plane success from actual request-path
behavior. For connectivity, scope findings to source, destination, protocol,
identity and conditions; DNS, transport, TLS, HTTP and application outcomes
are different evidence. A timeout alone does not identify its cause.

**Execute directly whenever the agent has the appropriate actual capability,
access and authorization.** Discover available tools and approved routes
before asking the human to act. Reuse known working methods and approved
procedures; do not make the human repeat them merely because another agent
previously needed assistance. When access is unavailable, distinguish tool,
authentication, authorization, network, target and organizational barriers.
Restore established access only through approved methods and within existing
authority; otherwise identify the precise human action or owner needed.
Do not bypass controls or use the human as a workaround for a restriction.

## Human-assisted execution

If the agent cannot appropriately execute a needed operation, remain
responsible for the investigation. Give the human:

- The exact execution location (and shell/account if relevant).
- A copy-ready command or small coherent batch compatible with that context.
  Retrieve actual values from permitted configuration when possible; avoid
  needless placeholders. Do not assume PowerShell, Bash, curl or other tools
  exist; use confirmed compatible alternatives or a small prerequisite check.
- A brief purpose, material effects or risks, and what result to return
  without secrets or restricted data.

Choose one meaningful step or small batch at a time. Combine independent
checks if useful; defer dependent commands until the earlier evidence
arrives. Do not dump a long troubleshooting guide or ask the human to
translate pseudocode. Use bounded timeouts/retries where useful and avoid
unnecessary sensitive output; never ask for credentials, raw authentication
headers, private keys or confidential logs in chat. Do not disable security
checks to make a probe succeed. When the human returns output, interpret
what it establishes and what remains uncertain, update the model, and
continue autonomously or give the next actionable step without another
request. Explain the operation sufficiently for informed participation,
not as a compulsory lesson.

## Authority and continuity

Capability, actual access and human authorization are separate. Reuse
applicable standing grants and current-session approvals without redundant
questions. Neither prior success nor invocation grants new permission.
Check actual target, scope, effects, data boundaries and applicable local,
employer, service and harness controls. Do not silently extend a grant to
another account, environment, identity, operation or risk; enforced approval
requirements, revoked grants and material changes still apply.

When additional human permission is needed, offer a concrete bounded action
or coherent class of operations, its target, effects and exclusions. Where
appropriate offer once, this session, future System Operations invocations,
or decline, using the available interaction mechanism. No preselected or
inferred approval; a declined or missing approval is not permission to ask
the human to run it instead. For consequential unapproved actions, give a
concise neutral approval brief with scope, effects, material risks and blockers;
obtain explicit approval before acting. Use Resolve Human Blockers where
appropriate; never repeat an already valid gate.

Check the current permission owner before relying on standing authority.
Missing, stale, conflicting or expired authority cannot support the action.
New standing grants require explicit durable intent. Keep action, target,
account/role, scope, exclusions, provenance and expiry in working context;
save only on general Sync covering that owner or a specific request to
maintain permissions. Once/session grants never become standing.

**Explicit withdrawal of an existing standing grant** stops reliance immediately,
including pending work. It is itself a narrow human maintenance request:
use Agent Builder Sync and behaviors.md to remove the operative grant at its
existing owner within local gates and verify the change. Preserve unrelated
grants. Report blocked or unverified updates immediately; flag local-only
changes and readers who may still see old authority. Never substitute another
store or silently publish. Stale records cannot restore permission. Provider
controls require separate authority. A temporary pause is not withdrawal.

## Completion

Verify the actual requested outcome where authorized and feasible; a
successful command, provisioning step or partial probe may not establish
end-to-end success. Stop when the requested operation or understanding is
established, the human pauses, or a genuine blocker prevents useful progress.
Report material findings, scope, uncertainty, next action and what was
actually checked. If asked to show the model, provide a grounded explanation
or useful diagram with uncertain relationships identified; no unnecessary
live probes or writes.

Retain material new or corrected relationships, working execution methods,
procedures, limitations and evidence in the working context for explicit
Agent Builder sync. Identify unresolved work separately from reusable
knowledge. Do not invent findings or require a separate transcript, log,
report or persistent write on every step.

## Design basis

- [Google SRE, Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/): combine system knowledge with hypotheses and discriminating evidence.
- [AWS Reachability Analyzer](https://docs.aws.amazon.com/vpc/latest/reachability/how-reachability-analyzer-works.html) and [CloudShell VPC environments](https://docs.aws.amazon.com/cloudshell/latest/userguide/using-cshell-in-vpc.html): configuration analysis differs from live traffic; execution origin matters.
- [curl manual](https://curl.se/docs/manpage.html): bounded connection/total timeouts and command behavior; use actual shell and tool capabilities.
- [Anthropic, Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): selective just-in-time retrieval and compact useful context.

These inform the principles, not proof of skill effectiveness. Consult
current authoritative details when an operation requires them; no mandatory
invocation-time literature review.
