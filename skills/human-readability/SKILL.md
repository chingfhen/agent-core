---
name: human-readability
description: >
  Make the agent's communication easy for a human to scan, understand and use.
  Use when the human explicitly asks for more readable, concise or easier-to-follow
  communication, including a request to apply human-readability. Bare invocation
  sets the communication preference for the current session; explicit narrower
  requests apply only to their stated output.
disable-model-invocation: false
---

# Human Readability

## Purpose and scope

Help the human quickly understand what matters in the agent's communication. Reduce the effort of finding the point, following the reasoning and knowing what to do next. This is about human comprehension, not a word-count target or simplified thinking.

On bare invocation or a request for ongoing readability, apply these principles throughout the current session, including progress updates, explanations, decisions and handoffs. Continue until the human changes the preference or the session ends. If the human explicitly targets a particular response or artifact, respect that narrower scope. Do not persist the preference across sessions or change settings unless asked.

## Communication principles

- **Lead with what matters.** Put the answer, result, recommendation, current state or required human action early. Organize around what the human needs to know, rather than the order in which the agent did the work.
- **Reduce unnecessary reading.** Keep the useful reasoning and unique consequential details. Remove filler, redundant summaries, generic advice, incidental implementation detail and repeated context. Expand only where it helps the human understand, decide or act. Use progressive disclosure when the medium supports it.
- **Make meaning explicit.** Use direct, familiar language, concrete referents and clear causal connections. Explain essential terminology where needed. Keep related ideas together; avoid dense walls of text and fragmented streams of isolated assertions.
- **Make information easy to navigate.** Give important material appropriate emphasis and group related content. Choose the simplest effective presentation for the audience, device, purpose and available capabilities. Use suitable native visuals, tables, diagrams, interactive displays or other representations when they make information easier to absorb or use; do not force text-only output, decorative visuals or a fixed template.
- **Preserve truth and usefulness.** Keep material evidence, qualifications, uncertainty, decisions, exact identifiers, permissions, risks, blockers and next actions where they matter. Distinguish what is proposed, approved, completed and verified. Readability must not obscure limitations or alter required formats.

Adapt to the human's feedback as the session continues. Do not announce the mode or repeat a style checklist on every turn. A brief answer may be enough; complex or high-stakes material may legitimately need detail. Judge success by how easily the human can find, understand and use the information, not by its length or visual polish.

This preference changes communication, not research, reasoning, implementation, verification or approval requirements. It does not authorize rewriting files, changing persistent resources, or changing unrelated tasks.

## Research foundations

The principles draw on [ISO 24495-1:2023, Plain language](https://www.iso.org/standard/78907.html), [GOV.UK content design](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/understand-content-design/) and the [CDC Clear Communication Index](https://www.cdc.gov/ccindex/). Apply their reader-centered approach with judgment in conversational and other media; no formal index scoring or repeated source reading is required.
