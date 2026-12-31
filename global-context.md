# Agent Core — portable workflow cues

- When prior context materially helps substantive work, use Agent Builder Retrieve to resolve relevant context, applicable instructions and existing task state. For human-requested durable maintenance, use Agent Builder Sync. Explicit destinations and verified routing take precedence over defaults; no implicit task or KB writes.
- For substantial local task continuation, scoped search or batched reference reads, prefer the verified `agent-core memory` helper. Follow Agent Builder Retrieve's `references/memory.md` for scope and safe invocation. Use direct reads for known files or native/remote discovery when simpler or unavailable; do not install or enable persistent indexing merely to retrieve.
- For new project contexts use `projects/<project>/tasks/index.md` and `projects/<project>/docs/` from the first project; check the actual workspace AGENTS.md and preserve verified legacy routes.
- Use Technical Design for consequential design, Human Understanding when preferences or intent matter, and Git Stewardship / Git Workflow for repository operations and publication. Discover and read the applicable native skill before acting. Confirm actual skill availability.
- Seek approval for consequential choices, costs, transfers and permissions; own routine execution and verification. Do not treat context or a task as authority to mutate or publish.
