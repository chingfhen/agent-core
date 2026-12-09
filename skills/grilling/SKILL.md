---
name: grilling
description: Stress-tests a plan or design through sequential, dependency-aware questioning. Use when the user asks to be grilled, wants deep interrogation before building, or needs unresolved design decisions explored one at a time - typically run early during planning of task. 
---

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

Interrogate the plan until we reach shared understanding.

Ask one question at a time. Each question should follow from the current answers, target the highest-value unresolved decision, and include a recommended answer with a brief rationale.

Present each question using the host's **interactive question or choice tool**, with selectable options. Before falling back to plain text, check the tools available in the current session for a tool that asks the user questions or presents choices. Its name may differ by host—for example, `question` or `ask_user_question`. Follow the tool's instructions for recommendations, free-text responses, and option limits.

If no suitable tool is available, ask in plain text. If a tool call fails, briefly say so and ask the question in plain text so the conversation can continue.

Explore the codebase instead of asking when the answer can be discovered from available evidence.

Continue until the important branches, dependencies, assumptions, and trade-offs are resolved.

## Decision visibility

When this skill makes a consequential choice—selecting, declining, or deferring a path, or applying a material scope, permission, cost, safety, or verification gate—make the chosen outcome and its evidence-based reason visible in the normal conversation (a compact `Decision: ... — ...` is sufficient). State it before acting when permission or cost depends on the choice, otherwise at the relevant handoff. An explanation already clearly given counts; do not add a duplicate status line, routine no-op receipts, a separate log, or private reasoning. Merely loading a skill is not evidence that its decision was applied.
