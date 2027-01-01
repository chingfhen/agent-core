---
title: Delivery Contract
description: Rationale, scope and acceptance examples for human-approved executable delivery contracts.
updated: 2027-01-02
---

# Delivery Contract

**Accepted direction:** the human recognizes every executable delivery
contract by a single `verify-<outcome>.<extension>` entry point. Agent Core
owns portable delivery and explicitly requested contract creation behavior;
the owner of each capability owns its actual contract, implementation and
evidence. The [skill](../skills/delivery-contract/SKILL.md)
is the behavioral authority; this page preserves rationale and examples.

## Why this exists

Repeated local-only tasks/docs, unpublished work and unexplained worktree
residue exposed a gap between finishing a task and producing a durable
deliverable. More Git instructions alone do not turn a completion statement
into proof. The human wants cheap, deterministic evidence and recognizable
source, while retaining control over when Sync or any other operation starts.
The [durable delivery investigation](../tasks/2026-12/agent-builder/2026-12-30--prevent-context-loss-and-verify-durable-delivery.md)
owns the separate Git/context design; this skill does not settle or implement
its workflow.

The alternatives were a maintainer convention/reference only, a mode of
Technical Design, a focused skill, or a common contract engine. A filename
convention alone is valuable for discovery but does not teach an agent how
to turn specific success conditions into evidence. A general design mode
would overlap with Explore/Develop and add specialized proof concerns to
unrelated engineering decisions. A narrowly scoped skill earns its job: delivering existing
contract-backed outcomes and deliberately designing human-approved proof mechanisms for
specific outcomes. A common engine, schema, and fixed taxonomy would add
maintenance and coupling without evidence of need. Revisit consolidation
if the skill does not improve real delivery or authoring behavior.

## Runtime-first design — accepted January 2, 2027

The original authoring-only skill left a routing gap at delivery time. An
executable could generate correct evidence but an agent could still omit the
call. Adding a separate skill for each contract or duplicate project-specific
instructions would increase discovery and maintenance overhead. The human
approved one portable skill, `delivery-contract`, with Delivery as the lean
default and [Create](../skills/delivery-contract/references/create.md) loaded
only on explicit creation/revision requests. It is the initial application of
the [runtime-first skill design pattern](skill-design-guide.md#runtime-first-skill-design).
The former skill ID is historical; its authoring procedure is preserved in
the new reference. Standalone deterministic workflow callers remain valid
without a skill load.

This does not automatically enforce invocation, make all work require a
contract, or grant publication or runtime authority. Choose the actual
invocation binding at creation time. If existing workflow or native gates
can execute the verifier automatically, reuse them; otherwise use the
portable Delivery mode and existing scoped owner guidance where needed.
No new registry, framework, global instruction dump or per-contract skill.
The specific Sync, Git and Playground delivery integrations remain with
their own owners and are not implemented by this change.

## Contract, proof and trigger

A **contract** specifies the outcome and required observable conditions.
A **verifier** checks those conditions on actual state. A **receipt** exposes
the observed outcome, proof and limits. The executable itself (or a helper
it invokes) generates this receipt; the executing agent invokes and presents
it without reconstructing it. The Create reference is not an execution-time dependency.
A native workflow
may invoke the verifier directly; the default skill routes agent-mediated
delivery. The receipt's structure, a file
name, a commit link or a keyword alone is not proof. The selected mechanism
can be an existing authoritative check, a small verifier or a composed
operation plus verification. A linter is sufficient only if structure itself
is the outcome; use independent observation for substantive claims. No
requirement that every contract use JSON or the same language.

One human-discoverable entry point does not mean one implementation file or
one platform. Use the project's existing runtime where suitable: Unix shell,
cross-platform Python, Windows PowerShell, native project tooling, etc.
Choose based on supported environments and real dependencies. Keep scripts
near the checked capability; not in Agent Core by default.

The human or an agreed workflow checkpoint controls triggering. The agent
owns decisions/content within scope; the executable owns mechanics and
checks. Create mode designs the reusable mechanism and its invocation binding;
changing consequential timing or authorization remains a human decision.
The binding identifies the actual caller, trigger, scope/inputs, result
consumer and failure path. Code can enforce a gate only where the
actual caller uses its exit status or an equivalent trusted result. This
is not a claim of universally enforced model output.

## Representative designs

These are examples, not approved new delivery policies or a required taxonomy.

| Outcome | Smallest credible evidence | Boundary |
| --- | --- | --- |
| Context publication | Read canonical remote ref and intended content/revision; check material in-scope unpublished residue when accessible. | Wrong repository/ref, missing content or inaccessible required residue cannot count as complete. No unsolicited Sync. |
| Code delivery | Provider-native PR/MR status, expected head revision and required test results. | Existing open PR is not proof of the right change or passing tests. No implied merge or universal PR requirement. |
| Private preview | Service status, HTTP response and authentication boundary checks from the actual target. | Automated checks do not establish a human's signed-in browser experience. |
| Windows-local capability | Native PowerShell or portable Python checks of the intended environment and required behavior. | Validate on the supported runtime, not just from a Linux test. |
| Subjective design acceptance | Human judgment plus any cheap observable checks that genuinely help. | Do not manufacture a binary machine proof of quality or delegate judgment to another LLM. |

Concrete precedent: [verify-preview.sh at its inspected revision](https://github.com/chingfhen/agent-workspace-infra/blob/ddf47b555d2063c77879a3bf36f9077846e5c793/scripts/verify-preview.sh)
checks service state/auth, a local HTTP response and marker, and the anonymous
external access boundary. Its scope excludes signed-in human browser proof.
This is the intended style of small, capability-owned proof entry point,
not a template to copy regardless of requirements.

## Evaluate adoption

Source checks establish names, catalogue, distribution readiness and links,
not real skill effectiveness. In ordinary authorized delivery, observe actual
selection when applicable, correct target and verifier execution/output,
and near-miss non-selection. Check that Create is not loaded by default and
that an existing deterministic caller can reuse its own result without
another check. In a representative explicit creation session, observe whether
the agent proposes a small owner-local entry point,
distinguishes schema checks from substantive proof, preserves human timing
and approval, designs an executable that emits its own receipt without an
execution-time Create reference load, binds the actual invocation and
runs meaningful passing and failing cases once implemented.
A false success (wrong subject/revision, missing evidence or an invented
receipt) is more serious than a concise blocked result. Prefer the actual
usage and evidence over a benchmark ritual. Live harness installation and
behavioral validation remain distinct; this design is not yet validated in
representative agent use.
