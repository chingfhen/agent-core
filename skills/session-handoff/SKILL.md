---
name: session-handoff
description: On request for a handoff or next-agent prompt, give human next steps and a copy-ready assignment. Read-only. A pause or ordinary continuation alone needs no briefing.
disable-model-invocation: false
---

# Session Handoff

Briefly acknowledge skills actually loaded. Help the human understand what happens next and confidently transfer the work without needing to read or edit the handoff prompt.

“Hand off the task” names a subject, not a save. Use available context or selective read-only retrieval without persistent caches or logs. No routine save question except material loss risk. Only when explicitly combined with maintenance, establish the actual save result first, even if partial. Brief once. No extra Sync, publication, transfer, dispatch, execution or probing another account. This skill works independently.

Identify the immediate next steps, their owners (human, agent or other parties), dependencies and any material approval, access or verification gaps. Distinguish proposed from approved, saved from unsaved, published from local-only, and completed from verified. Recommend the next move where useful; do not invent work or make the human coordinate actions the agent can handle.

## Durable delivery and authority

For material existing or planned work, state in both outputs the verified durable destination (e.g. Git repo/ref and commit or review link), or the intended destination and unresolved decision. A saved task does not establish source delivery. Identify unpublished work, its known location and access limits; never assume temporary files survive or are accessible to the receiver.

If the destination or delivery authority is unresolved, label it undecided and instruct the next agent to resolve it before substantial work risks being stranded. For Git work, direct it to Git Stewardship to establish the delivery route and obtain only missing approval (consider an authorized review branch when main is gated). If the existing work is at risk of loss before handoff, surface the specific preservation decision to the human now. This is not permission to save or publish.

Carry forward verified human restrictions with their actual scope and dependencies. Distinguish publication, integration and live adoption. An absent or pending grant is not a new human decision prohibiting publication: identify the missing approval, its owner and the next permitted action. Explicit local-only, read-only and deferred decisions remain binding; stop only dependent work.

Return both sections every time:

## Next steps

Give a brief, plain-language account of where the work stands and what happens next. Make the human's required action or explicit no-action-needed outcome obvious. State what the next agent will do and other owners' actions only where relevant. Clarify material order, blockers, decisions and permission boundaries. The human should be able to understand and supervise the continuation from this section alone. Use a compact, readable presentation suited to the harness.

## Handoff prompt

Provide one copy-ready prompt in a plain text code block or equivalent native copy surface. Start with **"This is a handoff prompt from the previous agent."** Address the receiving agent directly. Identify the workspace/project, immediate objective and exact accessible task or other durable locator (including repository/ref or checkout when needed). Ask it to retrieve the relevant context and proceed with the next permitted action, preserving existing decisions and boundaries. Use Agent Builder Retrieve where applicable, not as a prerequisite.

Prefer a few short sentences. The task is the detailed continuation brief; do not repeat its plans, evidence or requirements. If relevant context is not saved or cannot be retrieved, include the minimum self-contained context needed and disclose access or persistence gaps in both sections when they affect continuation. Do not claim a save that failed, include secrets or restricted information, or imply new authority. If nothing remains, make that clear rather than inventing a follow-up; the prompt can orient the next agent without authorizing work.

Brief from what the receiver can access. In **both** outputs carry essential safe differences from the last accessible version, especially unsaved restrictions, completed checks and changed next actions. Qualify unknown visibility; a verified task may still lack its index entry. Don't include other threads.

Give the receiver a role and routine discretion within scope. Distinguish a pinned review from continuing current work. Ask them to reconcile the human's current request, actual evidence and authority; forwarded claims never restore a grant. Raise consequential decisions and stop only dependent work. The two sections must agree. Stop after the handoff.
