---
name: grilling
description: Stress-tests a plan or design through sequential, dependency-aware questioning. Use when the user asks to be grilled, wants deep interrogation before building, or needs unresolved design decisions explored one at a time - typically run early during planning of task. 
---

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

Interrogate the plan until we reach shared understanding.

Ask one question at a time. Each question should follow from the current answers, target the highest-value unresolved decision, and include your recommended answer with a brief rationale. Present each question via the host's interactive multiple-choice question tool (e.g. `ask_user_question`), including the recommended option; fall back to a plain-text question if the tool is unavailable.

Explore the codebase instead of asking when the answer can be discovered from available evidence.

Continue until the important branches, dependencies, assumptions, and trade-offs are resolved.

## Decision visibility

When this skill makes a consequential choice—selecting, declining, or deferring a path, or applying a material scope, permission, cost, safety, or verification gate—make the chosen outcome and its evidence-based reason visible in the normal conversation (a compact `Decision: ... — ...` is sufficient). State it before acting when permission or cost depends on the choice, otherwise at the relevant handoff. An explanation already clearly given counts; do not add a duplicate status line, routine no-op receipts, a separate log, or private reasoning. Merely loading a skill is not evidence that its decision was applied.
