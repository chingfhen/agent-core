---
name: session-handoff
description: End a work session with a concise human-readable next-steps briefing and a copy-ready handoff prompt for the next agent. Use when the human requests Session Handoff, a next-agent prompt or end-of-session continuation, especially after Agent Builder Sync. Read-only; no automatic maintenance or execution.
disable-model-invocation: false
---

# Session Handoff

Briefly acknowledge skills actually loaded. Help the human understand what happens next and confidently transfer the work without needing to read or edit the handoff prompt.

Use the session's established context and actual outcomes first. When combined with Agent Builder Sync, let authorized maintenance finish first and use its saved task, references and reported gaps. If material context is missing, selectively retrieve it (using Agent Builder Retrieve when available and useful). This skill also works independently. Do not start another sync, create records, repeat investigation, reopen settled decisions or execute the next work.

Identify the immediate next steps, their owners (human, agent or other parties), dependencies and any material approval, access or verification gaps. Distinguish proposed from approved, saved from unsaved, published from local-only, and completed from verified. Recommend the next move where useful; do not invent work or make the human coordinate actions the agent can handle.

Return both sections every time:

## Next steps

Give a brief, plain-language account of where the work stands and what happens next. Make the human's required action or explicit no-action-needed outcome obvious. State what the next agent will do and other owners' actions only where relevant. Clarify material order, blockers, decisions and permission boundaries. The human should be able to understand and supervise the continuation from this section alone. Use a compact, readable presentation suited to the harness.

## Handoff prompt

Provide one copy-ready prompt in a plain text code block or equivalent native copy surface. Start with **"This is a handoff prompt from the previous agent."** Address the receiving agent directly. Identify the workspace/project, immediate objective and exact accessible task or other durable locator (including repository/ref or checkout when needed). Ask it to retrieve the relevant context and proceed with the next permitted action, preserving existing decisions and boundaries. Use Agent Builder Retrieve where applicable, not as a prerequisite.

Prefer a few short sentences. The task is the detailed continuation brief; do not repeat its plans, evidence or requirements. If relevant context is not saved or cannot be retrieved, include the minimum self-contained context needed and disclose access or persistence gaps in both sections when they affect continuation. Do not claim a save that failed, include secrets or restricted information, or imply new authority. If nothing remains, make that clear rather than inventing a follow-up; the prompt can orient the next agent without authorizing work.

The two sections must agree. The human should be able to read the first, copy the second unchanged, and trust that the receiving agent will pursue the stated next step within the actual permitted scope. Stop after the handoff.
