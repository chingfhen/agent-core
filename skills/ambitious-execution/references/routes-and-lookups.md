# Routes and lookups

Read when verifying a proposed native route or when public evidence could change
the allocation. Refresh on first substantial use where it matters or when the
route, tools, plan or evidence changes. Otherwise reuse applicable checked state.

## Check the target, not just the catalogue

Use the target OpenCode Location's authorized read-only model, agent and tool
discovery (e.g. the native picker or exposed tool descriptions). Resolve the
lead's model selection and any human action. For a worker, match the exact
provider-qualified selectable ID and material variant, then verify that the
actual `subagent` surface can select it, or that the chosen native agent is
already bound to it. [OpenCode's agent docs](https://opencode.ai/docs/agents/#model)
describe parent inheritance when no model is configured. Do not infer an
override from another client, a public alias, or a prior session. Keep changed
or unverified conditions with the assignment; leave actual dispatch and
integrated checks to the authorized executor.

## Look up only decision-changing evidence

Use the verified Python 3.10+ interpreter and the loaded skill's base directory:

```text
"<verified Python>" "<skill directory>/scripts/livebench.py" --category coding --model deepseek-v4.1-flash-1214
"<verified Python>" "<skill directory>/scripts/go_catalog.py" --route opencode-go/deepseek-v4.1-flash --route opencode-go/deepseek-v4.1-flash-fast
```

- **Fit:** The [LiveBench helper](../scripts/livebench.py) compares exact
  benchmark IDs within one release. Repeat `--category` or `--model` as needed.
  Use Long Agentic (`long_agentic`) for sustained tool work, Coding for bounded
  tested changes, and the relevant suite otherwise. The vetted pin is 2026-12-16,
  not a latest-release promise. If a newer release matters, confirm its date
  from the [official board](https://livebench.ai/) and pass `--release YYYYMMDD`.
  A failed requested release never falls back silently. Keep release and effort
  caveats and label any deliberate reuse of dated evidence. A benchmark ID or
  normalized USD cost does not establish route equivalence or quota draw.
- **Go economics:** The [Go helper](../scripts/go_catalog.py) reports only the
  requested exact IDs. Inspect base text and cache rates, published conditional
  multipliers and the plan's model-specific included usage together.
  Conditions are reported as published, not evaluated; check the source for
  other pricing rules such as context-based overrides if they matter. `null`
  is missing, not zero. A missing route or malformed row is marked separately;
  an ambiguous or unreadable catalog fails rather than substituting data.
  [Go paid routes share an allowance](https://opencode.ai/docs/console/go#usage-limits);
  relative draw depends on route and billable mix. Published included usage is
  not remaining balance, an enforced cap, or observed draw.
- **Plus:** Use native discovery and [official ChatGPT/Codex model guidance](https://developers.openai.com/codex/models).
  API pricing does not establish Plus access or consumption. Check an already
  authorized meter or ask only when remaining capacity would change the plan.
  A [shared Plus meter](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
  and Go's allowance can bind before completion; neither fresh quota nor an
  authorized continuation route should be assumed.

Both scripts make bounded public reads without credentials, task payloads or
persistent state. If evidence is unavailable, keep the choice explicitly
conditional, reuse verified dated evidence with its limits, or choose direct
execution. No standalone dispatch experiment is needed.
