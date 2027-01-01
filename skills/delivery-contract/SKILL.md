---
name: delivery-contract
description: >-
  Deliver or verify an outcome with an existing delivery contract: run its
  executable proof and present the generated receipt. Use Create mode only
  when explicitly asked to design or materially revise a delivery contract.
  Not routine tests or completion without an applicable contract.
disable-model-invocation: false
---

# Delivery Contract

Briefly acknowledge the loaded skill and selected mode: **Delivery (default)**
or **Create (explicit request only)**. A contract checks actual outcomes; it
does not grant publication, exposure, maintenance, spending or execution
authority.

- **Delivery (default):** use the existing contract when delivering or asked
  to verify a covered outcome. A workflow that already executes and consumes
  its verifier does not need this skill or a duplicate check.
- **Create:** for an explicit request to design or materially revise a
  contract, read [Create](references/create.md) and follow its approval and
  implementation boundaries. Do not load it for ordinary delivery.

## Deliver with evidence

1. Resolve the intended outcome, owning repo/system, subject, revision,
   destination, scope and existing authority as applicable. Find the existing
   contract through the owner's workflow or guidance and its
   `verify-<outcome>.<extension>` entry point. A bounded lookup in the relevant
   owner is enough; do not scan unrelated repos or run every verifier. A
   filename alone does not establish applicability. If no contract applies,
   use ordinary evidence; if an expected one is missing or ambiguous, report
   the gap instead of silently choosing an easier target or creating one.
2. Use its documented invocation or usage interface and supported runtime.
   Check actual applicable source identity, inputs, access, effects and
   authorization; no inferred grants, mutation, unsafe fallback or
   unauthorized external probe. Execute against the intended state, or
   reuse the actual matching verifier result from the owning workflow when
   it covers the required scope and is sufficiently current. The executable
   checks the outcome and generates its own receipt.
3. Present the actual generated receipt and versioned verifier source
   link/path and run evidence (redact sensitive values). Preserve a
   verified link if it is the deliverable. Do not assemble an equivalent
   model-written success receipt. Nonzero exit, missing evidence,
   inaccessible runtime, wrong target or partial completion is incomplete;
   report the actual result/blocker and proven partial successes. A source
   link, a valid receipt shape or a claim is not proof of execution.

Keep the success claim within the verifier's measured scope; distinguish
human acceptance, publication, deployment and actual behavior. Follow the
owning workflow for any authorized correction or retry. Do not start a
workflow, fabricate evidence or broaden its delivery requirements merely
because this skill was loaded.
