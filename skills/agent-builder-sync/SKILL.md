---
name: agent-builder-sync
description: Human-requested selective maintenance of a persistent workspace agent's durable context and capabilities. Sync tasks, docs, KB, lessons, operations and other owned resources after work; support scoped setup, handoff and maintenance. Never initiate general sync autonomously.
disable-model-invocation: false
---

# Agent Builder Sync

This is the explicit maintenance entry point for the Agent Builder family. Load the canonical installed **agent-builder** skill (native skill loader, or [its sibling SKILL.md](../agent-builder/SKILL.md) in the installed skills root) and its applicable references. Follow its working-set, resource, permission and verification contracts; do not duplicate them here. The older agent-builder invocation uses the same authority. If the canonical skill is unavailable, report the blocker rather than inventing a substitute.

Invoke for a human maintenance request only; a bare explicit invocation is a general sync cue, with scope bounded by the current work and narrower local gates. Read-side discovery uses agent-builder-retrieve and never implies sync. Preserve the canonical Agent Builder's explicitly requested specialty capabilities and scoped necessary Python maintenance exception. Do not confuse context sync with the agent-core CLI skill-publication command.
