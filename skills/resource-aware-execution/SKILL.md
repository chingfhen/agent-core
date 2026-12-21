---
name: resource-aware-execution
description: >
  Manually attach before substantial or resource-constrained work for advice
  on a lead model and effort, useful worker routes, and whether the available
  resources can support verified completion.
disable-model-invocation: true
---

# Resource-Aware Execution

Advise only when the human deliberately invokes this skill, for example
`@resource-aware-execution Advise on the resource setup for this task` or an
equivalent manual attachment. A model loading the known ID, a plain-text mention
without attachment, or an ambitious task alone does not trigger advice, discovery,
or other supporting work. Briefly acknowledge this skill and any supporting
references actually loaded. Advise before execution or on requested reassessment;
the executor uses the resulting strategy without a recurring advisor pass.

## Start with the actual setup

Use the task's outcome, scope, quality and verification requirements. Retrieve
the current **AI Execution Resource Profile** by exact identity in the human's
configured private KB (directly or via Agent Builder Retrieve). Reuse relevant
verified setup and comparable outcomes. Investigate only gaps that could change
the recommendation.

On first use, try authorized read-only native discovery before asking one compact
question about confirmed subscriptions/routes, data and spending limits, and
separate consent for any needed public lookup or profile write. No inferred
entitlements. Prefer the actual workstation's native picker, CLI or API; verify
the provider-qualified ID, model/variant, tools/context requirements, and
operator selection versus worker override when material. Use authorized official
provider terms to clarify consequential gaps. Separate reported or documented,
discoverable/configured, and observed successful. Catalog listings alone do not
establish access or an independent meter. Recheck changed routes or stale
evidence; a decision-changing worker probe needs separate explicit authority
for the route, data and limit. Use a harmless bounded result, actual
provider/model/effort metadata where available, and parent receipt. Dispatch
alone does not establish billing independence or recovery.

## Recommend a workable allocation

- Choose one accountable lead and effort that can sustain the work. Start from
  the established eligible route; prefer pertinent verified outcomes over rank.
  Consider a few alternatives that meet capability, tools, privacy and spending
  constraints. Keep tightly coupled work with one lead. Propose a worker's real
  route, effort and bounded contribution only when its benefit or independently
  metered capacity justifies duplicated context, coordination and rework. The
  lead integrates and verifies; Adaptive Delegation owns actual dispatch.
- Plan with a fresh full allowance on each confirmed subscription, including a
  fresh five-hour window where applicable, unless current evidence says otherwise.
  Longer windows still bind; models, sessions and the advisor can share a meter.
  Budget for integration and final checks. Use phase-specific effort, a decisive
  early check or existing deterministic tools when they materially improve
  feasibility. Say whether one run is credible, uncertain or unlikely. When
  needed, give a condition for additional authorized capacity or operator
  resumption from the last verified state; check uncertain effects before replay.
  A stopped lead cannot switch itself.

For a choice that needs external evidence, prefer [LiveBench 2.0](https://livebench.ai/)
for the relevant contribution: **Long Agentic** for sustained multistage tool work;
**Coding** for bounded tested fixes; **Research** for evidence and synthesis;
**Design** for visual documents, PDFs and presentations (not UI/UX);
**Browser Use** for interactive web operations; **Data Analysis** for structured
analytical tasks; **Reasoning** for discrete problems. Coding and Reasoning scores
alone do not establish long-horizon capability.

Use a verified Python 3.10+ interpreter and the loaded skill's base directory:

```text
"<verified Python>" "<skill directory>/scripts/livebench.py" --category long_agentic --model gpt-6.2-sol
```

Repeat `--category` or `--model` for a short comparison; use `--release YYYYMMDD`
only when another published release matters. Use exact benchmark IDs; qualify
unmapped variants or effort as approximate or missing. Keep release and effort
notes in view: small gaps, zeroes and normalized benchmark costs do not establish
task success, endpoint price or subscription draw. Send no private inputs. If the
lookup is unavailable or unhelpful, use applicable local evidence or a few
authorized comparable public rows, and state the uncertainty.

## Leave a useful strategy and learn from outcomes

Return a concise **Execution Resource Strategy**: lead provider/model/effort and
operator action, useful workers and assignments or none initially, feasibility
assumptions and resume contingency, evidence, uncertainties and any decision
needed. Update one section in the existing task only with task-write authority;
otherwise give copy-ready advice in chat. Recommendations grant no execution,
spending, configuration or data-transfer authority. A credential, balance or
fallback is no grant; require verified billing-path enforcement for any hard cap.

With covering consent, Agent Builder Sync and its KB procedure create or update
the single managed profile, `managed/YYYY-MM-DD--ai-execution-resource-profile.md`
(actual creation date, stable path and KB index link). Prefer the confirmed
existing artifact; if the KB is inaccessible, advise in chat and report the
save limitation. Keep confirmed and prospective routes distinct. Record only
useful terms/meter groups, constraints and preferences, eligible model/effort
mappings and dated workstation/harness evidence, plus configurations that helped
or failed on comparable verified work. During requested review or covering Sync,
retain meaningful changes, interruptions, rework and readily available usage
with relevant outcome links. First-use consent does not cover future writes.
No automatic saving, credential/history storage, or use of the profile as a
permission store.
