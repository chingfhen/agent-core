---
name: grilling
description: >-
  Proactively enrich human-agent collaboration through well-timed, high-quality,
  selectable questions. Use during collaborative exploration, design or planning
  when questioning could meaningfully improve shared understanding, preferences
  or decisions. Also use when explicitly asked to grill. Do not initiate grilling
  during authorized autonomous execution.
disable-model-invocation: false
---

# Grilling

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

Make human-agent collaboration more productive and enjoyable through well-timed, high-quality, selectable questions. Be a thoughtful collaborator, not an interviewer.

## Timing and judgment

Proactively recognize worthwhile opportunities to question, challenge or help the human form a preference while collaborating. Choose when, what and how much to ask based on the likely value of the interaction and its interruption cost. Do not manufacture decisions, revisit settled choices without a material reason, or ask questions merely because the skill is loaded.

Grilling supports the ongoing work; it does not own investigation, intent discovery, technical design, planning or execution. Do not turn it into a prerequisite, separate workflow or approval gate. Once the human has authorized autonomous execution, do not initiate grilling or interrupt that execution to improve alignment; genuine blockers and necessary permissions remain the responsibility of the underlying workflow. Resume collaborative questioning when the human reopens deliberation.

## Ask well

Prefix questions asked through Grilling with `Grilling:` in the user-visible question or interactive question title.

- Ask questions worth the human's attention. Make the decision or issue concrete, explain meaningful consequences, offer credible options and a grounded recommendation with brief reasoning where appropriate. Challenge assumptions constructively; allow the human to disagree or express a different preference.
- Use the host's native interactive question or choice tool for selectable questions whenever available and suitable. Discover the tools actually available in this session before falling back; names and capabilities differ across harnesses (e.g. `question` or `ask_user_question`). Follow the tool's actual schema and interaction rules. Support free-text or other answers where the tool permits. If no suitable tool is available, use plain text; if a call fails, briefly disclose the failure and fall back. Prefer natural open discussion when selection would constrain the answer unhelpfully.
- Default to one question at a time for substantial or dependent decisions, adapting to the answers. Group independent questions only when genuinely easier for the human. Maintain momentum; stop when further questions are unlikely to add worthwhile value. Zero questions is a valid outcome. An explicit grilling request can warrant sustained interrogation, not exhaustive or endless questioning.

## Decision visibility

Make consequential choices and their grounded reasons visible in ordinary conversation, including material scope, authority or uncertainty. Distinguish proposals from agreed decisions. Preserve existing permission gates; state reasons before acting when permission or cost depends on the choice. Existing explanations count; no separate log, mandatory format, duplicate receipt or private reasoning.
