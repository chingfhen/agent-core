---
name: delivery-contract-design
description: >-
  Design or revise a reusable delivery contract for a recurring outcome whose
  proof should be executable, cheap and human-inspectable. Use when asked to
  define a delivery contract, design a verify- entry point, or replace an
  unreliable completion claim with mechanical evidence. Not routine execution,
  running an existing verifier, code review, or general technical design.
disable-model-invocation: false
---

# Delivery Contract Design

Briefly acknowledge this skill when loaded. The job is to turn an agreed
outcome into a small, reusable proof mechanism, not another instruction-driven
completion ritual. Agent judgment owns meaning; code owns mechanically
checkable conditions. The human owns the contract's consequential terms and
when the workflow is triggered.

## Design the contract

- Start with the actual recurring failure and desired deliverable. Identify
  the owning system/repository, intended scope and target, what counts as
  complete (including a legitimate no-op if relevant), what must not remain,
  and what is outside the proof. Resolve targets from authoritative inputs
  or configuration; never let the check pass because it silently chose an
  easier target. Do not prescribe a universal set of deliverable types.
- Identify evidence that can establish the outcome independently of the
  agent's assertion: actual remote state, content, test results, runtime
  observation or other authoritative facts. Bind proof to the intended
  subject, revision, scope and destination as relevant. Identify what
  requires human judgment or unavailable access; do not pretend to prove it.
- Reuse existing commands, tests, CI, APIs and workflow helpers. Choose the
  smallest mechanism that reliably checks the required outcome: a schema or
  linter for receipt structure only; a verifier for actual state; an
  executable workflow for authorized operations followed by verification.
  These can be combined, but a structurally valid claim is not proof of its
  truth. Prefer conventional checks over new infrastructure; if ordinary
  evidence is sufficient, do not create a contract merely for consistency.

Explain the proposed outcome, required proof, failure/limits, entry point,
and one concise example of a success and blocked receipt. Make the meaningful
trade-off understandable to the human. Seek approval of new or materially
changed contract terms before implementation; use a focused native selectable
question when suitable, with a recommendation. Already approved terms and
delegated routine implementation decisions do not need repeat approval.

## Make proof executable

For every executable contract provide **one recognizable entry point:
`verify-<outcome>.<extension>`** in the owning repository. Give its exact
path and invocation, and expose required inputs through its normal usage
interface so execution does not require loading this authoring skill. The
entry point can call existing code, tests or services; it need not contain
everything. Reuse working helpers and callers rather than
mass-renaming. Choose the native, simplest suitable runtime: shell for simple
Unix checks, Python for portable or structured logic, PowerShell (`.ps1`)
for Windows-native checks, or the project's existing language/toolchain.
Support the actual execution environments (including Windows when relevant);
do not assume Bash on native Windows, require new runtimes without reason, or
maintain duplicate implementations merely for extension symmetry.

Keep the verifier read-only with respect to the outcome being checked and
independent of a claimed receipt. Temporary fixtures and non-mutating checks
are fine. If a workflow must perform mutations, use its authorized operation
and invoke the verifier afterwards; verification must not silently repair the
thing it claims to check. Separate triggering authority from implementation.
Prefer cheap, deterministic checks with explicit inputs and bounded waits.
Return exit status 0 only when all required mechanical conditions hold,
including a verified no-op if supported. Missing evidence, mismatch,
unavailable access or partial completion must not return success; give an
actionable reason and identify any proven partial result. Never swallow failed
checks. Keep dependencies and output small.

## Proof and delivery

**The executable entry point (or a helper it calls) must generate its own
compact receipt directly from observed execution.** Design the receipt as part
of the contract. The executing agent runs the approved invocation and presents
the generated receipt; it does not construct or invent one, and need not load
this authoring skill. If the executable cannot run, report the actual invocation
failure, not a fabricated receipt. Identify the contract's checked
subject/target, result, actual evidence and material limitations; include other
fields only if useful for that contract.
Provide an exact versioned verifier source link/path and real run output,
tool/CI result or accessible evidence reference tied to the checked outcome.
A source link alone proves neither invocation nor success. Do not use a
keyword or a model-filled schema as a trust signal. When a reliable enforced
boundary is available, make it consume the verifier result (for example a
CI exit status) rather than agent prose. If the harness cannot enforce or
expose evidence, state that limitation; never claim that an unverified
success message is impossible.

After approval, implement at the owner, exercise representative passing and
failing cases (wrong target/content and missing evidence when relevant), and
test the supported runtime(s) proportionately. Report source publication,
actual test results and remaining adoption gaps separately. Existing owning
workflows handle subsequent invocation, authorization, persistence and use
of the contract; do not activate this authoring skill on every execution.
No central contract engine, mandatory data model, second judging model,
global hook, or new approval gate for ordinary work is implied.
