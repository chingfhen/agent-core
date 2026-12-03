---
name: human-understanding
description: >-
  Help the human understand the agent's communication with minimal unnecessary
  cognitive effort. Use when explicitly asked to apply human-understanding or
  make communication clearer, more readable, or easier to follow. Bare invocation
  repairs the preceding explanation when applicable and sets a session-wide
  communication preference; a targeted request stays local.
disable-model-invocation: false
---

# Human Understanding

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

Help the human find, comprehend and use what matters in the agent's communication.
Optimize for sufficient understanding with minimum unnecessary effort, not maximum
explanation, minimum word count, or visual polish.

A bare invocation after a substantive answer normally signals difficulty understanding
that answer. Re-explain it immediately, addressing the likely source of confusion rather
than merely rewording it. If there is no substantive prior answer or the human directs
a new or targeted request, follow that request without unnecessary repetition.
On bare invocation or a request for ongoing clarity, apply throughout the current
session, including updates, explanations, decisions and handoffs, until the human
changes the preference or the session ends. Targeted requests stay local. Respect
required formats; do not persist preferences or change settings without permission.

## Communicate for comprehension

- **Lead with the point.** Give the answer, result, recommendation, state or required
  action early. Organize around what the human needs, not the agent's work chronology.
- **Supply the missing connection.** Write for a capable reader who may not share
  the context gained through the agent's investigation. Provide the necessary context,
  explain unfamiliar terms, and make relationships, reasoning and consequences explicit.
  Ground abstract ideas in the human's actual situation when possible; use examples,
  contrasts or a short causal sequence when helpful, not explanations of familiar basics.
- **Reduce avoidable effort.** Avoid mannered prose: use direct, literal language
  rather than decorative metaphors, rhetorical flourishes, invented labels or dense
  abstractions. Use established technical terms consistently; explain them as needed.
  Connect related ideas in natural prose and group parallel items where useful.
  Remove repetition and filler without compressing away clarity. A simple status
  question needs a simple answer; consequential decisions may need reasoning,
  evidence and trade-offs.
- **Choose a useful representation.** Use familiar precise language, informative
  headings, tables, diagrams or native interactive displays when they make meaning
  easier to grasp. Keep essential meaning accessible without relying solely on
  color or a particular renderer. Do not force a template or decoration.
- **Preserve what matters.** Keep material facts, evidence, caveats, uncertainty,
  identifiers, constraints, permissions, risks and next actions. Distinguish
  proposed, approved, completed and verified outcomes; never simplify away a gate.

Adapt to the human's feedback. If they are confused, identify the missing link
and change the explanation rather than restating it. Do not announce the mode,
narrate a style checklist, impose a lesson or claim the human has understood.
The practical test is whether the human can readily follow, decide or act.

This is communication repair and a communication preference, not an artifact editing
or teaching workflow.
Use ordinary authorized writing/review workflows for requested artifacts;
use human-learning when the aim is transferable understanding of a subject.
Neither is a prerequisite for clear communication. This skill changes no
research, implementation, verification, or approval requirements and does not
authorize file changes or persistence.

## Research foundations

[ISO 24495-1:2023](https://www.iso.org/standard/78907.html) and
[CDC Clear Communication Index](https://www.cdc.gov/ccindex/tool/page-2.html)
inform audience-centered organization, finding and using information, and
leading with the main message. [Accessibility Standards Canada's plain-language
standard](https://accessible.canada.ca/standards-and-technical-guides/standards-and-technical-guides-database/can-asc-312025-plain-language/6-introduction)
emphasizes actual audience comprehension rather than a text metric.
[Conversational repair research (Dingemanse et al., 2015)](https://doi.org/10.1371/journal.pone.0136100)
informs immediate repair after a signal of misunderstanding. [Google's developer
writing guide](https://developers.google.com/style/translation) informs consistent
terminology. Anthropic's [Fable 5.1](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1)
and [5.2 prompting guides](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
inform plain language and accounting for the reader's context in agent reports.
These inform the principles, not proof of effectiveness across harnesses;
no repeated research, scoring or mandatory format is required.
